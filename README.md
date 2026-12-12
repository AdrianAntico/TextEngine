# [![A TextEngine field note: 422.79 ppm, with the supplied uncertainty and the NOAA source](docs/images/readme/hero.png)](dev/examples/readme_gallery.py)

[![Apache 2.0 license](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)
[![Installed package tests](https://github.com/AdrianAntico/TextEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/AdrianAntico/TextEngine/actions/workflows/ci.yml)
[![Documentation](https://img.shields.io/badge/docs-R%20%7C%20Python-indigo)](docs/README.md)

Write the same field note in R and Python, keep every digit you supplied, and open it in a browser.

[Install](#install) · [Try the 30-second example](#a-note-in-30-seconds) · [Gallery](#gallery)

## Gallery

Choose the page you need to write. [Recreate every picture](dev/examples/readme_gallery.py) from the script that exported it. Paper is the light default and ink is the dark theme. Each card paints its own background.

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

- **Learn one set of constructors.** The [30-second note](#a-note-in-30-seconds) is the same `Text` call in R and in Python.
- **Keep the characters you typed.** [`-0` and `1.0000000000000002`](docs/images/readme/metric.png) stay on the page as decimal text.
- **Leave the unit, the uncertainty, and the source on the number.** The [2024 field note](docs/images/readme/hero.png) shows 422.79 ppm, the supplied 0.09 ppm, and the NOAA file.
- **Typeset an expression.** [KaTeX draws the ratio you wrote](docs/images/readme/equation.png). The page says the engine does not evaluate it.
- **Ask for the next operation.** [`Discover("Export")`](docs/api/API.md) lists the arguments for the call you are about to make.
- **Hand someone one HTML file.** [`Export`](docs/guides/INTEGRATION.md) writes the page. A slide is the optional extra `textengine-py[slides]`. For a deck of shapes, [python-pptx](https://python-pptx.readthedocs.io/) is the easier tool. For a Word file, [officer](https://davidgohel.github.io/officer/) is the easier tool.

<table>
<tr><th>R</th><th>Python</th></tr>
<tr>
<td valign="top">

```r
library(TextEngine)
note <- Text(Metric("Signed zero", "-0"), title = "Observation")
Export(note, "field-note.html")
```

</td>
<td valign="top">

```python
from textengine import Export, Metric, Text
note = Text(Metric("Signed zero", "-0"), title="Observation")
Export(note, "field-note.html")
```

</td>
</tr>
</table>

## How it compares

| Library | Where it runs | What you hand it | What you get back |
|---|---|---|---|
| **TextEngine** | R and Python, same constructors | One note: prose, a metric, an equation | An HTML file, or one placed slide |
| [python-pptx](https://python-pptx.readthedocs.io/) | Python | Shapes, pictures, and tables | The easier tool for a deck built from shapes |
| [officer](https://davidgohel.github.io/officer/) | R | Paragraphs and native PowerPoint tables | The easier tool for Word, and for a native table on a slide |

Choose **python-pptx** when the deck is a Python arrangement of shapes. Choose **officer** when the deliverable is a Word document. TextEngine fits a note that has to read the same way in both languages, with the unit and the source on the value.

## Install

R and Python are both 2.2.0. Install as `textengine-py`, import as `textengine`.

**R** · The package has no compiled code, so Windows does not need Rtools. `jsonlite` and `htmltools` install with it. Slides need a Python interpreter with `textengine-py[slides]`, including when R starts that interpreter.

```r
install.packages("remotes")
remotes::install_github("AdrianAntico/TextEngine")
```

`pak::pkg_install("AdrianAntico/TextEngine")` is the same install.

**Python** · After the first PyPI release:

```sh
pip install textengine-py
```

PowerPoint support is `pip install "textengine-py[slides]"`. TextEngine is not on PyPI yet. From a checkout, run `python -m pip install .` and `python -m pip install ".[slides]"`.

## A note in 30 seconds

Can the page show a signed zero, the long witness, and a supplied mean without turning any of them into a float? The note below is the Python example. Both examples build that page.

[![Signed zero, the witness 1.0000000000000002, and 422.79 ppm with its supplied uncertainty](docs/images/readme/example.png)](dev/examples/readme_gallery.py)

<table>
<tr><th>R</th><th>Python</th></tr>
<tr>
<td valign="top">

```r
library(TextEngine)

note <- Text(
  Heading("The characters you supply are the value.", level = 1),
  Metric("Signed zero", "-0"),
  Paragraph(list(
    Span("The next witness is "),
    Span("1.0000000000000002", code = TRUE),
    Span(". Neither value is passed through a binary float.")
  )),
  Metric(
    "2024 mean", "422.79", unit = "ppm",
    uncertainty = "Supplied uncertainty 0.09 ppm. Not a confidence interval."
  ),
  title = "Field note",
  TypographyParams = TypographyParams(
    font_size = 22, line_height = 1.45, max_width = 760
  ),
  StyleParams = StyleParams(
    padding = 28, border_width = 1,
    border_color = "#dce5e9", radius = 12
  )
)

Export(note, "field-note.html")
```

</td>
<td valign="top">

```python
from textengine import (
    Export, Heading, Metric, Paragraph, Span, StyleParams, Text,
    TypographyParams,
)

note = Text(
    Heading("The characters you supply are the value.", level=1),
    Metric("Signed zero", "-0"),
    Paragraph([
        Span("The next witness is "),
        Span("1.0000000000000002", code=True),
        Span(". Neither value is passed through a binary float."),
    ]),
    Metric(
        "2024 mean", "422.79", "ppm",
        uncertainty="Supplied uncertainty 0.09 ppm. Not a confidence interval.",
    ),
    title="Field note",
    TypographyParams=TypographyParams(
        font_size=22, line_height=1.45, max_width=760
    ),
    StyleParams=StyleParams(
        padding=28, border_width=1,
        border_color="#dce5e9", radius=12
    ),
)

Export(note, "field-note.html")
```

</td>
</tr>
</table>

Open `field-note.html`. Read `-0`, then `1.0000000000000002`, then 422.79 ppm. The uncertainty line is the sentence you supplied.

## A number with its source

**Where does 422.79 ppm come from?** The [field note](docs/images/readme/hero.png) places the supplied 2024 global annual mean, the supplied uncertainty 0.09 ppm, and the NOAA file on one card. TextEngine records those strings. It does not estimate them. The file is [`co2_annmean_gl.txt`](https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt), revision 9 October 2026.

| [![The sentence and a NOAA reference](docs/images/readme/editorial.png)](dev/examples/readme_gallery.py) | [![A typeset dry-air ratio](docs/images/readme/equation.png)](dev/examples/readme_gallery.py) | [![419.35 ppm with the source under the value](docs/images/readme/reference.png)](dev/examples/readme_gallery.py) |
|:---:|:---:|:---:|
| The citation sits on the sentence. | The ratio is drawn. It is not solved. | The 2023 mean keeps its source. |

## Paper and ink

Leave the theme unset for paper, the light default. Set `ThemeParams(mode = "ink")` in R or `ThemeParams(mode="ink")` in Python for the dark surface. The words stay the words.

[![419.35 ppm on the dark ink theme](docs/images/readme/ink.png)](dev/examples/readme_gallery.py)

## Continue with the note

**Write** · [Look up a constructor](docs/api/API.md) · [Embed the page](docs/guides/INTEGRATION.md)

**Check** · [What the engine will not calculate](#limits) · [Rebuild the pictures](dev/examples/readme_gallery.py)

**Agents** · [Optional MCP setup](docs/guides/AGENTS.md)

`Discover()` lists the public operations. `Discover("Export")` shows that one.

## Limits

TextEngine does not estimate, round, or invent a confidence interval. Code on the page is displayed and is not executed. Export writes HTML, or PPTX when `textengine-py[slides]` is installed. It does not write a Word document.

## License

TextEngine is available under the [Apache License, Version 2.0](LICENSE). Bundled components keep their own licenses. See [NOTICE](NOTICE) and [third-party notices](THIRD_PARTY_NOTICES).
