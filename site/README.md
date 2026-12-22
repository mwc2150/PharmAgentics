# site/

The PharmAgentics project website: a Quarto book, one short page per section, served on GitHub Pages at
<https://mwc2150.github.io/PharmAgentics/>. It is the course write-up for the teacher and the public face of the
project. Modelled on the Qual2Cast site; the look is the web app's (DESIGN.md at the repo root).

## Pages

File names follow the chapter titles. Each renamed page lists its old address under `aliases`, so links to
`briefing.html` and the like still redirect.

| File | Page |
| :- | :- |
| `index.qmd` | §1 Overview: the problem, how it works (the platform, claim tokens), users and requirements, synthetic data, the demo login |
| `weekly-briefing.qmd` | §2 Weekly Briefing: how a briefing is made, the three builds, the demo, the time it saves |
| `forecast-explanation.qmd` | §3 Forecast Explanation: how an answer is made, the worked example, the two engines, the demo |
| `evals-and-results.qmd` | §4 Evals and Results: how we test (personas to golden set, planted events), then the Briefing and Forecast results |
| `conclusion.qmd` | §5 Conclusion: what we learned (three cards), where it falls short, what's next |
| `acknowledgements.qmd` | Acknowledgements (unnumbered) |
| `commercial-drivers.qmd`, `forecast-miss-split.qmd`, `glossary.qmd` | Appendices A to C |

Numbers come from the final presentation (December 2026) and, for the Briefing results, the root README's Results
(2026-12-10). The final presentation is the source of truth for the Forecast numbers.

## Still to fill in

- **Demo videos.** `weekly-briefing.qmd` and `forecast-explanation.qmd` each have a commented-out "Demo video" line under `## Demo`;
  replace the comment with the link.

## Working on it

    quarto preview site --port 8765 --no-browser   # http://127.0.0.1:8765, re-renders a page when you save it

A change to `theme.scss`, `theme-dark.scss` or `_quarto.yml` needs a full `quarto render site` (the preview does not
rebuild the theme); refresh the page after it.

- **Charts:** `uv run python site/scripts/make_charts.py` writes the three inline SVG charts in `charts/` from the
  numbers in the script (each with its slide). They carry no colours; `theme.scss` colours them for light and dark.
- **Logos:** `uv run python site/scripts/make_logos.py --variant full|mono|mark` writes `_margin_logos.md`
  (Columbia's crown x Merck, under each page's table of contents). Merck's logo is `images/logos/source/merck.svg`
  (Wikimedia Commons, "File:Merck Logo.svg"); the crown is the Qual2Cast site's.
- **Screenshots** in `images/` are crops of `docs/img/`.

## Look

The web app's tokens (`frontend/figma-make/src/index.css`): dark by default with a light toggle in the sidebar, Space
Grotesk for headings and figures, IBM Plex Sans for text (self-hosted, licences in `fonts/`), one seafoam accent
for links, focus, the current page and the block behind each chapter title, and solid panels on a hard offset slab.

- `theme.scss`: every token, font and rule (light values); `theme-dark.scss`: the dark values.
- `_hooks.html`: adds one styling hook (the Overview heading's text), no words.
- Print is a plain light page whichever theme is on screen.

## Build and deploy

[`.github/workflows/site.yml`](../.github/workflows/site.yml) renders the site on every pull request that touches
`site/` and deploys it to GitHub Pages on a push to `main`. Pages must be turned on once: Settings > Pages >
Source: GitHub Actions. Built HTML (`_site/`) is never committed.
