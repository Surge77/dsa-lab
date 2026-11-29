# Contributing

dsa-lab is a personal study codebase, maintained like a library: every concept has a curriculum record, generated
files are rebuilt rather than edited, and CI runs the linter, the generator check, an import check and the full
test suite on Python 3.11 to 3.14. Participation is covered by the [Code of Conduct](CODE_OF_CONDUCT.md).

To report a wrong result or a broken command, use the issue templates.

## Setup

```bash
python -m pip install --require-hashes -r requirements-dev.txt
python -m pip install --no-deps -e .
```

## How the repository fits together

* `curriculum/` holds one `Topic` record per concept (`structures.py`, `sorting.py`, `searching.py`). It is the
  single source of truth for the concept's description, invariant, complexity, use cases, pitfalls and
  cross-references.
* `python -m Utils.sync` generates `INDEX.md`, the teaching header at the top of each implementation file and
  the drill stubs from those records. Do not edit `INDEX.md` or a generated header by hand; edit the record and
  regenerate.
* `Utils/contracts.py` defines the behaviour every sort and search must satisfy. The reference implementations
  and the drill's grading both use it.

## Adding a concept

1. Write the implementation in the right folder, without wrapping `dict`, `set` or `collections`. The code is
   what is being taught, so prefer explicit loops to clever one-liners.
2. Add its `Topic` record to the matching file in `curriculum/`. Every `see_also` slug must exist.
3. Run `python -m Utils.sync` to generate its header and its `INDEX.md` row.
4. Add tests in `Tests/`. Sorts and searches are picked up by the curriculum-driven suites automatically; a data
   structure needs its own test file, and a graph algorithm should also be compared against a brute-force
   reference on random inputs (see `Tests/test_graph_properties_*.py`).

## Checks

A change is ready when all of these pass:

```bash
ruff check .
python -m Utils.sync --check
python -m pytest -m "not flaky" --cov
```

Coverage must stay at or above 80%.

## Dependencies

The library itself has no dependencies. Development tools are pinned with hashes in `requirements-dev.txt`,
generated from `requirements-dev.in`:

```bash
pip-compile --generate-hashes --strip-extras --output-file requirements-dev.txt requirements-dev.in
```

A new or upgraded tool must be a release at least two weeks old, maintained, permissively licensed and free of
known vulnerabilities. Keep the exact versions in `pyproject.toml`'s `dev` extra in step with the lockfile.

## Commits and pull requests

* Branch from `main` as `feature/…`, `fix/…`, `docs/…` or `chore/…`.
* Use Conventional Commits with a scope, for example `fix(graphs): keep Floyd-Warshall's diagonal at 0`.
* Every change goes through a pull request, and CI must pass before it is merged.
