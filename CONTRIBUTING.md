# Contributing / Mitwirken

> **Archived Evidence Notice / Archivhinweis:** `roshambo-starmap` is a **static, archived hackathon evidence repository**. Historical field-run artefacts must **not** be altered or reformatted.

## Preserved Historical Artefacts (Do Not Modify)

The following files and directories represent the recorded multi-vendor field run and must remain verbatim:

- `render.py` and `starmap/*.py`
- `data/`, `starmap.svg`, `_timelapse/`, `_reports/`, `_skills/`, `docs/quotes/`
- `evidence_*.json`, `bot*.json`, `botagent-*.csv`, `dryrun-interval-log.csv`
- `PROVENANCE.md`, `CATALOGUE.md`, `TASKS.md`, `READING-THE-MAP.md`
- `replay/` and `planetarium.html` (except documented static-archive CSP/safety fixes)

## Allowed Maintenance Scope

Non-invasive improvements to CI, packaging metadata, documentation clarity, accessibility, and verification tests are welcome via pull request against `master`.

### Local Verification

```bash
python -m pip install -e ".[dev]"
python -B -m compileall -q render.py starmap tests _scripts
ruff check --no-cache .
pytest -p no:cacheprovider -ra -v
python -B -m unittest discover -s tests -v
```

### Pull Request Guidelines

- Open changes on a dedicated branch and submit a pull request (no direct pushes to `master`).
- Keep `pyproject.toml` PEP 639 compliant (`license = "MIT"` without a duplicate OSI license classifier) and never add a relative `--basetemp` flag to `addopts`.
- Verify that `tests/test_archive_contract.py` and `tests/test_metadata.py` pass before submitting.
