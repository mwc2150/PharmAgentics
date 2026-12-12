---
branch: michael
lane: shared
next: Michael picks A (letters only, in the working tree) or B (page edges) on http://127.0.0.1:8765, then commit on michael and PR to main (frontend only; a merge deploys it, no other release step)
---

# Sidebar foot: one text size, WB and FE icons, one row shape (2026-12-11)

Michael asked for the sidebar foot text to match Share feedback and Settings, and for All briefings and All reports to
show WB and FE more prominently. From three options on a preview page (letters only, top and bottom page edges, page
corners) he picked **B: the page's top edge (folded at the right corner) and bottom edge, the letters between them**.
He also asked that every icon be standardized for every role. After seeing B built, he found FE small next to WB
and asked to see option A (letters only) instead; the working tree now has **A with FE balanced**.

## What changed

- `DocIcon` (`frontend/figma-make/src/agent/primitives.tsx`): option A, the letters alone in bold Space Grotesk. At one
  font size FE is two-thirds as wide as WB (ink 1.00 em against 1.51 em) and looked like the smaller icon, so WB is
  13.2 and FE 15 in a 24 viewBox, each centred on its ink. Option B, if he goes back to it: path
  `M2.5 3.25h16l3 3M2.5 20.75h19` (stroke 1.6), WB at 12 (baseline 16.2), FE balanced at 13.6 (x 11.75, baseline 16.76).
- New shared classes in `primitives.tsx`: `SIDE_ROW` (40px row, 14px text, 20px icon slot), `SIDE_IDLE`, `SIDE_ICON`
  (seafoam on hover), `SIDE_DOT`. The workspace rows, the Recents fold, All briefings, All reports, Share feedback and
  Settings all use them, open and in the rail, so nothing moves when the sidebar opens or Recents folds.
- Text sizes before: Recents 12px, recent items 13px, All briefings and All reports 12px, Share feedback 12px,
  Settings 14px. Now all 14px. Share feedback's row also lost its own radius, padding, hover fill and ringed dot, and
  its icon now turns seafoam on hover like the others.
- `DESIGN.md`: two lines under the sidebar item rule.

## Checks

- `tsc` clean; standalone Vite build; `tests/test_frontend_scope.py` 6 passed.
- A Playwright scratch check on the 8765 preview (live-state copy, dev sign-in, dark) signed in as each of the 8
  personas (briefing analyst, insights, director, marketer; forecast analyst, manager, forecasting; tester), with the
  sidebar open and as the rail, plus the phone drawer: every icon row's icon is 20x20 at one x, stroke 1.6, row 40px,
  label 14px, and hovering each row turns its icon seafoam. All passed, for B and again for A.
