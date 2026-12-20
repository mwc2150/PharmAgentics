---
branch: michael
lane: shared
next: none; the site publishes on merge. Optional: demo video links, the Vascriva row wording
---

# Project site: five chapters, the presenters' wording, demo screenshots (2026-12-20)

Follows `2026-12-19-project-site.md` (PR #54, merged).

## What changed

- **Nine chapters became five**, at Michael's request: §1 Overview, §2 Weekly Briefing, §3 Forecast Explanation,
  §4 Evals and Results (`results.qmd`: how we test, then the results), §5 Conclusion (`lessons.qmd`: the closing line,
  what we learned, Responsible AI, limits, next steps). Users and requirements, Synthetic data and How it works are
  now sections of the Overview; `users.qmd`, `data.qmd`, `how-it-works.qmd` and `testing.qmd` are deleted. Every
  §-link, the chapter list and the pages table in `site/README.md` follow.
- **Overview:** "Results at a glance" is gone (the numbers live in §4); the time-saved estimate moved to the end of §2.
- **Wording from the final presentation:** Meghna's architecture script in How it works and her slide-7 notes in How
  a briefing is made; Michael's script in Three builds on the same tools (Scripted Engine, Low-code Build, Agent
  Team, follow-up questions); the mentor's phrasing from the 2026-12-14 check-in in the time-saved section. Michael
  edited much of the prose himself and keeps his own wording.
- **Images:** `overview.png` and `briefing.png` replaced, `plan.png` added. All three are crops of the 2026-12-14
  final-presentation recording (at 1:55:20, 1:56:20 and 1:56:58): Lipidara, week of Jun 1, 2026, the brief the demo
  paragraph describes. Only the app area is kept: no Zoom participants, no browser bar.

## Checked

Full `quarto render site` with Quarto 1.9.37, no errors or warnings; all 15 internal links and every image resolve.

## Open

- §2 says "over 100 days in a year"; that is Michael's choice. 50 hours a week for 52 weeks is 2,600 hours, about
  325 eight-hour working days.
- Vascriva (`BXD`) stays in the Synthetic data table: it is in the market basket and in every share figure, though
  the app never analyses it. A shorter row was offered, not applied.
- The two "Demo video" slots in `briefing.qmd` and `forecast.qmd` are still commented out.
- `docs/handoffs/2026-12-07-demo-video.md` is untracked from an earlier session and was left out of this commit.
- Local preview: `quarto preview` 1.9.37 kept re-rendering stale copies of pages on this machine. A scratch
  stand-in (a static server for `site/_site` plus a fresh `quarto render` per save) worked; it is not in the repo.
