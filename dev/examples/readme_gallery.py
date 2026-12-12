"""README pictures from real TextEngine documents.

    python dev/examples/readme_gallery.py

Each PNG is a screenshot of an exported HTML page. The pages are written to a
temporary directory and are not part of the repository.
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
CARD = StyleParams(padding=28, border_width=1, border_color="#dce5e9", radius=12)
INK_CARD = StyleParams(padding=32, border_width=1, border_color="#2b4655", radius=12)
KICKER = StyleParams(color="#087e8b", font_size=12, letter_spacing=2)


def documents():
    return {
        "hero": Text(
            Paragraph("FIELD NOTE  /  2024", StyleParams=KICKER),
            Heading("One observation, with its units.", level=1),
            Paragraph([
                Span("422.79", bold=True),
                Span(" ppm is the supplied 2024 global annual mean. The uncertainty, 0.09 ppm, was supplied with it."),
            ]),
            Metric(
                "2024  /  NOAA GML",
                "422.79",
                "ppm",
                uncertainty="Supplied uncertainty 0.09 ppm. Not a confidence interval.",
                source=SOURCE,
            ),
            title="Field note",
            TypographyParams=TypographyParams(font_size=22, line_height=1.45, max_width=920),
            StyleParams=CARD,
        ),
        "editorial": Text(
            Paragraph("RECORD", StyleParams=KICKER),
            Heading("The sentence and the source stay together.", level=1),
            Paragraph([
                Span("Read the supplied record. ", italic=True),
                Span("A citation is a mark on the sentence, not a separate spreadsheet."),
            ]),
            Reference("1", "NOAA GML annual global CO2 record, file revision 9 October 2026.", SOURCE),
            title="Editorial",
            TypographyParams=TypographyParams(font_size=22, line_height=1.55, max_width=760),
            StyleParams=CARD,
        ),
        "equation": Text(
            Paragraph("RELATION", StyleParams=KICKER),
            Heading("Concentration is a ratio.", level=1),
            Equation(r"x_{\mathrm{CO_2}}=\frac{n_{\mathrm{CO_2}}}{n_{\mathrm{dry\ air}}}"),
            Paragraph([
                Span("One ppm denotes "),
                Equation(r"10^{-6}", inline=True),
                Span(". TextEngine typesets the expression. It does not evaluate it."),
            ]),
            title="Equation",
            TypographyParams=TypographyParams(font_size=20, line_height=1.5, max_width=760),
            StyleParams=CARD,
        ),
        "metric": Text(
            Paragraph("WITNESS", StyleParams=KICKER),
            Heading("The characters you supply are the value.", level=1),
            Metric("Signed zero", "-0"),
            Paragraph([
                Span("The next witness is ", bold=True),
                Span("1.0000000000000002", code=True),
                Span(". Neither value is passed through a binary float."),
            ]),
            title="Exact text",
            TypographyParams=TypographyParams(font_size=20, line_height=1.5, max_width=760),
            StyleParams=CARD,
        ),
        "code": Text(
            Paragraph("DISPLAYED, NOT RUN", StyleParams=KICKER),
            Heading("Code stays on the page.", level=1),
            Code(
                'observation = {"year": 2024, "value": "422.79"}\n'
                'witness = "1.0000000000000002"\n'
                'signed = "-0"\n',
                language="python",
            ),
            title="Code",
            TypographyParams=TypographyParams(font_size=18, line_height=1.45, max_width=760),
            StyleParams=CARD,
        ),
        "list": Text(
            Paragraph("WHAT TRAVELS WITH A VALUE", StyleParams=KICKER),
            Heading("Three things the reader can see.", level=1),
            List([
                "The decimal text you supplied",
                "The unit, written beside the value",
                "The source, when you supplied one",
            ], ordered=True),
            title="List",
            TypographyParams=TypographyParams(font_size=20, line_height=1.5, max_width=720),
            StyleParams=CARD,
        ),
        "quote": Text(
            Paragraph("SCOPE", StyleParams=KICKER),
            Quote([
                Paragraph("The expression defines dry-air mole fraction. It does not calculate atmospheric concentration, and it does not establish a confidence interval."),
            ]),
            Paragraph("A quote is the supplied sentence, set apart. It is not a finding the engine inferred."),
            title="Quote",
            TypographyParams=TypographyParams(font_size=20, line_height=1.55, max_width=720),
            StyleParams=CARD,
        ),
        "ink": Text(
            Paragraph("INK", StyleParams=StyleParams(color="#66d3d7", font_size=12, letter_spacing=2)),
            Heading("The same document, on a dark surface.", level=1),
            Paragraph("Paper is the default. Ink is the other installed theme. The words do not change."),
            Metric("2023", "419.35", "ppm", uncertainty="Supplied uncertainty 0.10 ppm."),
            title="Ink",
            ThemeParams=ThemeParams(mode="ink", accent="#66d3d7"),
            TypographyParams=TypographyParams(font_size=22, line_height=1.45, max_width=760),
            StyleParams=INK_CARD,
        ),
        "example": Text(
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
        ),
        "reference": Text(
            Paragraph("PROVENANCE", StyleParams=KICKER),
            Heading("A number without a source is incomplete.", level=1),
            Metric(
                "2023",
                "419.35",
                "ppm",
                uncertainty="Supplied uncertainty 0.10 ppm.",
                source=SOURCE,
            ),
            Reference("NOAA GML", "Annual global mean, file revision 9 October 2026.", SOURCE),
            title="Provenance",
            TypographyParams=TypographyParams(font_size=20, line_height=1.5, max_width=760),
            StyleParams=CARD,
        ),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    built = documents()
    with tempfile.TemporaryDirectory(prefix="textengine-readme-") as tmp:
        folder = Path(tmp)
        for name, document in built.items():
            Export(document, folder / f"{name}.html")
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel="chrome", headless=True)
            page = browser.new_page(viewport={"width": 1100, "height": 1400}, device_scale_factor=2)
            page.emulate_media(reduced_motion="reduce")
            for name in built:
                page.goto((folder / f"{name}.html").resolve().as_uri())
                page.wait_for_selector(".textengine-surface")
                page.evaluate("() => document.fonts.ready")
                page.locator(".textengine-surface").screenshot(path=str(OUT / f"{name}.png"))
            browser.close()
    missing = [name for name in built if not (OUT / f"{name}.png").is_file()]
    if missing:
        raise SystemExit(f"missing screenshots: {missing}")
    print(f"wrote {len(built)} pictures to {OUT}")


if __name__ == "__main__":
    main()
