---
name: roshambo-starmap
description: Inspect, verify, and explore the archived Roshambo multi-vendor swarm evidence repository (static replay, planetarium, stereographic chart, and contract tests). Do not modify historical field-run artefacts.
---

# roshambo-starmap

Static, offline-capable evidence archive of the Roshambo CockroachDB × AWS Hackathon multi-vendor swarm run (27 agents, 2 hosts, 4,011 audit-log rows, 1,226 collisions).

## Entry Points

- `README.md`: human-facing overview, evidence summary, and reproduction notes.
- `llms.txt` / `llm.txt`: compact machine-readable project maps and claim boundaries.
- `replay/index.html`: offline-capable simulation of the 92-minute field run.
- `planetarium.html`: standalone 2D-canvas dome view with `?timelapse=1` and `?morph=1` modes.
- `starmap.svg`: curated end-of-run stereographic star chart (29 constellations, 201 stars).

## Verification Commands

```bash
python -B -m compileall -q render.py starmap tests _scripts
ruff check --no-cache .
pytest -p no:cacheprovider -ra -v
python -B -m unittest discover -s tests -v
```

## Boundaries

- Do **not** present the invented constellations or stars as real astronomy.
- Do **not** modify historical evidence artefacts (`render.py`, `starmap/`, `data/`, `_reports/`, `_skills/`, `_timelapse/`, `evidence_*.json`, `bot*.json`, `*.csv`, `PROVENANCE.md`, `CATALOGUE.md`, `TASKS.md`).
- Keep `replay/index.html` and `planetarium.html` strictly offline (`connect-src 'none'`).
