## Info
- `consent_abbrev_mapping.tsv` is the input file
- `disease_abbrev_mapping.tsv` is the output file

## Installing the environment

Dependencies are managed with [uv](https://docs.astral.sh/uv/), and pinned in `uv.lock`.

- Install uv, e.g. with `brew install uv` or `curl -LsSf https://astral.sh/uv/install.sh | sh`
- From this folder, run `uv sync`. This creates `./.venv`, provisions the Python version given in `.python-version`, and installs the dependencies

There's no need to activate the environment: prefixing a command with `uv run` runs it in the environment, re-syncing first if the lockfile has changed.

To change the dependencies, edit `pyproject.toml` and run `uv lock` to update `uv.lock`.

## Generating the mapping

From this folder, run `uv run python diseasecodes.py`. It reads `consent_abbrev_mapping.tsv` and writes `disease_abbrev_mapping.tsv`.

## Running the tests

From this folder, run `uv run python -m unittest discover -v`.
