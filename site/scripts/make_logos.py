"""Write the margin logos (Columbia's crown x Merck, under each page's table of contents) into site/_margin_logos.md.

    uv run python site/scripts/make_logos.py [--variant full|mono|mark]

Columbia's crown is images/logos/columbia.png (the same file as the Qual2Cast site). Merck's logo comes from
images/logos/source/merck.svg (Wikimedia Commons, "File:Merck Logo.svg", Merck & Co., Inc.) and is written inline,
so theme.scss can colour it for light and dark mode:

    full  the teal emblem and the MERCK wordmark (wordmark in the page's ink, so it turns light in dark mode)
    mono  emblem and wordmark both in the page's ink, as a reversed logo would be
    mark  the teal emblem alone
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
SOURCE = SITE / "images" / "logos" / "source" / "merck.svg"
OUT = SITE / "_margin_logos.md"

# The emblem fills (5, 5) to (305, 305) of the source's 1037.774 x 310 viewBox; the wordmark runs to x 1033.
VIEWBOX = {"full": "0 0 1037.774 310", "mono": "0 0 1037.774 310", "mark": "0 0 310 310"}
MARK_FILL = "#007a73"


def merck_svg(variant: str) -> str:
    svg = SOURCE.read_text(encoding="utf-8")
    group = re.search(r'<g transform="([^"]+)"', svg).group(1)
    paths = []
    for attrs in re.findall(r"<path([^>]*)/>", svg):
        d = re.search(r'd="([^"]+)"', attrs).group(1)
        transform = re.search(r'transform="([^"]+)"', attrs)
        is_mark = MARK_FILL in attrs
        if variant == "mark" and not is_mark:
            continue
        cls = "pa-merck-mark" if is_mark else "pa-merck-word"
        extra = f' transform="{transform.group(1)}"' if transform else ""
        paths.append(f'<path class="{cls}" d="{d}"{extra}/>')
    return (
        f'<svg class="pa-logo-merck pa-logo-merck-{variant}" viewBox="{VIEWBOX[variant]}" role="img" aria-label="Merck">'
        f'<g transform="{group}">{"".join(paths)}</g></svg>'
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--variant", choices=sorted(VIEWBOX), default="full")
    variant = parser.parse_args().variant
    OUT.write_text(
        "```{=html}\n"
        '<div class="pa-logos">\n'
        '  <img class="pa-logo-columbia" src="images/logos/columbia.png" alt="Columbia University">\n'
        '  <span class="pa-logos-x" aria-hidden="true">×</span>\n'
        f"  {merck_svg(variant)}\n"
        "</div>\n"
        "```\n",
        encoding="utf-8",
    )
    print(f"wrote {OUT.relative_to(SITE.parent)} ({variant})")


if __name__ == "__main__":
    main()
