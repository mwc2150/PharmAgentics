---
branch: michael
lane: shared
next: Michael reads the pages, picks the Merck logo variant and adds the two demo links; then commit, PR, turn on Pages
---

# Project site (site/), 2026-12-19

A Quarto book in `site/`, modelled on the Qual2Cast site, that doubles as the course write-up for the teacher. One
short page per section, in the final presentation's order: §1 Overview, §2 Users and requirements, §3 Synthetic
data, §4 How it works, §5 Weekly Briefing, §6 Forecast Explanation, §7 How we test, §8 Results, §9 Lessons, limits
and next steps, Acknowledgements, and appendices A Commercial drivers, B How the forecast miss is split, C Glossary.
`site/README.md` has the layout and the commands.

## Decisions (Michael, 2026-12-19)

- One page per section, brief, not a hard page limit.
- The look is the web app's: Space Grotesk and IBM Plex Sans, the seafoam accent, solid panels on the hard slab,
  `index.css` tokens. Dark is the default with a light toggle; print is always light.
- Logos: Columbia's crown x Merck under each page's table of contents. Three variants are offered
  (`site/scripts/make_logos.py --variant full|mono|mark`); `full` is in place.
- The time-saved estimate leads the Overview as the main value, marked as an estimate a pilot would measure.
- Forecast numbers follow the final presentation, with the caveat that they are development questions and Forecast
  has no held-out set yet.
- No Remotion video. Each use case has a commented-out "Demo video" slot for the class demo links.

## What was built

- `site/_quarto.yml`, `theme.scss`, `theme-dark.scss`, `_hooks.html`, `_margin_logos.md`, 13 pages.
- `site/scripts/make_charts.py`: three inline SVG charts (forecast waterfall, key facts development vs held-out,
  golden-number recall), coloured by the theme. Chart colours checked with the dataviz palette validator: the
  context grey is `#6e6e78` dark and `#9aa1b4` light; every bar is also labelled.
- `site/images/`: crops of `docs/img/` screenshots, the Pa mark, favicon and the og card.
- `.github/workflows/site.yml`: renders on pull requests, deploys to Pages on push to `main`.
- `.gitignore`: `site/_site/`, `site/.quarto/`.

## Checked

Rendered with Quarto 1.9.37, no errors or warnings. Screenshots of every page in dark at 1440 px, three pages in
light, four at 390 px (no horizontal overflow). Both fonts load; dark is the default in a fresh browser.

## Open

- Nothing is committed or pushed yet.
- After merge: Settings > Pages > Source: GitHub Actions (one time), then the workflow deploys.
- The talk said the time saved is "a hundred workdays a year"; 50 hours a week is about 300 workdays a year, so the
  site states only the weekly figure.
- The §5 demo paragraph (Lipidara, Mid-Atlantic, June 1, 2026) is from the talk and the 2026-12-14 demo notes;
  Michael to confirm the wording.
- Before the site is public, consider checking with Dr. Admasu about the Merck logo and his name.
