# [![A TextEngine field note: 422.79 ppm, with the supplied uncertainty and the NOAA source](docs/images/readme/hero.png)](dev/examples/readme_gallery.py)

[![Apache 2.0 license](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)
[![Installed package tests](https://github.com/AdrianAntico/TextEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/AdrianAntico/TextEngine/actions/workflows/ci.yml)
[![Documentation](https://img.shields.io/badge/docs-R%20%7C%20Python-indigo)](docs/README.md)

A field note for people who need the number, the unit, and the source to stay together. R and Python are both version 2.2.0.

[Install](#install) · [Try the 30-second example](#a-note-in-30-seconds) · [Gallery](#gallery)

## Gallery

Nine pages from [dev/examples/readme_gallery.py](dev/examples/readme_gallery.py). Each picture is a screenshot of HTML that script exported. Paper is the light default and ink is the dark theme. Both paint their own background, so the pictures stay readable on a light page and on a dark page.

<table>
<tr>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/hero.png" width="300" alt="Field note showing 422.79 ppm, a supplied uncertainty of 0.09 ppm, and the NOAA source">
<br><strong>Field note</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/editorial.png" width="300" alt="A heading, an italic sentence, and a NOAA reference on one card">
<br><strong>Editorial</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/equation.png" width="300" alt="A KaTeX ratio for dry-air mole fraction, with an inline 10 to the minus 6">
<br><strong>Equation</strong></a>
</td>
</tr>
<tr>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/metric.png" width="300" alt="Signed zero rendered as -0, beside the witness 1.0000000000000002">
<br><strong>Exact text</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/code.png" width="300" alt="A Python block displayed with highlighting and not executed">
<br><strong>Code</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/list.png" width="300" alt="An ordered list of the decimal text, the unit, and the source">
<br><strong>List</strong></a>
</td>
</tr>
<tr>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/quote.png" width="300" alt="A block quote stating that the expression does not calculate a concentration">
<br><strong>Quote</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/ink.png" width="300" alt="The same kind of metric on the dark ink theme, 419.35 ppm">
<br><strong>Ink</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/reference.png" width="300" alt="A 2023 metric of 419.35 ppm with its NOAA reference under the value">
<br><strong>Provenance</strong></a>
</td>
</tr>
</table>

## Why TextEngine?

- **The characters you supply are the value.** Signed zero stays `-0`, and `1.0000000000000002` is not passed through a binary float. The [exact-text picture](docs/images/readme/metric.png) is that page.
- **The unit, the uncertainty, and the source sit on the number.** The [field note](docs/images/readme/hero.png) shows 422.79 ppm, the supplied 0.09 ppm, and the NOAA file. Nothing is relabelled as a confidence interval.
- **Mathematics is typeset, not calculated.** KaTeX draws the expression you wrote. The [equation](docs/images/readme/equation.png) says so on the page.
- **The same constructors run in R and Python.** The [30-second note](#a-note-in-30-seconds) is the whole path: build the component, then `Export` an HTML file.
- **A browser page is the default. A slide is optional.** HTML needs no extra package. Placing the same component on a PowerPoint slide needs Python with `textengine[slides]`. For a deck of shapes, [python-pptx](https://python-pptx.readthedocs.io/) is the easier tool. For a Word file, [officer](https://davidgohel.github.io/officer/) is the easier tool.

## How it compares

| | TextEngine | python-pptx | officer |
|---|---|---|---|
| One document in R and Python | Yes | Python | R |
| Unit, uncertainty, and source on the value | Yes | You place each string | You place each string |
| Typeset mathematics in the HTML page | Yes, from the expression you supply | No | No |
| A deck of shapes, pictures, and tables | One component, placed in a frame | The easier tool | The easier R tool, including Word |
| A Word document | No | No | The easier tool |

## Install

R and Python are both 2.2.0. The package has no compiled code, so Windows does not need Rtools. `jsonlite` and `htmltools` install with the R package. Slides need a Python interpreter with `textengine[slides]`, including when you call them from R.

**R**

```r
install.packages("remotes")
remotes::install_github("AdrianAntico/TextEngine")
```

`pak::pkg_install("AdrianAntico/TextEngine")` is the same install.

**Python**

TextEngine is not on PyPI yet. From a checkout of this repository:

```sh
python -m pip install .
```

Add PowerPoint support with `python -m pip install ".[slides]"`. After the first PyPI release, the install is `pip install textengine`.

## A note in 30 seconds

The note records one supplied sentence and one signed zero. Open `field-note.html` and read `-0` on the page.

<table>
<tr><th>R</th><th>Python</th></tr>
<tr>
<td valign="top">

```r
library(TextEngine)

note <- Text(
  Heading("Field note", level = 1),
  Paragraph(list(
    Span("422.79", bold = TRUE),
    Span(" ppm is the supplied 2024 mean.")
  )),
  Metric("Signed zero", "-0"),
  title = "Observation"
)

Export(note, "field-note.html")
```

</td>
<td valign="top">

```python
from textengine import (
    Export, Heading, Metric, Paragraph, Span, Text,
)

note = Text(
    Heading("Field note", level=1),
    Paragraph([
        Span("422.79", bold=True),
        Span(" ppm is the supplied 2024 mean."),
    ]),
    Metric("Signed zero", "-0"),
    title="Observation",
)

Export(note, "field-note.html")
```

</td>
</tr>
</table>

## Keep going

| If you want to… | Open |
|---|---|
| Look up a constructor | [R and Python API](docs/api/API.md) |
| Embed the component in a host page | [Integration](docs/guides/INTEGRATION.md) |
| See what the engine will not calculate | [Limits](#limits) |
| Rebuild the pictures above | [dev/examples/readme_gallery.py](dev/examples/readme_gallery.py) |

`Discover()` lists the public operations. `Discover("Export")` shows that one.

## Limits

TextEngine does not estimate, round, or invent a confidence interval. Code on the page is displayed and is not executed. Export writes HTML, or PPTX when the slides extra is installed. It does not write a Word document.

## License

TextEngine is available under the [Apache License, Version 2.0](LICENSE). Bundled components keep their own licenses. See [NOTICE](NOTICE) and [third-party notices](THIRD_PARTY_NOTICES).
