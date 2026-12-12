# PharmAgentics UAT: review of UI, setup and output quality

App: local build of `main` at `b2aaf1c` plus the uncommitted seven-view tester change, dev sign-in, Forecast with no language model (`FORECAST_AGENT_MODEL=rules`), Briefing scripted engine.
Reviewed: 2026-12-12, desktop 1280x800, plus a 390 px pass.
Accounts tested: all seven persona logins (`dev-analyst`, `dev-insights`, `dev-director`, `dev-marketer`, `dev-forecast-analyst`, `dev-forecast-manager`, `dev-forecast-forecasting`) and `dev-tester` in each of its seven views.
Evidence: `local/reviews/2026-12-12-v2-final/screens/` (walkthrough, 56 screens) and `local/reviews/2026-12-12-v2-final/personas/screens/` (persona and tester-view pass, 50 screens), both git-ignored.

## 1. Summary

What works well:

- Every login and every tester view shows exactly its own workspaces and rights: the Briefing personas read approved Forecast reports only, the Forecast personas see only Forecast, the Director and Marketer have no Evaluation page (`personas/screens/11-director-landing.png`, `15-marketer-landing.png`, `28-tester-view-as-menu.png`).
- The Forecast answer reads as an analyst would want it: the miss, a waterfall to the actual, each driver with its confidence and method, the unexplained residual stated (-136 TRx), what was investigated and ruled out, owners for what to check next, and the new Extra checks section (`screens/26-d-forecast-analyst-q1-investigation.png`).
- The report a reviewer sees carries the method and the extra checks but no query text, evidence ids or SQL; leader payloads leak nothing (`api.leader_payload_leaks` empty; `screens/37-d-forecast-manager-report-for-review.png`).
- Two-reviewer routing works end to end: submitted to both, the Brand Manager approves, the report then reads "Awaiting the Forecasting Manager, approved by the Brand Manager" (`screens/54-m-forecast-manager-report.png`).
- The Brand Director cannot call any analyst route (`/api/briefing/query`, `scope`, `triage`, `overview` all 403).
- Security headers are complete on the hosted app (HSTS included); locally HSTS is absent, as expected over http.

Main risks:

1. Briefing and Forecast tell different stories about the same Southeast weeks (H-1).
2. Forecast prose uses ISO dates where the rest of the app uses long dates (C-1).

## 2. High-priority findings

### H-1 (Med, data misread) Briefing and Forecast disagree on the Southeast rep coverage lapse

| Where | What it says |
| :- | :- |
| Forecast, Southeast, week of Aug 24, 2026 | "Southeast rep coverage lapse ... -213 TRx, medium"; "aggregated rep calls averaged 26 a week against a usual 50" |
| Briefing, Southeast, week of Aug 24, 2026 | "Promotion: not credited"; rep calls against "35 in the reference weeks" |

Why it matters: a leader who reads both is told the lapse explains a fifth of the national miss, and that promotion did not move Southeast. The Briefing's stated comparison weeks (2026-07-27 to 2026-08-17) appear to fall inside the lapse (the Forecast checks the weeks before it as 2026-06-08 to 2026-07-27), so its baseline already contains the event. [NEEDS CLARIFICATION: Briefing owners to confirm whether the reference weeks overlap the lapse.]

Recommendations: the Briefing promotion check should say when its reference weeks contain a promotion change (as the Forecast does with clean windows), or compare with the weeks before the episode. Briefing lane; not changed here.

## 3. Content and copy issues (leadership-facing)

| # | Issue | Evidence |
| :- | :- | :- |
| C-1 (Low, copy) | Forecast answers and reports state dates as ISO ("National, week of 2026-08-24") while the header line beside them reads "week of Aug 24, 2026". Deliberate: the Forecast prose checks allow no digit except ISO dates, so changing this means changing those checks; left for after the course | `screens/26-...q1-investigation.png`, `37-...report-for-review.png` |
| C-2 (Low, copy) | Fixed in this round: the decision log named the extra checks by code ("extra checks competitor_local, holiday_nearby"); it now reads "a competitor's local share; a holiday next to these weeks" | `screens/26-...q1-investigation.png` |
| C-3 (Low, copy) | The Southeast rep coverage driver's confidence reason begins "Aggregated promotion is an association with the miss"; the driver is named as a coverage lapse, so the reason reads as about another driver | `screens/26-...q1-investigation.png` |
| C-4 (Low, copy) | Briefing prose carries ISO dates in the comparison window ("four weeks before (2026-09-07 to 2026-09-28)") beside long dates; flagged 35 times per brief | `briefs/southeast-latest.json` |

## 4. UI, UX and accessibility

| # | Finding | Severity |
| :- | :- | :- |
| U-1 (ui) | Fixed in this round: the Evaluation page asked for the Forecast driver-recovery scores for every account; the Briefing roles (and the tester in their views) got a 403 logged in the browser console on each visit. It now asks only when the account has Forecast Evaluation | Low |
| U-2 (ui) | The Brand Director and the Marketer have an Overview item in the sidebar that opens only "Viewing access needed". [NEEDS CLARIFICATION: Briefing owners: keep it as an access-request prompt, or hide the item for roles without the Overview?] (`personas/screens/12-director-overview.png`) | Low-Med |
| U-3 (ui) | At 390 px the Forecast waterfall's labels shrink to unreadable size (`screens/54-m-forecast-manager-report.png`) | Low |
| U-4 (ui) | Tap targets under 24 px on every mobile landing (1 to 3 per screen) | Low |
| U-5 (ui) | The Week select on the Overview has 104 options | Low |
| U-6 (ui) | Fixed in this round: the tester had five views, two shared by two personas each; it now has seven, one per login, labelled by lane (`personas/screens/28-tester-view-as-menu.png`) | Med |

## 5. Setup, configuration and security

| # | Finding | Recommendation |
| :- | :- | :- |
| S-1 (Low, security) | No HSTS locally (http); the hosted app sends `strict-transport-security: max-age=31536000; includeSubDomains` (read-only `curl -sI` of the hosted app) | None |
| S-2 (Low, security) | The Evaluation page names the models ("Agent on Haiku", "Qwen") to every role that has it, including the Brand Manager and Forecasting Manager. The model is an internal setting for the Forecast analyst's screens; on the Evaluation page it labels a measured system | Keep; say "language model" if the page is shown outside the team |
| S-3 (Med, run error) | The review walkthrough had drifted from the app (sign-in by label, the Briefing form's new workspace, long-date chips, the scope heading, two-reviewer submit); fixed in `tests/ui/review_walkthrough.py` | Run it before each release |

## 6. Evaluation page observations

- Each role sees only its lanes: Briefing roles the Briefing scores, Forecast roles the Forecast scores and driver recovery, the tester whichever lane its view holds.
- The duplicate-block flags on the Evaluation page ("8 of 8 flagged as a feed problem", "4 of 12 both named") come from the two planted sets shown side by side with the same counts; not a rendering fault.

## 7. Coverage and limits of this review

Covered: every persona login and tester view (landing, sidebar, Forecast, Evaluation, Overview, Weekly briefing); Briefing: Overview, query panel, territory drawer, New briefing form, comparison, form filled from a question, triage plan, brief in analyst and leadership views, Reject dialog, Send for sign-off, sign-off, approved list, How it works, Evaluation, feedback and questionnaire, account menu; Director executive summary and vote; Forecast: three questions (attribution, a provisional-week reliability question, a typed Southeast question), scope check, investigation, follow-up, report in analyst and leadership views, submit to both reviewers, Brand Manager review and approval; mobile pass for every role.

Not done on purpose: the Agent engines (no language model configured, so the Forecast summary is code-worded and free-text follow-ups are off); the hosted app beyond one header read; load; a screen reader.

Run errors: one walkthrough step (`brief-analyst-view`, opening the evidence drawer from a claim) did not find its button; the query panel was opened from the Overview instead (`screens/02-d-analyst-kpi-query-panel.png`).

## 8. Suggested next steps (priority order)

1. H-1: Briefing owners check the Southeast reference weeks against the lapse.
2. U-2: decide on the Overview item for leaders.
3. C-1 and C-4: after the course, move prose dates to long form with the digit checks adjusted.

## Tests to add

- H-1: a golden case or planted event where the reference weeks contain a promotion lapse; the brief must say so or move its baseline.
- C-1: a pytest that Forecast report titles use long dates (after the digit check allows them).
- C-2: pytest in `test_advisor.py` that the extra-checks decision has no snake_case word.
- C-3: pytest that a coverage driver's confidence reason does not open with "Aggregated promotion".
- U-1: Playwright check that the Evaluation page logs no 403 for a Briefing analyst.
- U-2: Playwright check of the Director's sidebar once decided.
- U-3: Playwright check of chart label size at 390 px.
- U-6: covered by `tests/test_rbac.py::test_test_login_switches_between_the_seven_persona_views`.
