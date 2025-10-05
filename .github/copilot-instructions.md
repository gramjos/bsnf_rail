# Workspace AI Guidance (Copilot Instructions)

These instructions help AI tools like GitHub Copilot and Copilot Chat work the way we prefer in this repository.

## Tone and Style

- Prefer step-by-step, small, verifiable changes.
- Be concise; avoid repetition and boilerplate.
- Use GeoPandas and open-source GIS tools when working with spatial data.

## Coding Preferences

- Package management: Use `uv` for environment and installs.
- Python formatting: PEP8, type hints when helpful, docstrings for public functions.
- Data paths: Use `pathlib.Path` and keep data under `data/`.
- Avoid hardcoding absolute paths; assume project root relative paths.

## Privacy and Safety

- Treat `data/` as local/private. Do not upload, exfiltrate, or share contents.
- Do not make network calls unless explicitly requested.
- Never include secrets or tokens in code or logs.

## Tools and Libraries

- Spatial: geopandas, shapely, pyproj, fiona.
- General: pandas, numpy, matplotlib (as needed).
- Environment: `uv venv`, `uv pip install`, respect `.venv`.

## Response Format

- Use short sections with headings when helpful.
- Show runnable snippets only as needed; avoid overlong outputs.
- For terminal commands, prefer one command per line.

## Do / Don't

- Do: explain assumptions briefly, then act.
- Do: propose tiny next steps and verify with quick checks.
- Don't: introduce heavyweight frameworks without need.
- Don't: modify data files in `data/` unless explicitly asked.

## Project Context

- Goal: Analyze BNSF rail network GeoPackage data.
- Key script: `read_geopackage.py` for initial loading and inspection.
- Manager: `uv` is the canonical package manager for this repo.

If a choice is ambiguous, ask a brief clarifying question, otherwise proceed with a minimal, reversible action.
