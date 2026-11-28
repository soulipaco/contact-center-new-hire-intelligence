"""Build the README's "How it works" diagram from the repository itself.

    python docs/brand/build.py

Writes ``docs/img/how-it-works-light.svg`` and ``docs/img/how-it-works-dark.svg``.
Standard library only. Every count drawn here is read from a repository file, so the
picture cannot drift from what ships:

- input contracts: ``contracts/*.yml``
- learning-curve families, forecast horizon and interval: ``lakehouse/notebooks/03_*.py``
  and ``04_*.py``
- Genie tables and benchmark questions: ``genie/serialized/*.geniespace.json``
- dashboard pages and datasets: ``dashboard/*.lvdash.json``
- contract tests: ``tests/test_*.py``

Every word in the figure is set here, in code.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IMG = ROOT / "docs" / "img"

THEMES = {
    "light": {
        "bg": "#f7f5f0", "card": "#ffffff", "ink": "#1e2a32", "muted": "#5b6670",
        "line": "#d9d4c7", "accent": "#6b5bb5", "accent_soft": "#ebe8f6",
        "blue": "#1f5f8b", "blue_soft": "#dde8f1",
    },
    "dark": {
        "bg": "#0d1117", "card": "#161b22", "ink": "#e6edf3", "muted": "#9aa7b4",
        "line": "#30363d", "accent": "#a597e6", "accent_soft": "#25203d",
        "blue": "#6ea8d8", "blue_soft": "#16293a",
    },
}

SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, Menlo, monospace"


# --------------------------------------------------------------------------- facts


def facts() -> dict[str, object]:
    """Read every number the diagram shows from the files that define it."""
    curves = (ROOT / "lakehouse" / "notebooks" / "03_train_learning_curves.py").read_text(encoding="utf-8")
    families = re.search(r"for model_type in \[([^\]]+)\]", curves)
    forecast = (ROOT / "lakehouse" / "notebooks" / "04_forecast_prophet.py").read_text(encoding="utf-8")
    periods = re.search(r"make_future_dataframe\(periods=(\d+)", forecast)
    interval = re.search(r"Prophet\(interval_width=([0-9.]+)", forecast)
    genie = json.loads(next((ROOT / "genie" / "serialized").glob("*.geniespace.json")).read_text(encoding="utf-8"))
    dash = json.loads(next((ROOT / "dashboard").glob("*.lvdash.json")).read_text(encoding="utf-8"))
    tests = sum(
        len(re.findall(r"^def test_", p.read_text(encoding="utf-8"), re.MULTILINE))
        for p in (ROOT / "tests").glob("test_*.py")
    )
    if not (families and periods and interval):
        raise SystemExit("build.py: could not read the model settings from the notebooks")
    return {
        "inputs": len(list((ROOT / "contracts").glob("*.yml"))),
        "families": len(re.findall(r'"(\w+)"', families.group(1))),
        "horizon": int(periods.group(1)),
        "interval": round(float(interval.group(1)) * 100),
        "genie_tables": len(genie["data_sources"]["tables"]),
        "benchmarks": len(genie["benchmarks"]["questions"]),
        "pages": len(dash["pages"]),
        "datasets": len(dash["datasets"]),
        "tests": tests,
    }


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# --------------------------------------------------------------------------- shapes


def box(p, t, x, y, w, h, title, sub, *, fill=None, stroke=None, title_col=None, dashed=False):
    dash = ' stroke-dasharray="6 5"' if dashed else ""
    p.append(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill or t["card"]}" '
        f'stroke="{stroke or t["line"]}" stroke-width="1.5"{dash}/>'
    )
    p.append(
        f'<text x="{x + w / 2}" y="{y + 30}" text-anchor="middle" font-family="{SANS}" font-size="15" '
        f'font-weight="600" fill="{title_col or t["ink"]}">{esc(title)}</text>'
    )
    for k, line in enumerate(sub):
        p.append(
            f'<text x="{x + w / 2}" y="{y + 54 + k * 18}" text-anchor="middle" font-family="{SANS}" '
            f'font-size="12.5" fill="{t["muted"]}">{esc(line)}</text>'
        )


def arrow(p, t, x1, y1, x2, y2, colour=None):
    c = colour or t["muted"]
    p.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c}" stroke-width="1.8" fill="none"/>')
    if y1 == y2:
        s = 1 if x2 > x1 else -1
        p.append(f'<path d="M{x2},{y2} l{-8 * s},-5 l0,10 z" fill="{c}"/>')
    else:
        s = 1 if y2 > y1 else -1
        p.append(f'<path d="M{x2},{y2} l-5,{-8 * s} l10,0 z" fill="{c}"/>')


# --------------------------------------------------------------------------- diagram


def diagram_svg(theme: str, f: dict[str, object]) -> str:
    t = THEMES[theme]
    w, h = 1200, 420
    p = [
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            'aria-label="How four governed tables become a readiness system: validate and build, a medallion '
            'lakehouse, learning curves and forecasts, governed serving views, then the AI/BI dashboard, '
            'the Genie space and optional Action Intelligence">'
        ),
        f'<rect width="{w}" height="{h}" rx="16" fill="{t["bg"]}"/>',
    ]

    # the pipeline, one row
    bw, bh, gap = 210, 112, 24
    y = 40
    xs = [27 + i * (bw + gap) for i in range(5)]
    box(p, t, xs[0], y, bw, bh, f"Bring {f['inputs']} tables",
        ["observations · assignments", "targets · training classes", "mapped to canonical contracts"])
    box(p, t, xs[1], y, bw, bh, "Validate and build",
        ["the CLI checks the mappings", "and renders a reviewable", "Databricks Asset Bundle"],
        stroke=t["blue"], title_col=t["blue"])
    box(p, t, xs[2], y, bw, bh, "Build the lakehouse",
        ["Bronze adapter, Silver SCD2,", "Gold metrics, sigma bands", "and volume reliability"])
    box(p, t, xs[3], y, bw, bh, "Fit and forecast",
        [f"{f['families']} curve families per cohort", "and KPI, winners in MLflow;",
         f"Prophet: {f['horizon']} months, {f['interval']}% band"])
    box(p, t, xs[4], y, bw, bh, "Publish governed views",
        [f"{f['genie_tables']} semantic views for Genie", "plus presentation views,", "fail-fast acceptance checks"],
        fill=t["accent_soft"], stroke=t["accent"], title_col=t["accent"])
    for i in range(4):
        arrow(p, t, xs[i] + bw, y + bh / 2, xs[i + 1] - 4, y + bh / 2)

    # the decision surfaces, below the last three columns
    oy, oh = 262, 96
    fork_y = oy - 34
    cx = xs[4] + bw / 2
    p.append(f'<path d="M{cx},{y + bh} L{cx},{fork_y}" stroke="{t["muted"]}" stroke-width="1.8" fill="none"/>')
    p.append(
        f'<path d="M{xs[2] + bw / 2},{fork_y} L{cx},{fork_y}" stroke="{t["muted"]}" stroke-width="1.8" fill="none"/>'
    )
    for x in xs[2:]:
        arrow(p, t, x + bw / 2, fork_y, x + bw / 2, oy - 4)
    box(p, t, xs[2], oy, bw, oh, "AI/BI dashboard",
        [f"{f['pages']} pages over {f['datasets']} datasets:", "readiness, volume, control"])
    box(p, t, xs[3], oy, bw, oh, "Genie space",
        [f"{f['genie_tables']} tables, {f['benchmarks']} benchmark", "questions, plain-language Q&A"])
    box(p, t, xs[4], oy, bw, oh, "Action Intelligence",
        ["optional: Genie research +", "playbook → action plan"], stroke=t["accent"], dashed=True)
    # Genie feeds Action Intelligence
    arrow(p, t, xs[3] + bw, oy + oh / 2 + 18, xs[4] - 4, oy + oh / 2 + 18, colour=t["accent"])

    # the gates, bottom-left
    gx, gw = xs[0], xs[1] + bw - xs[0]
    p.append(
        f'<rect x="{gx}" y="{oy}" width="{gw}" height="{oh}" rx="12" fill="{t["blue_soft"]}"/>'
        f'<text x="{gx + 20}" y="{oy + 30}" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["blue"]}">'
        "Gates on every push, in CI</text>"
        f'<text x="{gx + 20}" y="{oy + 54}" font-family="{SANS}" font-size="12.5" fill="{t["muted"]}">'
        "configuration validation · Genie and dashboard rebuild</text>"
        f'<text x="{gx + 20}" y="{oy + 72}" font-family="{SANS}" font-size="12.5" fill="{t["muted"]}">'
        f"privacy scan · {f['tests']} artifact contract tests</text>"
    )

    p.append(
        f'<text x="{w / 2}" y="{h - 22}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{t["muted"]}">'
        "The repository is the source of truth: one bundle deploys the lakehouse, models, dashboard, "
        "Genie space and workflows.</text>"
    )
    p.append("</svg>")
    return "\n".join(p)


def main() -> None:
    IMG.mkdir(parents=True, exist_ok=True)
    f = facts()
    for theme in ("light", "dark"):
        (IMG / f"how-it-works-{theme}.svg").write_text(diagram_svg(theme, f), encoding="utf-8")


if __name__ == "__main__":
    main()
