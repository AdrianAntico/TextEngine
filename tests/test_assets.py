"""Document-scoped font assets. Exact text and notation stay supplied strings."""
import re
from pathlib import Path
import pytest
from textengine import *

ROOT = Path(__file__).resolve().parents[1]
STYLE = (ROOT / "python" / "textengine" / "assets" / "style.css").read_bytes()

def note():
    return Text(
        Heading("Annual mean", id="h"),
        Paragraph([Span("Supplied CO"), Span("2", subscript=True), Span(" / \u0394 / -0")], id="p"),
        Metric("2024 / NOAA GML", "422.79", unit="ppm", uncertainty="Supplied uncertainty: 0.09 ppm", source="https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt", id="m"),
        Metric("Signed zero", "-0", id="z"),
        Equation(r"C_{CO_2}=422.79+\frac{\alpha}{2}", id="eq"),
        id="note")

def full_set():
    return Text(Equation(r"\mathscr{L}+\mathfrak{g}+\mathcal{F}+\mathbb{R}+\mathsf{A}+\mathtt{k}+\sum_{i=1}^{n}\left(\frac{\alpha}{2}\right)", id="eq"), id="full")

def attr(html, name):
    found = re.search(r'data-textengine-'+name+r'="([^"]*)"', html)
    assert found, name
    return found.group(1)

def style(html):
    return re.search(r'<style[^>]*>(.*)</style>', html, re.S).group(1)

def test_default_assets_remain_the_complete_stylesheet():
    html = str(Assets())
    assert attr(html, "font-families") == "full"
    assert attr(html, "font-formats") == "all"
    assert style(html).encode() == STYLE
    assert "AssetParams" in Discover()
    assert "fonts" in Discover("AssetParams")["AssetParams"]
    assert "formats" in Discover("AssetParams")["AssetParams"]

def test_scientific_note_omits_unused_font_files_without_changing_text():
    component = note()
    params = AssetParams(fonts="document", formats="woff2")
    html = str(Render(component, AssetParams=params))
    css = style(html)
    assert attr(html, "font-families") == "KaTeX_Main KaTeX_Math"
    assert attr(html, "font-formats") == "woff2"
    assert len(css.encode()) < 250_000
    assert len(css.encode()) < len(STYLE) // 4
    assert "@font-face{font-display:block;font-family:KaTeX_Main" in css
    assert "@font-face{font-display:block;font-family:KaTeX_AMS" not in css
    assert 'format("woff2")' in css and 'format("truetype")' not in css and 'format("woff")' not in css
    assert "422.79" in html and "-0" in html and r"\u0394" in html
    assert component["content"]["content"][1]["content"][2]["text"].endswith("\u0394 / -0")
    assert "1.0000000000000002" not in html

def test_full_notation_keeps_every_family_and_prose_keeps_component_rules():
    html = str(Assets(full_set(), AssetParams=AssetParams(fonts="document", formats="all")))
    assert attr(html, "font-families").split() == [
        "KaTeX_AMS", "KaTeX_Caligraphic", "KaTeX_Fraktur", "KaTeX_Main", "KaTeX_Math",
        "KaTeX_SansSerif", "KaTeX_Script", "KaTeX_Size1", "KaTeX_Size2", "KaTeX_Size3", "KaTeX_Size4", "KaTeX_Typewriter"]
    assert style(html).encode() == STYLE
    sized = str(Assets(Text(Equation(r"\sum_{i=1}^{n} x_i", id="eq"), id="sum"), AssetParams=AssetParams(fonts="document")))
    assert "KaTeX_Size1" in attr(sized, "font-families") and "KaTeX_AMS" not in attr(sized, "font-families").split()
    prose = str(Assets(Text(Code('x = "-0"', id="code"), id="prose"), AssetParams=AssetParams(fonts="document")))
    assert attr(prose, "font-families") == "none"
    assert "@font-face" not in style(prose) and ".hljs-string" in style(prose)
    unknown = str(Assets(Text(Equation(r"\notacommand{x}", id="eq"), id="unknown"), AssetParams=AssetParams(fonts="document", formats="woff2")))
    assert attr(unknown, "font-families").split() == attr(str(Assets(full_set(), AssetParams=AssetParams(fonts="document"))), "font-families").split()

@pytest.mark.parametrize("call", [
    lambda: Assets(AssetParams=AssetParams(fonts="document")),
    lambda: Assets(note(), AssetParams=AssetParams(fonts="none")),
    lambda: Assets(AssetParams=AssetParams(fonts="sometimes")),
    lambda: Assets(AssetParams=AssetParams(formats="ttf")),
    lambda: Assets(AssetParams={"fonts": "full", "formats": "all"}),
    lambda: Render(note(), assets=False, AssetParams=AssetParams()),
    lambda: AssetParams(extra=True),
])
def test_asset_selection_refuses_incomplete_requests(call):
    with pytest.raises((ValueError, TypeError)):
        call()
