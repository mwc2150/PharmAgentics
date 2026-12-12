---
branch: main
lane: shared
next: Briefing owners read H-1 and U-2 in docs/reviews/2026-12-12-uat-review-v2-final.md; after merge, redeploy Keycloak (the tester role's description changed; Meghna's forecast-viewer change needs the same step), then check the seven views on the live app
---

# The tester gets one view per persona (seven)

`uat-tester` used to offer five views, two of them shared: "Analyst" was the Briefing and the Forecast Commercial Analyst at once, and "Leadership" was the Brand Director and the Brand Manager at once. A tester could not see exactly what one persona's login sees. Now "View as" offers seven views, one per persona login, each with exactly that login's rights (core-007 FR-007b):

| View key | Menu label | Briefing | Forecast |
| :- | :- | :- | :- |
| `analyst` (default) | Briefing · Commercial Analyst | P1 | FV (approved reports only) |
| `insights` | Briefing · Insights Manager | P2 | FV |
| `director` | Briefing · Brand Director | P3 | FV |
| `marketer` | Briefing · Marketer | P4 | FV |
| `forecast-analyst` | Forecast · Commercial Analyst | none | CA |
| `forecast-manager` | Forecast · Brand Manager | none | BM |
| `forecasting` | Forecast · Forecasting Manager | none | FM |

- `leadership` is no longer a view key (the API answers 422). A session saved with it falls back to `analyst`.
- The tester keeps Evaluation in every view; the lane shown follows the view, as for the logins (Briefing views: Briefing scores; Forecast views: Forecast scores and the driver snapshot).
- Changed: `roles.json` (`test_role.views`), `rbac.py` constants, `schemas.ViewAs`, the menu in `App.tsx` and `briefingApi.ts`, the tests that used the old views, the UI walkthrough, and the docs listing the views.

## After merge

The app deploys on merge. The realm file changed only in the tester role's description, but Keycloak still needs `uv run python deploy/gcp.py keycloak --project pharmagentics` for Meghna's 2026-12-11 change (`2026-12-11-briefing-forecast-views.md`); `gcp.py live` lists it.

## UAT review, 2026-12-12

`docs/reviews/2026-12-12-uat-review-v2-final.md` walks every login and all seven tester views on the local build. Fixed in the same change: the Evaluation page no longer asks for Forecast driver scores for accounts without Forecast Evaluation (a 403 in the console for every Briefing analyst-type view); the extra-checks decision names the checks in words, not code keys; the review walkthrough follows today's UI (sign-in by username, the Briefing form under Weekly briefing, long-date chips, the scope heading, two-reviewer submit). Open, for the Briefing owners: H-1 (Briefing and Forecast disagree on the Southeast rep coverage lapse in the week of Aug 24, 2026) and U-2 (the Overview item that leaders cannot open).
