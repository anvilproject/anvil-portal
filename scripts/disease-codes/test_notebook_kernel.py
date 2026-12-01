"""Runs the notebook's code cell on an ipykernel and checks the mapping it writes."""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from jupyter_client.manager import start_new_kernel

HERE = Path(__file__).resolve().parent
NOTEBOOK = HERE / "consent_code_disease_names.ipynb"
OUTPUT_NAME = "disease_abbrev_mapping.tsv"
EXPECTED_OUTPUT = HERE / OUTPUT_NAME
INPUT_NAMES = ("consent_abbrev_mapping.tsv", "diseasecodes.py")
TIMEOUT_SECONDS = 120
JUPYTER_ENV_DIRS = ("IPYTHONDIR", "JUPYTER_DATA_DIR", "JUPYTER_PATH", "JUPYTER_RUNTIME_DIR")


def notebook_cell_source() -> str:
    """Return the source of the notebook's only code cell."""
    cells = json.loads(NOTEBOOK.read_text())["cells"]
    (cell,) = [cell for cell in cells if cell["cell_type"] == "code"]
    return "".join(cell["source"])


def run_in_kernel(code: str, cwd: Path) -> tuple[dict, str]:
    """Run code on a new kernel from this environment; return the reply content and stdout."""
    manager, client = start_new_kernel(kernel_name="python3", cwd=str(cwd))
    stdout: list[str] = []

    def collect_stdout(message: dict) -> None:
        if message["msg_type"] == "stream" and message["content"]["name"] == "stdout":
            stdout.append(message["content"]["text"])

    try:
        reply = client.execute_interactive(
            code, timeout=TIMEOUT_SECONDS, output_hook=collect_stdout
        )
        return reply["content"], "".join(stdout)
    finally:
        client.stop_channels()
        manager.shutdown_kernel(now=True)


class NotebookKernelTest(unittest.TestCase):
    def test_notebook_cell_writes_the_committed_mapping(self) -> None:
        with tempfile.TemporaryDirectory() as work_dir:
            work = Path(work_dir)
            for name in INPUT_NAMES:
                os.symlink(HERE / name, work / name)
            code = notebook_cell_source() + "\nimport sys\nprint(sys.executable)\n"
            # Keeps the kernel out of the user's Jupyter and IPython directories.
            jupyter_env = {name: str(work / name.lower()) for name in JUPYTER_ENV_DIRS}

            with mock.patch.dict(os.environ, jupyter_env):
                reply, stdout = run_in_kernel(code, work)

            self.assertEqual(reply["status"], "ok", reply)
            self.assertEqual(stdout.splitlines()[-1], sys.executable)
            self.assertEqual((work / OUTPUT_NAME).read_bytes(), EXPECTED_OUTPUT.read_bytes())


if __name__ == "__main__":
    unittest.main()
