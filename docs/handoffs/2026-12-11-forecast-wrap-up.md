---
branch: main
lane: forecast
next: none for the MVP; open beyond it: lane owners' sign-off and the TC-01 to TC-12 mapping, an independent (planted or held-out) Forecast test
---

# Forecast lane at wrap-up (2026-12-11)

The Forecast-Explanation Agent meets every success criterion in fcst-002 that has a measure, on today's code (`f4f87db`). This page collects the evidence, the decisions behind the design, and the limits to state when presenting it.

## Success criteria (fcst-002), measured today

| Criterion | Target | Result | Run |
| :- | :- | :- | :- |
| SC-001 golden number recall | at or above the old scripted baseline (0.29) | 0.665 (rules) | `071f8670` |
| SC-002 driver recovery on the 15 draft probes | no false driver, every expected driver recovered | recall 1.0, 0 false drivers | `3c29133f` |
| SC-003 the model earns a place in analysis only if it beats the rules | | it did not: as investigator it rejected Metacora (key facts lost); as advisor it tied code-chosen checks. The rules investigate | `a5c0ebc4`, `56b7026f` |
| SC-004 the model reads questions better than keyword rules | | Haiku 92.5% fully right (periods 100%), rules 60%, 40 draft paraphrases | `e215655c`, `964ae69d` |

Golden set (18 Forecast cases), product configurations:

| System | Key facts | Findings | Must-say | Gated checks | Run |
| :- | :- | :- | :- | :- | :- |
| Rules (no model) | 1.000 | 1.000 | 1.000 | all 1.000 | `81f6377f` |
| Haiku reads and writes, rules investigate | 1.000 | 1.000 | 1.000 | all 1.000 | `64a39847` |

## How it works, in one paragraph

The analyst asks in words; a model (Haiku) reads the question into a scope (weeks, territory, question type), which the analyst confirms on a scope card; a question with no period is asked back, never guessed. Code then sets aside provisional weeks, measures the miss, finds episodes in the context tables, and the rules compare each with control territories that had no episode of their own in those weeks. Code runs the extra checks that fit the question (a competitor's local share, a holiday just outside the weeks, nearby feed problems, an owner for each driver ruled out). Code writes every number as a claim token tied to a governed query; the model only words the summary, under checks that refuse any digit it writes. V = A − F = Σc + r: the unexplained remainder is reported, never absorbed.

## Decisions and why

- **Rules investigate, the model reads and writes.** Measured three ways (investigator, advisor, writer); the model only helped where language is the task. Records: `2026-12-11-forecast-advisor-experiment.md`.
- **Golden set audited from the data, not from the engine.** Five rules (provisional weeks set aside; an event is a named episode or a feed flag; clean controls; like-for-like weeks; must-state only in the question's own period). Eleven reference answers corrected, every conclusion unchanged. Records: `eval/golden/changes/2026-12-11-forecast-facts.md`, `...-findings.md`, `...-review.md`.
- **Judgment is scored, not just numbers.** Findings, false drivers and must-say score the investigation; the gate fails a regression and, since today, a check lost on the candidate.
- **Scores go live with a merge.** `2026-12-11-scores-live-on-merge.md`.

## Limits to state

- **No independent test yet.** Every golden-set score is on the 18 development cases the rules and checks were built against; the extra checks were designed knowing four shared gaps. The probes and paraphrases are drafts too. A planted or held-out Forecast set is the next step beyond the MVP.
- **The golden set is reviewed, not frozen.** Reviewed by Claude at the lane's request; the cases stay `status: draft` until the lane owners agree and map them to TC-01 to TC-12 (the TC list is in the Oct 16 Personas & Eval Design, not in the repository).
- **Question reading:** code reads questions with explicit dates without a model call, and its question-type reading is weaker (Haiku 97.5% in November, 92.5% now that code reads 20 of the 40 rather than 12). The analyst confirms the type on the scope card.
- **Cardiovela only** on the golden set: Lipidara has a forecast series but no Forecast golden cases.
- fcst-002's text has not caught up with this week's behaviour (ask-back, verdict cards, extra checks); the handoffs above record it.

## For teammates

- Main's history was rewritten once today to drop two commits; anyone who pulled before about 19:00 UTC should `git fetch` and `git reset --hard origin/main` (only with no local work).
- `deploy/gcp.py telemetry` and `eval export-telemetry` now merge into the committed scores snapshot; commit it after running either.
