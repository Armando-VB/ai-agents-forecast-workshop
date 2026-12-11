"""Render the forecast slide (HTML, and PPTX if python-pptx is installed).

Usage (from the repo root):
    python skills/forecast-slide/scripts/make_slide.py \
        --forecast team_outputs/team-e/final_forecast.csv \
        --content team_outputs/team-e/slide_content.json \
        --out team_outputs/team-e/final_forecast_slide

Writes <out>.html (open in a browser, print to PDF if needed), <out>.png (chart) and <out>.pptx.
"""
import argparse
import base64
import html
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "template.html"
INK, MUTED, ACCENT, BAND = "#1b1f24", "#6b7280", "#1f6feb", "#cfe0fb"


def short(x: float, cur: str) -> str:
    return f"{cur}{x / 1e6:.2f}M" if abs(x) >= 1e6 else f"{cur}{x / 1e3:.0f}K"


def chart(fc: pd.DataFrame, path: Path, cur: str) -> None:
    hist = pd.read_csv(ROOT / "data" / "weekly_sales.csv", parse_dates=["week_start"])
    hist = hist[hist.week_start >= "2010-06-01"]
    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=200)
    ax.plot(hist.week_start, hist.net_revenue / 1e3, color=MUTED, lw=1.6, label="Actual")
    ax.fill_between(fc.week_start, fc.p10 / 1e3, fc.p90 / 1e3, color=BAND, lw=0, label="P10-P90 range")
    ax.plot(fc.week_start, fc.p50 / 1e3, color=ACCENT, lw=2.4, label="Forecast (P50)")
    ax.set_ylabel(f"Weekly net revenue ({cur}K)", color=MUTED, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--forecast", required=True)
    ap.add_argument("--content", required=True)
    ap.add_argument("--out", default="team_outputs/team-e/final_forecast_slide")
    a = ap.parse_args()

    fc = pd.read_csv(ROOT / a.forecast, parse_dates=["week_start"])
    c = json.loads((ROOT / a.content).read_text())
    cur = c.get("currency", "£")
    out = ROOT / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    png = out.with_suffix(".png")
    chart(fc, png, cur)

    p10, p50, p90 = fc.p10.sum(), fc.p50.sum(), fc.p90.sum()
    lis = lambda xs: "".join(f"<li>{html.escape(x)}</li>" for x in xs)  # noqa: E731
    page = TEMPLATE.read_text()
    for k, v in {
        "HEADLINE": html.escape(c["headline"]), "SUBTITLE": html.escape(c["subtitle"]),
        "P50": short(p50, cur), "RANGE": f"{short(p10, cur)} - {short(p90, cur)}",
        "CHART": base64.b64encode(png.read_bytes()).decode(),
        "DRIVERS": lis(c["drivers"]), "RISKS": lis(c["risks"]), "ASK": html.escape(c["ask"]),
        "METHOD": html.escape(c["method_note"]), "TEAM": html.escape(c["team"]),
    }.items():
        page = page.replace("{{" + k + "}}", v)
    out.with_suffix(".html").write_text(page)
    print("slide ->", out.with_suffix(".html"))

    try:
        from pptx import Presentation
        from pptx.dml.color import RGBColor
        from pptx.util import Inches, Pt
    except ImportError:
        print("python-pptx not installed: skipped .pptx (pip install python-pptx)")
        return
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    s = prs.slides.add_slide(prs.slide_layouts[6])

    def box(x, y, w, h, lines, size, bold=False, color=INK):
        tf = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
        tf.word_wrap = True
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            p.font.size, p.font.bold = Pt(size), bold
            p.font.color.rgb = RGBColor.from_string(color.lstrip("#"))

    box(0.6, 0.4, 12, 1.0, [c["headline"]], 28, True)
    box(0.6, 1.25, 12, 0.5, [c["subtitle"]], 14, color=MUTED)
    s.shapes.add_picture(str(png), Inches(0.6), Inches(1.9), width=Inches(7.4))
    box(8.6, 1.9, 4.3, 1.3, [short(p50, cur), f"likely range {short(p10, cur)} - {short(p90, cur)}"], 32, True, ACCENT)
    box(8.6, 3.3, 4.3, 1.8, ["What drives it"] + [f"• {d}" for d in c["drivers"]], 12)
    box(8.6, 5.1, 4.3, 1.3, ["Risks"] + [f"• {r}" for r in c["risks"]], 12)
    box(0.6, 6.15, 7.6, 0.5, [f"Recommendation: {c['ask']}"], 14, True)
    box(0.6, 6.8, 12, 0.5, [f"{c['method_note']}   |   {c['team']}"], 9, color=MUTED)
    prs.save(out.with_suffix(".pptx"))
    print("slide ->", out.with_suffix(".pptx"))


if __name__ == "__main__":
    main()
