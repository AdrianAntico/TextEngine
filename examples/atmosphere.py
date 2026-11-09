"""NOAA's published 2024 observation; no estimation by TextEngine."""
from pathlib import Path
from textengine import *
import sys
from importlib.resources import files
out=Path(sys.argv[1] if len(sys.argv)>1 else '.')
out.mkdir(parents=True,exist_ok=True)
document=Text(
    Heading("The atmosphere,\nin one observation.",level=1,id="headline"),
    Paragraph([Span("FIELD NOTE 01 / ",bold=True),Span("2024 marine boundary layer",italic=True)],id="kicker"),
    Paragraph("Global measurements provide a common reference for a changing atmosphere. This brief keeps the observation, its units, and its published scope together.",id="intro"),
    Metric("Global atmospheric carbon dioxide","422.80",unit="ppm",uncertainty="\u00b10.10 ppm, as reported by NOAA; coverage not inferred.",source="NOAA Global Monitoring Laboratory / Annual Greenhouse Gas Index / 2024",id="co2"),
    Paragraph([Span("Read the value with its scope. ",bold=True),Span("This is the global marine boundary layer abundance, not a city reading, forecast, or estimate made by this editor. "),Citation("noaa","[1]")],id="scope"),
    Heading("What the unit means",id="units"),
    Equation(r"c_{\mathrm{CO_2}} = \frac{n(\mathrm{CO_2})}{n(\mathrm{dry\ air})}\times 10^{6}",id="equation"),
    Paragraph([Span("Parts per million is a mole fraction. "),Span("The equation explains notation; TextEngine does not compute a new concentration. ",italic=True),Citation("note1","1")],id="interpretation"),
    Quote([Paragraph("A number becomes useful when its provenance travels with it.",id="quote-text")],id="quote"),
    Heading("A document you can work with",id="work"),
    List(["Edit this prose directly; select text to apply formatting.","Select the metric or equation to edit its structured properties.","Save JSON, reopen it, or export a self-contained editable HTML file."],id="actions"),
    Disclosure("Inspect the supplied observation and reproducible code",[
        Code('observation = {\n    "value": "422.80",\n    "unit": "ppm",\n    "uncertainty": "0.10",\n    "year": "2024",\n}\n# Decimal text is retained exactly; no statistical fit.',language="python",id="code"),
        Paragraph("The printed trailing zero is intentional. There is no inferred confidence interval or time-series model.",id="methods")
    ],open=True,id="methods-section"),
    Placeholder("component","Reserved for an owner-supplied chart","A typed placeholder only. PlotEngine owns scientific chart rendering.",id="chart-slot"),
    Image(files("textengine").joinpath("assets/diagram-uri.txt").read_text(encoding="utf-8"),alt="Observation, source and scope",caption="A reading guide, not an analytical model.",id="reading-guide"),
    Heading("Source & notation",id="sources"),
    Reference("[1] NOAA GML","Annual Greenhouse Gas Index. The 2024 marine boundary layer CO\u2082 abundance is supplied as 422.80 \u00b1 0.10 ppm.",href="https://gml.noaa.gov/aggi/aggi.html",id="noaa"),
    Footnote("1","The published uncertainty is quoted without assigning a confidence level. This document is an editable presentation of the source, not an analytical result.",id="note1"),
    title="Atmosphere / a source-bound field note",id="atmosphere",
    TypographyParams=TypographyParams(font_family="serif",font_size=18,max_width=860),
    ThemeParams=ThemeParams(mode="paper")
)
Save(document,out/"atmosphere.json")
Export(document,out/"atmosphere.html")
assert Open(out/"atmosphere.json")==document
changed=Update(document,"intro",Paragraph("Presentation updated. The supplied measurement remains unchanged."))
assert changed["content"]["content"][3]==document["content"]["content"][3]
Save(changed,out/"updated.json")
Export(changed,out/"updated.html")
print("Python: constructed, saved, reopened, targeted update, exported")
