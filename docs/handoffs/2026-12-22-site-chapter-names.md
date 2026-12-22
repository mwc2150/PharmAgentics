---
branch: michael
lane: shared
next: none; the site publishes on merge. Optional: demo video links in weekly-briefing.qmd and forecast-explanation.qmd
---

# Project site: chapter file names, less overlap, presenters' wording (2026-12-22)

Follows `2026-12-20-site-five-chapters.md` (PR #55, merged).

## What changed

- **File names follow the chapter titles** (`git mv`): `weekly-briefing.qmd`, `forecast-explanation.qmd`,
  `evals-and-results.qmd`, `conclusion.qmd`, `commercial-drivers.qmd`, `forecast-miss-split.qmd`. `index.qmd`,
  `acknowledgements.qmd` and `glossary.qmd` keep their names. Each renamed page lists its old address under
  `aliases`, so `briefing.html`, `forecast.html`, `results.html`, `lessons.html`, `drivers.html` and
  `miss-split.html` redirect.
- **Overview overlap**: the persona-to-golden-set story moved to §4 (the Overview points to it); the "upper bound"
  limit moved to §5 and no longer contradicts the two-cause planted events; the licensed-data sentence moved into
  Synthetic data; a repeated SQL clause went.
- **§2 Weekly Briefing**: step 1 states the materiality rule as the code has it (`stages.normal_threshold` and
  `MATERIAL_GAP`: 10% or 2.5 standard deviations of the territory's own swings over 60 regular weeks, and 8 points
  apart from the other territories); step 2 says the plan is ranked by the size of each territory's change in average
  weekly TRx against the comparison weeks.
- **§3 Forecast Explanation**: rewritten from the Forecast script and Sienna's spoken walkthrough in the class
  recording; the engines table became prose; the three jobs the model was tested in (investigator, advisor, reader;
  `2026-12-11-forecast-advisor-experiment.md`); two new screenshots from the recording (2:02:35 scope check,
  `images/scope.png`; 2:02:44.92 answer, `images/forecast.png`), app area only.
- **§4 Evals and Results**: the presenters' wording; the regression rule folded into the opening; the planted-event
  counts explained (72 = 24 medium or large single causes + 8 small + 8 feed faults + 20 no-cause or trap + 12 two
  causes).
- **§5 Conclusion**: three lesson cards (`.pa-steps`), where it falls short, and a three-step next-steps flow
  (`.pa-flow-3`, new in `theme.scss`; stacks on phones).

## Checks

- `quarto render site` clean; every link between pages resolves to a page and anchor; all six old addresses are
  redirect pages to the new ones.

## Notes

- Preview: the session-scratchpad watcher must ignore the `<page>.html`, `<page>_files/` and `site_libs/` Quarto
  writes beside the sources while rendering, or it starts a second render mid-render (seen today: absolute
  `/page.html` links on one page and stray files in `site/`). Never run `quarto render site` by hand while it runs.
- `docs/handoffs/2026-12-07-demo-video.md` is still untracked and not in this change.
