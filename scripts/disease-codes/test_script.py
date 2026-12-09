"""Runs `diseasecodes.py` as a script and checks the mapping it writes."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT_NAME = "diseasecodes.py"
OUTPUT_NAME = "disease_abbrev_mapping.tsv"
EXPECTED_OUTPUT = HERE / OUTPUT_NAME
INPUT_NAMES = ("consent_abbrev_mapping.tsv", SCRIPT_NAME)
TIMEOUT_SECONDS = 120


class ScriptTest(unittest.TestCase):
    def test_script_writes_the_committed_mapping(self) -> None:
        with tempfile.TemporaryDirectory() as work_dir:
            work = Path(work_dir)
            for name in INPUT_NAMES:
                os.symlink(HERE / name, work / name)

            subprocess.run(
                [sys.executable, SCRIPT_NAME], check=True, cwd=work, timeout=TIMEOUT_SECONDS
            )

            self.assertEqual((work / OUTPUT_NAME).read_bytes(), EXPECTED_OUTPUT.read_bytes())


if __name__ == "__main__":
    unittest.main()
