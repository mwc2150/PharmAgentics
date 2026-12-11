---
branch: main
lane: shared
next: none needed for the Forecast scores; after this deploys, `gcp.py live` should show "scores up to date: served from the app image"
---

# Evaluation scores go live with a normal merge (2026-12-11)

## Problem

The Evaluation page read the bucket copy whenever one existed, so a snapshot committed to `main` never showed until someone with cloud access uploaded it. The upload command, `gcp.py telemetry`, rebuilt the snapshot from that one checkout's MLflow store, so it dropped every system that checkout never ran (another lane's runs) and the held-out and planted rows (open since `2026-12-10-competitor-in-period.md`). `gcp.py live` sent people to that command.

## Change

- **The app serves the newer copy** (`src/pharmagentics/api/telemetry.py`): the bucket's or the bundled `telemetry.json`, by export time; the bucket wins a tie. A committed snapshot is live once the app deploys.
- **Exports merge** (`eval/harness/telemetry_export.merge`): `eval export-telemetry` and `gcp.py telemetry` update the existing snapshot instead of rebuilding it. Per system and lane, a newer run covering at least as many cases replaces the old one; a system or run the snapshot lacks is added only if it ran after the snapshot was last exported (stale runs in one store never come back); held-out and planted rows are kept. `--replace` rebuilds from the given stores alone.
- **Partial runs and experiment arms stay off the page:** a run with `--stories` now logs the param `stories` and is never a system's latest; `telemetry_export.EXPERIMENTS` (the Forecast comparison arms) are not exported.
- **`gcp.py telemetry`** merges the bucket copy, then the committed file, then local runs into `src/pharmagentics/api/telemetry.json`, uploads it, and asks for a commit. **`gcp.py live`** no longer lists an upload when the committed snapshot is newer: it reports the scores as live from the app image, or as going live with the app deploy.
- Docs: `docs/guides/release.md` (scores row: merge to main, automatic), `deploy/README.md`, `eval/README.md`.

## Workflow now

After an eval run: `uv run python -m eval export-telemetry`, commit `src/pharmagentics/api/telemetry.json`, merge to `main`. Nothing by hand.

## Checks

- Tests: `eval/tests/test_telemetry_merge.py` (newer and fuller wins, stale not added, partial never replaces full, idempotent), `tests/test_telemetry.py` (newer copy wins either way; bucket wins a tie).
- An export from this checkout on the committed snapshot changes no "latest" entry, adds no run, keeps 4 held-out and 6 planted rows, and refreshes two Forecast per-case tables to newer full runs.

## Caveat

The bucket copy could not be read from this checkout (cloud sign-in expired). If it holds an export newer than the committed one (2026-12-11T20:31 UTC), the app keeps serving it until the next export is committed; `gcp.py live` shows which.
