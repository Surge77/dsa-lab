# Setup Guide

## Requirements

Python 3.11 or newer. The library has no runtime dependencies.

## Install

Use a virtual environment so the pinned development tools do not mix with other projects:

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install --require-hashes -r requirements-dev.txt
python -m pip install --no-deps -e .
```

The first command installs pytest, pytest-cov and ruff at the exact versions in the hash-locked
`requirements-dev.txt`. The second installs the package in editable mode, without dependencies, so that
`dsa-drill` is on your `PATH` and edits take effect immediately.

The package is configured in `pyproject.toml`; there is no `setup.py`.

## Without installing

`conftest.py` adds the repository root to `sys.path`, so these work in a fresh checkout:

```bash
python drill.py
python -m pytest
```

Imports always start from a top-level folder, for example:

```python
from Non_Linear.trees.bst import BST
from Sorting.efficient.quick_sort import quick_sort
```

## Common problems

| Symptom | Cause and fix |
|---|---|
| `ModuleNotFoundError: No module named 'Linear'` | You ran a script from inside a subfolder. Run it from the repository root, or install with `pip install -e .`. |
| `dsa-drill needs a source checkout` | The package was installed without `-e`. The drill grades attempts with `Tests/`, which only exists in a checkout. |
| `ERROR: Hashes are required in --require-hashes mode` | `requirements-dev.txt` was edited by hand. Regenerate it with `pip-compile` as described in `CONTRIBUTING.md`. |
| A test is reported as `flaky` | Sleep sort depends on OS scheduling. CI runs `pytest -m "not flaky"`. |
