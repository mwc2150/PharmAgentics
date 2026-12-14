---
branch: main
lane: forecast
next: add the delete rule to fcst-002 as FR-028 (text below) once the lane owners agree; after merge, the app deploys on its own
---

# Forecast: the analyst can delete questions and reports (2026-12-14)

The Commercial Analyst can now delete a Forecast question or report they no longer need, from Your reports. Until now the only way to clear old ones was to delete files in the state bucket by hand.

## What changed

- `DELETE /api/forecast/runs/{run_id}` and `DELETE /api/forecast/reports/{rid}`, for roles with the `run` action (the Commercial Analyst, and the tester in that view). Reviewers and viewers get 403.
- What may go (`forecast_store.DELETABLE`): an item that is a draft, returned or rejected. One with the reviewers (pending) or approved stays, since a reviewer is waiting on it or leadership reads it.
- A question held by any report is refused ("Delete the report first"), because the report's findings come from it. Deleting a report frees its questions (their `report_id` is cleared).
- A question still investigating, or with a follow-up still running, is refused until it finishes; a report still drafting likewise.
- Each delete is a usage event: `forecast_run_deleted`, `forecast_report_deleted` (pseudonymous, like the others).
- Your reports: a "Delete" button on each row the analyst may delete, with an inline "Delete? Delete / Cancel" confirm; a refusal shows as an alert. Recents refreshes at once (a `pa-recents-refresh` window event). The help text under the tabs says what can be deleted.

Hard delete: the document is removed from the store. Nothing approved or under review can be deleted, so the review record of anything leadership saw stays.

## Tests

- `tests/test_forecast_delete.py` (5): delete a question; a question in a report goes only after its report; pending and approved reports stay (and their question); a rejected report goes; reviewers cannot delete.
- Checked in the local app (dev sign-in, scripted engine): the refusal alert, deleting a report then its question, the lists and Recents updating.

## Proposed spec text (fcst-002, not yet added)

- **FR-028** *(2026-12-14)*: The Commercial Analyst MUST be able to delete a question or report that is not submitted, returned or rejected; one pending review or approved MUST NOT be deletable. A question in any report MUST NOT be deletable until that report is deleted; deleting a report MUST free its questions. A running question or a report being drafted MUST NOT be deletable until it finishes. Reviewers MUST NOT delete. Each deletion MUST be recorded as a usage event.

## After merge

None beyond the automatic app deploy (no Keycloak, scores, logins or agent host change).
