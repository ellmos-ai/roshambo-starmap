# Changelog

All notable maintenance changes to this archived evidence repository are documented in this file.
Historical field-run artefacts (`render.py`, `starmap/`, `data/`, `_reports/`, `_skills/`, `_timelapse/`, `evidence_*.json`, `PROVENANCE.md`) remain frozen for reproducibility.

## [Unreleased]

- **Repository hygiene (Path A):**
  - Added PEP 621 / PEP 639 `pyproject.toml` (`license = "MIT"`, `license-files = ["LICENSE"]`, Python `>=3.10`, `[project.urls]`, `[project.optional-dependencies].dev`, `[tool.pytest.ini_options]` with `--strict-markers`, `xfail_strict = true`, and `norecursedirs` without relative `--basetemp`, plus `[tool.ruff]` excluding verbatim field-run modules).
  - Added cross-OS CI workflow (`.github/workflows/ci.yml`: `ubuntu-latest`, `windows-latest`, `macos-latest` × Python `3.10`–`3.13`), `.github/dependabot.yml`, and `.github/ISSUE_TEMPLATE/` (`config.yml`, `bug_report.md`, `feature_request.md`).
  - Hardened `.gitignore` for Python caches, `.pytest_temp/`, `.ruff_cache/`, lock markers, and multi-host sync conflict files; added `MANIFEST.in`.
  - Added governance and P-022 agent entrypoint documents (`CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SKILL.md`, `llm.txt`), updated `llms.txt` (`Last checked: 2026-12-06`) and `README.md` verification/governance references.
  - Added metadata, CI, `.gitignore`, and archive-integrity contract tests in `tests/test_metadata.py`.

## [2026-11-21]

- Marked `roshambo-starmap` GitHub Pages views (`replay/index.html`, `planetarium.html`), `README.md`, and `llms.txt` as an archived static offline simulation (`#1`, `83163bb`), adding offline CSP assertions in `tests/test_archive_contract.py`.
