"""README pictures from real TextEngine documents.

    python dev/examples/readme_gallery.py

Each PNG is a screenshot of an exported HTML page. The pages are written to a
temporary directory and are not part of the repository. The hero and the
theme pair are compositions of those screenshots. Gallery tiles keep each
note's own height. Nothing here is drawn by hand.
"""
from __future__ import annotations

import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright
from textengine import (
    Code,
    Equation,
    Export,
    Heading,
    List,
    Metric,
    Paragraph,
    Quote,
    Reference,
    Span,
    StyleParams,
    Text,
    ThemeParams,
    TypographyParams,
)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "images" / "readme"
SOURCE = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"
UNCERTAIN_2024 = "0.09"
UNCERTAIN_2023 = "0.10"


def note(*blocks, title, width=420, ink=False):
    return Text(
        *blocks,
        title=title,
        TypographyParams=TypographyParams(font_size=20, line_height=1.35, max_width=width),
        StyleParams=StyleParams(padding=22, border_width=1, border_color="#2b4655" if ink else "#dce5e9", radius=16),
        ThemeParams=ThemeParams(mode="ink", accent="#66d3d7") if ink else None,
    )


def documents():
# tile: brief
    brief = note(
        Paragraph("FIELD NOTE  /  2024", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("The year the mean crossed 422 ppm.", level=1),
        Paragraph([
            Span("The 2024 global annual mean is "),
            Span("422.79", bold=True),
            Span(" ppm."),
        ]),
        Metric(label="2024  /  NOAA GML", value="422.79", unit="ppm", uncertainty=UNCERTAIN_2024, source=SOURCE),
        Equation(r"x_{\mathrm{CO_2}}=\frac{n_{\mathrm{CO_2}}}{n_{\mathrm{dry\ air}}}"),
        Paragraph([
            Span("One part per million denotes "),
            Equation(r"10^{-6}", inline=True),
            Span("."),
        ]),
        title="Annual mean",
        width=640,
    )
# tile: protocol
    protocol = note(
        Paragraph("RECORD", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("The 2024 record.", level=1),
        Code(
            text='record = {"year": 2024, "mean_ppm": "422.79"}\n'
            'uncertainty_ppm = "0.09"\n'
            'witness = "1.0000000000000002"\n',
            language="python",
        ),
        title="Methods",
        width=480,
    )
# tile: witness
    witness = note(
        Paragraph("EXACT TEXT", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("Signed zero, and the 17-digit witness.", level=1),
        Metric(label="Signed zero", value="-0"),
        Paragraph([
            Span("The next witness is "),
            Span("1.0000000000000002", code=True),
            Span("."),
        ]),
        title="Witness",
        width=480,
    )
# tile: annual
    annual = note(
        Paragraph("TWO YEARS", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("2024 and 2023.", level=1),
        Metric(label="2024", value="422.79", unit="ppm", uncertainty=UNCERTAIN_2024),
        Metric(label="2023", value="419.35", unit="ppm", uncertainty=UNCERTAIN_2023),
        Reference(label="NOAA GML", content="Annual global mean, file revision 9 October 2026.", href=SOURCE),
        title="Two years",
    )
# tile: ratio
    ratio = note(
        Paragraph("RELATION", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("The ratio you wrote.", level=1),
        Equation(r"x_{\mathrm{CO_2}}=\frac{n_{\mathrm{CO_2}}}{n_{\mathrm{dry\ air}}}"),
        Paragraph([
            Span("One ppm denotes "),
            Equation(r"10^{-6}", inline=True),
            Span(". The page draws it."),
        ]),
        title="Ratio",
    )
# tile: findings
    findings = note(
        Paragraph("WHAT TRAVELS", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("Three things the next reader can check.", level=1),
        List([
            "The decimal text, including a signed zero.",
            "The unit on the value.",
            "The file the number came from.",
        ], ordered=True),
        title="Findings",
    )
# tile: scope
    scope = note(
        Paragraph("SCOPE", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("The mole fraction, typeset.", level=1),
        Equation(r"x_{\mathrm{CO_2}}=\frac{n_{\mathrm{CO_2}}}{n_{\mathrm{dry\ air}}}"),
        Quote([Paragraph("One part per million is the ratio written above.")]),
        title="Scope",
    )
# tile: ink
    ink = note(
        Paragraph("INK", StyleParams=StyleParams(color="#66d3d7", font_size=12, letter_spacing=1.6)),
        Heading("The same mean, on the dark surface.", level=1),
        Metric(label="2023", value="419.35", unit="ppm", uncertainty=UNCERTAIN_2023),
        title="Ink",
        ink=True,
    )
# tile: provenance
    provenance = note(
        Paragraph("PROVENANCE", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("419.35 ppm keeps its source.", level=1),
        Metric(label="2023", value="419.35", unit="ppm", uncertainty=UNCERTAIN_2023),
        Reference(label="NOAA GML", content="Annual global mean, file revision 9 October 2026.", href=SOURCE),
        title="Provenance",
    )
# tile: handover
    handover = note(
        Paragraph("HANDOVER", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("Check these three before you forward it.", level=1),
        Metric(label="2024 mean", value="422.79", unit="ppm"),
        List([
            "Signed zero still reads -0.",
            "The witness still has 17 digits.",
            "The uncertainty sentence is still the one you wrote.",
        ]),
        title="Handover",
    )
# tile: themes
    paper_pair = note(
        Paragraph("PAPER", StyleParams=StyleParams(color="#087e8b", font_size=12, letter_spacing=1.6)),
        Heading("419.35 ppm.", level=1),
        Metric(label="2023", value="419.35", unit="ppm", uncertainty=UNCERTAIN_2023),
        title="Paper pair",
        width=500,
    )
    ink_pair = note(
        Paragraph("INK", StyleParams=StyleParams(color="#66d3d7", font_size=12, letter_spacing=1.6)),
        Heading("419.35 ppm.", level=1),
        Metric(label="2023", value="419.35", unit="ppm", uncertainty=UNCERTAIN_2023),
        title="Ink pair",
        width=500,
        ink=True,
    )
# tile: example
    example = Text(
        Heading("The characters you supply are the value.", level=1),
        Metric(label="Signed zero", value="-0"),
        Paragraph([
            Span("The next witness is "),
            Span("1.0000000000000002", code=True),
            Span(". Signed zero and the witness sit beside the 2024 mean."),
        ]),
        Metric(label="2024 mean", value="422.79", unit="ppm", uncertainty=UNCERTAIN_2024),
        title="Field note",
        TypographyParams=TypographyParams(font_size=22, line_height=1.45, max_width=760),
        StyleParams=StyleParams(padding=28, border_width=1, border_color="#dce5e9", radius=16),
    )
    return {
        "brief": brief,
        "protocol": protocol,
        "witness": witness,
        "annual": annual,
        "ratio": ratio,
        "findings": findings,
        "scope": scope,
        "ink": ink,
        "provenance": provenance,
        "handover": handover,
        "paper_pair": paper_pair,
        "ink_pair": ink_pair,
        "example": example,
    }


def launch(playwright):
    for channel in ("chrome", "msedge"):
        try:
            return playwright.chromium.launch(channel=channel, headless=True)
        except Exception:
            continue
    return playwright.chromium.launch(headless=True)


def opaque_background(page, selector):
    return page.evaluate(
        """(selector) => {
          let el = document.querySelector(selector);
          while (el) {
            const bg = getComputedStyle(el).backgroundColor;
            const match = bg.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/);
            if (match && (match[4] === undefined || Number(match[4]) > 0.95)) return bg;
            el = el.parentElement;
          }
          return "rgb(255, 255, 255)";
        }""",
        selector,
    )


def shoot_surface(page, html_path, dest, width, height):
    page.set_viewport_size({"width": width, "height": height})
    page.goto(html_path.resolve().as_uri())
    page.wait_for_selector(".textengine-surface")
    page.evaluate("() => document.fonts.ready")
    if page.locator(".katex").count():
        page.wait_for_selector(".katex")
    background = opaque_background(page, ".textengine-surface")
    page.evaluate(
        """(bg) => {
          document.documentElement.style.background = bg;
          document.body.style.background = bg;
          document.body.style.margin = "0";
        }""",
        background,
    )
    box = page.locator(".textengine-surface").bounding_box()
    page.screenshot(path=str(dest), clip=box)
    return background


def compose(page, html, dest, width, height):
    path = dest.with_suffix(".frame.html")
    path.write_text(html, encoding="utf-8")
    page.set_viewport_size({"width": width, "height": height})
    page.goto(path.resolve().as_uri())
    page.locator(".sheet").screenshot(path=str(dest))
    path.unlink()


# tile: hero-shot
def hero(page, shots, dest):
    html = f"""<!doctype html><meta charset="utf-8">
<style>
  html, body {{ margin: 0; background: rgb(255, 255, 255); }}
  .sheet {{
    width: 1120px; box-sizing: border-box; padding: 16px;
    display: grid; grid-template-columns: 1.28fr 0.72fr; gap: 16px;
    background: rgb(255, 255, 255);
  }}
  .stack {{ display: grid; gap: 16px; align-content: start; }}
  img {{ width: 100%; height: auto; display: block; }}
</style>
<body><div class="sheet">
  <img src="{shots['brief'].resolve().as_uri()}">
  <div class="stack">
    <img src="{shots['protocol'].resolve().as_uri()}">
    <img src="{shots['witness'].resolve().as_uri()}">
  </div>
</div></body>"""
    compose(page, html, dest, 1160, 2200)


# tile: themes-shot
def themes(page, shots, dest):
    html = f"""<!doctype html><meta charset="utf-8">
<style>
  html, body {{ margin: 0; background: #e7eef2; }}
  .sheet {{
    width: 1080px; box-sizing: border-box; padding: 18px;
    display: grid; grid-template-columns: 1fr 1fr; gap: 18px;
    background: #e7eef2;
  }}
  img {{ width: 100%; height: auto; display: block; }}
</style>
<body><div class="sheet">
  <img src="{shots['paper_pair'].resolve().as_uri()}">
  <img src="{shots['ink_pair'].resolve().as_uri()}">
</div></body>"""
    compose(page, html, dest, 1120, 1400)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    built = documents()
    tiles = ["annual", "ratio", "witness", "protocol", "findings", "scope", "ink", "provenance", "handover"]
    wide = ["brief", "protocol", "witness", "paper_pair", "ink_pair", "example"]
    with tempfile.TemporaryDirectory(prefix="textengine-readme-") as tmp:
        folder = Path(tmp)
        for name, document in built.items():
            Export(document, folder / f"{name}.html")
        with sync_playwright() as playwright:
            browser = launch(playwright)
            page = browser.new_page(viewport={"width": 1280, "height": 1600}, device_scale_factor=2)
            page.emulate_media(reduced_motion="reduce")
            shots = {}
            backgrounds = {}
            for name in wide:
                dest = folder / f"{name}.png"
                backgrounds[name] = shoot_surface(page, folder / f"{name}.html", dest, 1280, 1600)
                shots[name] = dest
            for name in tiles:
                dest = folder / f"{name}.png"
                backgrounds[name] = shoot_surface(page, folder / f"{name}.html", dest, 1100, 1400)
                shots[name] = dest
            hero(page, shots, OUT / "hero.png")
            themes(page, shots, OUT / "themes.png")
            for name in tiles:
                (OUT / f"{name}.png").write_bytes(shots[name].read_bytes())
            (OUT / "example.png").write_bytes(shots["example"].read_bytes())
            browser.close()
    expected = ["hero", "themes", *tiles, "example"]
    missing = [name for name in expected if not (OUT / f"{name}.png").is_file()]
    if missing:
        raise SystemExit(f"missing screenshots: {missing}")
    print(f"wrote {len(expected)} pictures to {OUT}")


if __name__ == "__main__":
    main()
