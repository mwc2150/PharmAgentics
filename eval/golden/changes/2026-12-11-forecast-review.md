# F-001 to F-018: review of the findings and must-say

- Date: 2026-12-11
- Cases: all 18 Forecast cases
- Follows: `2026-12-11-forecast-facts.md`, `2026-12-11-forecast-findings.md`
- Reviewer: Claude, at the lane's request. The cases stay `status: draft`; freezing them is the lane owners' decision.

## What was checked

- **Facts:** `eval check` recomputes 525 of 525. The reference control on the Forecast lane (run `e8406a5b`) scores 1.000 on key facts, must-say, must-not-say, governed terms and no-rep.
- **Findings:** each derived again from the named episodes and the case's own period (Metacora from 2026-03-02; Great Lakes coverage 02-02 to 04-06; Pacific supply 06-01 to 06-29; Southeast coverage 08-03 to 08-31; Mid-Atlantic access Aug to Oct 2025; New England 05-04 withheld). All 13 cases with findings agree. FM-Q5 lists only the national competitor finding although local episodes fall in its period, because it asks about forecast assumptions, not local drivers.
- **Must-say:** each phrase asked "could a correct answer leave it out?". One could (below).

## Changes

| Case | Before | After | Why |
| :- | :- | :- | :- |
| All 18 | findings and must-say `reviewed: false` | `reviewed: true` | reviewed as above |
| BM-Q4 | must-say `medium` | `medium\|moderate` | "moderate confidence" is as correct |
| FM-Q4 | review note: add the weeks before freezing | kept without a period; it tests that the engine asks for the weeks | the engines now ask back for a period-less question (2026-12-11), and the ask-back text names control territories, so the must-say holds |

## Recommendations on the open questions

- **BM-Q3 Metacora method:** keep. The answer states the method and its assumption (must-say "assume"), and the residual absorbs any overlap with Southeast's gap.
- **FM-Q4 period:** keep without one (above).
- **CA-Q4's April to May comparison:** context, not must-state. It is the evidence behind the finding that rules the competitor out for Pacific.
- **TC-01 to TC-12 mapping:** open. The TC list is in the Oct 16 Personas & Eval Design PDF, which is not in the repository.

## To freeze

Set `status: frozen` on the 18 cases once the lane owners agree, then rescore the Forecast baselines.
