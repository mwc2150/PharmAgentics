"""Write the site's three charts as inline SVG includes in site/charts/.

    uv run python site/scripts/make_charts.py

Every number here is copied from the final presentation (PharmAgentics_Final_Presentation_v2): the slide is named
beside each one. The charts carry no colours of their own: theme.scss colours the classes (pa-accent, pa-context,
pa-hollow ...) from the page's tokens, so they follow the light/dark toggle. Every value is printed beside its mark,
and each mark has a <title> for a hover readout.
"""

from __future__ import annotations

from html import escape
from pathlib import Path

CHARTS = Path(__file__).resolve().parents[1] / "charts"
MINUS = "−"


def num(v: float) -> str:
    return f"{v:,.0f}".replace("-", MINUS)


def t(x: float, y: float, s: str, cls: str = "", anchor: str = "start") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{c}>{escape(s)}</text>'


def svg(name: str, w: int, h: int, title: str, desc: str, body: list[str]) -> str:
    return (
        f'<svg class="pa-chart" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{name}-t {name}-d">'
        f'<title id="{name}-t">{escape(title)}</title><desc id="{name}-d">{escape(desc)}</desc>'
        + "".join(body)
        + "</svg>"
    )


def write(name: str, markup: str) -> None:
    CHARTS.mkdir(exist_ok=True)
    (CHARTS / f"_{name}.md").write_text("```{=html}\n" + markup + "\n```\n", encoding="utf-8")


def rounded_top(x: float, y: float, w: float, h: float, r: float = 4) -> str:
    """A column from a baseline: rounded at the data end (top), square at the baseline."""
    r = min(r, h / 2, w / 2)
    return (
        f"M{x:.1f},{y + h:.1f} V{y + r:.1f} Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} H{x + w - r:.1f} "
        f"Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f} V{y + h:.1f} Z"
    )


def rounded_right(x: float, y: float, w: float, h: float, r: float = 4) -> str:
    """A bar from a left baseline: rounded at the data end (right), square at the baseline."""
    r = min(r, h / 2, w / 2)
    return (
        f"M{x:.1f},{y:.1f} H{x + w - r:.1f} Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f} V{y + h - r:.1f} "
        f"Q{x + w:.1f},{y + h:.1f} {x + w - r:.1f},{y + h:.1f} H{x:.1f} Z"
    )


def waterfall() -> None:
    """Slide 10: Cardiovela, national, week of Aug 24, 2026. Miss -1,036 = -655 - 213 - 32 - 136."""
    forecast, actual = 5141, 4105
    steps = [("Metacora launch", -655), ("Southeast coverage lapse", -213), ("Usual forecast bias", -32), ("Unexplained", -136)]
    assert forecast + sum(v for _, v in steps) == actual
    w, h, left, right, top, bottom = 680, 300, 52, 12, 30, 56
    lo, hi = 3500, 5300
    pw, ph = w - left - right, h - top - bottom
    y = lambda v: top + (hi - v) / (hi - lo) * ph  # noqa: E731
    slot, bw = pw / 6, 24
    cx = lambda i: left + slot * i + slot / 2  # noqa: E731
    body = []
    for tick in (3500, 4000, 4500, 5000):
        body.append(f'<line class="pa-grid" x1="{left}" x2="{w - right}" y1="{y(tick):.1f}" y2="{y(tick):.1f}"/>')
        body.append(t(left - 8, y(tick) + 4, num(tick), anchor="end"))
    labels = [["Forecast"], ["Metacora", "launch"], ["Southeast", "coverage lapse"], ["Usual", "forecast bias"], ["Unexplained"], ["Actual"]]
    level = forecast
    bars = [("Forecast", forecast, None)]
    for name, v in steps:
        bars.append((name, level, level + v))
        level += v
    bars.append(("Actual", actual, None))
    for i, (name, a, b) in enumerate(bars):
        x = cx(i) - bw / 2
        if b is None:  # a total, from the axis floor
            body.append(f'<g class="pa-mark"><title>{name}: {num(a)} TRx</title>'
                        f'<path class="pa-context" d="{rounded_top(x, y(a), bw, y(lo) - y(a))}"/></g>')
            body.append(t(cx(i), y(a) - 8, num(a), "pa-val", "middle"))
        else:
            hgt = max(y(b) - y(a), 1.5)
            cls = "pa-hollow" if name == "Unexplained" else "pa-accent"
            inset = 0.75 if cls == "pa-hollow" else 0
            r = min(3, hgt / 2)
            body.append(f'<g class="pa-mark"><title>{name}: {num(b - a)} TRx</title>'
                        f'<rect class="{cls}" x="{x + inset:.1f}" y="{y(a) + inset:.1f}" width="{bw - 2 * inset:.1f}" '
                        f'height="{hgt - 2 * inset:.1f}" rx="{r:.1f}"/></g>')
            body.append(t(cx(i), y(a) - 8, num(b - a), "pa-val", "middle"))
        if i < len(bars) - 1:  # the hairline that carries the running level to the next column
            run = b if b is not None else a
            body.append(f'<line class="pa-connector" x1="{x + bw:.1f}" x2="{cx(i + 1) - bw / 2:.1f}" y1="{y(run):.1f}" y2="{y(run):.1f}"/>')
        for k, line in enumerate(labels[i]):
            body.append(t(cx(i), top + ph + 20 + 15 * k, line, "pa-cat", "middle"))
    desc = (f"Waterfall from forecast {num(forecast)} TRx to actual {num(actual)} TRx: "
            + ", ".join(f"{n} {num(v)}" for n, v in steps) + ". The axis starts at 3,500 TRx.")
    write("waterfall", svg("wf", w, h, "How the forecast miss splits into drivers", desc, body))


def key_facts() -> None:
    """Slide 14: key facts stated correctly, development vs held-out questions, target 0.85."""
    rows = [("Cardiovela, scripted", 0.94, 0.71), ("Cardiovela, agent", 0.94, 0.75),
            ("Lipidara, scripted", 0.89, 0.82), ("Lipidara, agent", 0.92, 0.82)]
    w, row_h, top, bottom, x0, x1 = 680, 42, 58, 30, 190, 650
    h = top + row_h * len(rows) + bottom
    lo, hi = 0.6, 1.0
    x = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)  # noqa: E731
    body = []
    # legend: filled = development, hollow = held out
    body.append('<circle class="pa-dot-dev" cx="6" cy="12" r="5.5"/>')
    body.append(t(18, 16, "Development questions", "pa-cat"))
    body.append('<circle class="pa-dot-held" cx="188" cy="12" r="5"/>')
    body.append(t(200, 16, "Held-out questions", "pa-cat"))
    plot_top, plot_bottom = top - 10, top + row_h * len(rows) - 10
    for tick in (0.6, 0.7, 0.8, 0.9, 1.0):
        body.append(f'<line class="pa-grid" x1="{x(tick):.1f}" x2="{x(tick):.1f}" y1="{plot_top}" y2="{plot_bottom}"/>')
        body.append(t(x(tick), plot_bottom + 18, f"{tick:.1f}", anchor="middle"))
    body.append(f'<line class="pa-target" x1="{x(0.85):.1f}" x2="{x(0.85):.1f}" y1="{plot_top - 6}" y2="{plot_bottom}"/>')
    body.append(t(x(0.85), plot_top - 12, "Target 0.85", "pa-cat", "middle"))
    for i, (name, dev, held) in enumerate(rows):
        cy = top + row_h * i + row_h / 2 - 10
        body.append(t(0, cy + 4, name, "pa-cat"))
        body.append(f'<line class="pa-link" x1="{x(held):.1f}" x2="{x(dev):.1f}" y1="{cy:.1f}" y2="{cy:.1f}"/>')
        body.append(f'<g class="pa-mark"><title>{name}, held-out questions: {held:.2f}</title>'
                    f'<circle class="pa-dot-held" cx="{x(held):.1f}" cy="{cy:.1f}" r="5"/></g>')
        body.append(f'<g class="pa-mark"><title>{name}, development questions: {dev:.2f}</title>'
                    f'<circle class="pa-dot-dev" cx="{x(dev):.1f}" cy="{cy:.1f}" r="5.5"/></g>')
        body.append(t(x(held) - 11, cy + 4, f"{held:.2f}", "pa-val", "end"))
        body.append(t(x(dev) + 11, cy + 4, f"{dev:.2f}", "pa-val"))
    desc = "; ".join(f"{n}: development {d:.2f}, held-out {o:.2f}" for n, d, o in rows) + ". Target 0.85."
    write("keyfacts", svg("kf", w, h, "Key facts stated correctly, by brand and engine", desc, body))


def recall() -> None:
    """Slide 15: golden-number recall. No-data model on the original 42 questions; the others on the 18 Forecast ones."""
    rows = [("Model with no data access", 0.064, False), ("Original scripted baseline", 0.293, False),
            ("Forecast engine today", 0.665, True)]
    w, row_h, top, bottom, x0, x1, bh = 680, 40, 8, 30, 200, 640, 20
    h = top + row_h * len(rows) + bottom
    x = lambda v: x0 + v * (x1 - x0)  # noqa: E731
    body = []
    plot_bottom = top + row_h * len(rows)
    for tick in (0, 0.25, 0.5, 0.75, 1.0):
        body.append(f'<line class="pa-grid" x1="{x(tick):.1f}" x2="{x(tick):.1f}" y1="{top}" y2="{plot_bottom}"/>')
        body.append(t(x(tick), plot_bottom + 18, f"{tick:g}", anchor="middle"))
    for i, (name, v, today) in enumerate(rows):
        cy = top + row_h * i + row_h / 2
        body.append(t(0, cy + 4, name, "pa-cat"))
        cls = "pa-accent" if today else "pa-context"
        body.append(f'<g class="pa-mark"><title>{name}: {v:.3f}</title>'
                    f'<path class="{cls}" d="{rounded_right(x0, cy - bh / 2, x(v) - x0, bh)}"/></g>')
        body.append(t(x(v) + 8, cy + 4, f"{v:.3f}", "pa-val"))
    desc = "; ".join(f"{n}: {v:.3f}" for n, v, _ in rows) + "."
    write("recall", svg("rc", w, h, "Golden-number recall, Forecast Explanation", desc, body))


if __name__ == "__main__":
    waterfall()
    key_facts()
    recall()
    print("wrote", ", ".join(sorted(p.name for p in CHARTS.glob("_*.md"))))
