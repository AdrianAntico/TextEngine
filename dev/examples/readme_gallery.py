"""README pictures from real TextEngine documents.

    python dev/examples/readme_gallery.py

Each PNG is a screenshot of an exported HTML page. The pages are written to a
temporary directory and are not part of the repository. The hero is a
composition of those screenshots. Gallery tiles share one frame so the grid
is even. Nothing here is drawn by hand.
"""
from __future__ import annotations

import struct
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
CARD = StyleParams(padding=28, border_width=1, border_color="#dce5e9", radius=16)
INK_CARD = StyleParams(padding=28, border_width=1, border_color="#2b4655", radius=16)
KICKER = StyleParams(color="#087e8b", font_size=12, letter_spacing=2)
INK_KICKER = StyleParams(color="#66d3d7", font_size=12, letter_spacing=2)
HERO = (1680, 980)


def note(*blocks, title, width=1040, ink=False):
    return Text(
        *blocks,
        title=title,
        TypographyParams=TypographyParams(font_size=22, line_height=1.45, max_width=width),
        StyleParams=INK_CARD if ink else CARD,
        ThemeParams=ThemeParams(mode="ink", accent="#66d3d7") if ink else None,
    )


def documents():
    brief = note(
        Paragraph("FIELD NOTE  /  2024", StyleParams=KICKER),
        Heading("The year the mean crossed 422 ppm.", level=1),
        Paragraph([
            Span("The supplied 2024 global annual mean is "),
            Span("422.79", bold=True),
            Span(" ppm. The uncertainty, 0.09 ppm, was supplied with it. It is not a confidence interval."),
        ]),
        Metric(
            "2024  /  NOAA GML",
            "422.79",
            "ppm",
            uncertainty="Supplied uncertainty 0.09 ppm. Not a confidence interval.",
            source=SOURCE,
        ),
        Equation(r"x_{\mathrm{CO_2}}=\frac{n_{\mathrm{CO_2}}}{n_{\mathrm{dry\ air}}}"),
        Paragraph([
            Span("One part per million denotes "),
            Equation(r"10^{-6}", inline=True),
            Span(". TextEngine typesets the expression. It does not evaluate it."),
        ]),
        title="Annual mean",
        width=980,
    )
    protocol = note(
        Paragraph("DISPLAYED, NOT RUN", StyleParams=KICKER),
        Heading("The record stays text.", level=1),
        Code(
            'record = {"year": 2024, "mean_ppm": "422.79"}\n'
            'uncertainty_ppm = "0.09"\n'
            'witness = "1.0000000000000002"\n',
            language="python",
        ),
        Paragraph("The block is highlighted on the page. The page does not execute it."),
        title="Methods",
        width=640,
    )
    witness = note(
        Paragraph("EXACT TEXT", StyleParams=KICKER),
        Heading("The characters you supply are the value.", level=1),
        Metric("Signed zero", "-0"),
        Paragraph([
            Span("The next witness is "),
            Span("1.0000000000000002", code=True),
            Span(". Neither value is passed through a binary float."),
        ]),
        title="Witness",
        width=640,
    )
    annual = note(
        Paragraph("TWO SUPPLIED YEARS", StyleParams=KICKER),
        Heading("2024 and 2023, as the file states them.", level=1),
        Paragraph("Both means and both uncertainties were copied from the NOAA annual file. TextEngine did not difference them."),
        Metric("2024", "422.79", "ppm", uncertainty="Supplied uncertainty 0.09 ppm. Not a confidence interval.", source=SOURCE),
        Metric("2023", "419.35", "ppm", uncertainty="Supplied uncertainty 0.10 ppm. Not a confidence interval.", source=SOURCE),
        Reference("NOAA GML", "Annual global mean, file revision 9 October 2026.", SOURCE),
        title="Two years",
    )
    ratio = note(
        Paragraph("RELATION", StyleParams=KICKER),
        Heading("Concentration is a ratio you write, not a result.", level=1),
        Equation(r"x_{\mathrm{CO_2}}=\frac{n_{\mathrm{CO_2}}}{n_{\mathrm{dry\ air}}}"),
        Paragraph([
            Span("Dry air is the denominator you named. One ppm denotes "),
            Equation(r"10^{-6}", inline=True),
            Span(". KaTeX draws the expression. Nothing in the page solves it."),
        ]),
        Quote([
            Paragraph("The expression defines dry-air mole fraction. It does not calculate atmospheric concentration."),
        ]),
        title="Ratio",
    )
    findings = note(
        Paragraph("WHAT TRAVELS WITH A VALUE", StyleParams=KICKER),
        Heading("Three things the reader can check.", level=1),
        Paragraph("A metric is finished when the reader can see the text, the unit, and the source without opening another file."),
        List([
            "The decimal text you supplied, including a signed zero",
            "The unit, written beside the value",
            "The source, when you supplied one",
        ], ordered=True),
        Paragraph([
            Span("The witness "),
            Span("1.0000000000000002", code=True),
            Span(" is the same kind of text."),
        ]),
        title="Findings",
    )
    scope = note(
        Paragraph("SCOPE", StyleParams=KICKER),
        Heading("Say what the number is not.", level=1),
        Quote([
            Paragraph("The expression defines dry-air mole fraction. It does not calculate atmospheric concentration, and it does not establish a confidence interval."),
        ]),
        Paragraph("A quote is the supplied sentence, set apart. It is not a finding the engine inferred."),
        Metric("2024", "422.79", "ppm", uncertainty="Supplied uncertainty 0.09 ppm. Not a confidence interval."),
        title="Scope",
    )
    ink = note(
        Paragraph("INK", StyleParams=INK_KICKER),
        Heading("The same mean, on the dark surface.", level=1),
        Paragraph("Paper is the default. Ink is the other installed theme. The digits do not change when the surface does."),
        Metric("2023", "419.35", "ppm", uncertainty="Supplied uncertainty 0.10 ppm. Not a confidence interval.", source=SOURCE),
        Equation(r"10^{-6}", inline=False),
        title="Ink",
        ink=True,
    )
    provenance = note(
        Paragraph("PROVENANCE", StyleParams=KICKER),
        Heading("A number without a source is incomplete.", level=1),
        Paragraph([
            Span("File revision "),
            Span("9 October 2026", italic=True),
            Span(". The sentence below is the reference you supplied, not a citation the engine looked up."),
        ]),
        Metric("2023", "419.35", "ppm", uncertainty="Supplied uncertainty 0.10 ppm.", source=SOURCE),
        Reference("NOAA GML", "Annual global mean, file revision 9 October 2026.", SOURCE),
        title="Provenance",
    )
    handover = note(
        Paragraph("HANDOVER", StyleParams=KICKER),
        Heading("Leave the next person a page, not a spreadsheet.", level=1),
        Paragraph([
            Span("Read "),
            Span("422.79", bold=True),
            Span(" before you read the file name. The unit is on the value. The code span is the witness, "),
            Span("-0", code=True),
            Span(", and it is not a calculated zero."),
        ]),
        List([
            "Open the HTML file with no server and no install",
            "Check the decimal text against the source file",
            "Treat the uncertainty sentence as supplied text",
        ]),
        Metric("Signed zero", "-0", uncertainty="The sign is part of the text you supplied."),
        title="Handover",
    )
    example = Text(
        Heading("The characters you supply are the value.", level=1),
        Metric("Signed zero", "-0"),
        Paragraph([
            Span("The next witness is "),
            Span("1.0000000000000002", code=True),
            Span(". Neither value is passed through a binary float."),
        ]),
        Metric(
            "2024 mean",
            "422.79",
            "ppm",
            uncertainty="Supplied uncertainty 0.09 ppm. Not a confidence interval.",
        ),
        title="Field note",
        TypographyParams=TypographyParams(font_size=22, line_height=1.45, max_width=760),
        StyleParams=CARD,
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


def shoot_surface(page, html_path, dest):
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


def png_size(path):
    data = Path(path).read_bytes()
    return struct.unpack(">II", data[16:24])


def frame(page, image, dest, width, height, background):
    html = f"""<!doctype html><meta charset="utf-8">
<style>
  html, body {{ margin: 0; background: {background}; }}
  .frame {{
    width: {width}px; height: {height}px; overflow: hidden;
    background: {background};
    display: flex; align-items: flex-start; justify-content: center;
  }}
  img {{ max-width: 100%; max-height: 100%; display: block; }}
</style>
<body><div class="frame"><img src="{image.resolve().as_uri()}"></div></body>"""
    path = dest.with_suffix(".frame.html")
    path.write_text(html, encoding="utf-8")
    page.goto(path.resolve().as_uri())
    page.locator(".frame").screenshot(path=str(dest))
    path.unlink()


def hero(page, shots, backgrounds, dest):
    sheet = backgrounds["brief"]
    html = f"""<!doctype html><meta charset="utf-8">
<style>
  html, body {{ margin: 0; background: {sheet}; }}
  .sheet {{
    width: {HERO[0]}px; box-sizing: border-box;
    padding: 28px; display: grid; grid-template-columns: 1.22fr 0.78fr;
    gap: 22px; background: {sheet};
  }}
  .stack {{ display: grid; gap: 22px; align-content: start; }}
  img {{ width: 100%; height: auto; display: block; }}
</style>
<body><div class="sheet">
  <img src="{shots['brief'].resolve().as_uri()}">
  <div class="stack">
    <img src="{shots['protocol'].resolve().as_uri()}">
    <img src="{shots['witness'].resolve().as_uri()}">
  </div>
</div></body>"""
    path = dest.with_suffix(".frame.html")
    path.write_text(html, encoding="utf-8")
    page.set_viewport_size({"width": HERO[0], "height": 2200})
    page.goto(path.resolve().as_uri())
    page.locator(".sheet").screenshot(path=str(dest))
    path.unlink()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    built = documents()
    tiles = ["annual", "ratio", "witness", "protocol", "findings", "scope", "ink", "provenance", "handover"]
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
            for name in built:
                dest = folder / f"{name}.png"
                backgrounds[name] = shoot_surface(page, folder / f"{name}.html", dest)
                shots[name] = dest
            hero(page, shots, backgrounds, OUT / "hero.png")
            sizes = [png_size(shots[name]) for name in tiles]
            tile_w = max(size[0] for size in sizes) // 2
            tile_h = max(size[1] for size in sizes) // 2
            for name in tiles:
                frame(page, shots[name], OUT / f"{name}.png", tile_w, tile_h, backgrounds[name])
            (OUT / "example.png").write_bytes(shots["example"].read_bytes())
            browser.close()
    expected = ["hero", *tiles, "example"]
    missing = [name for name in expected if not (OUT / f"{name}.png").is_file()]
    if missing:
        raise SystemExit(f"missing screenshots: {missing}")
    print(f"wrote {len(expected)} pictures to {OUT}")


if __name__ == "__main__":
    main()
