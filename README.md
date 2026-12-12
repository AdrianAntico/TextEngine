# [![A TextEngine field note: 422.79 ppm, the dry-air ratio, displayed code, and a signed zero](docs/images/readme/hero.png)](dev/examples/readme_gallery.py)

[![Apache 2.0 license](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)
[![Installed package tests](https://github.com/AdrianAntico/TextEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/AdrianAntico/TextEngine/actions/workflows/ci.yml)
[![Documentation](https://img.shields.io/badge/docs-R%20%7C%20Python-indigo)](docs/README.md)

Write the same field note in R and Python, keep every digit you supplied, and open it in a browser.

[Install](#install) · [Try the 30-second example](#a-note-in-30-seconds) · [Gallery](#gallery)

## Gallery

Nine finished notes from [dev/examples/readme_gallery.py](dev/examples/readme_gallery.py). Paper is the light default and ink is the dark theme. Each picture includes its own surface, so it stays readable on a light page and on a dark page.

<table>
<tr>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/annual.png" width="300" alt="2024 and 2023 annual means, 422.79 ppm and 419.35 ppm, each with the supplied uncertainty and the NOAA source">
<br><strong>Two years</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/ratio.png" width="300" alt="A typeset dry-air mole fraction, an inline 10 to the minus 6, and a quote that the expression is not evaluated">
<br><strong>Dry-air ratio</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/witness.png" width="300" alt="Signed zero rendered as -0, beside the witness 1.0000000000000002">
<br><strong>Exact text</strong></a>
</td>
</tr>
<tr>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/protocol.png" width="300" alt="A Python record displayed with highlighting and not executed">
<br><strong>Displayed code</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/findings.png" width="300" alt="An ordered list of the decimal text, the unit, and the source">
<br><strong>What travels</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/scope.png" width="300" alt="A block quote stating that the expression does not calculate a concentration">
<br><strong>Scope</strong></a>
</td>
</tr>
<tr>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/ink.png" width="300" alt="419.35 ppm on the dark ink theme, with the supplied uncertainty">
<br><strong>Ink</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/provenance.png" width="300" alt="419.35 ppm with the NOAA reference under the value">
<br><strong>Provenance</strong></a>
</td>
<td align="center">
<a href="dev/examples/readme_gallery.py">
<img src="docs/images/readme/handover.png" width="300" alt="A handover note with 422.79, a signed zero, and three checks for the next reader">
<br><strong>Handover</strong></a>
</td>
</tr>
</table>

## Why TextEngine?

- **Learn one set of constructors.** The [30-second note](#a-note-in-30-seconds) is the same `Text` call in R and in Python.
- **Keep the characters you typed.** [`-0` and `1.0000000000000002`](docs/images/readme/witness.png) stay on the page as decimal text.
- **Leave the unit, the uncertainty, and the source on the number.** The [2024 and 2023 means](docs/images/readme/annual.png) show 422.79 ppm and 419.35 ppm with the supplied uncertainties and the NOAA file.
- **Typeset an expression.** [KaTeX draws the ratio you wrote](docs/images/readme/ratio.png). The page says the engine does not evaluate it.
- **Hand someone one HTML file.** [`Export`](docs/guides/INTEGRATION.md) writes the page. A slide is the optional extra `textengine-py[slides]`. For a deck of shapes, [python-pptx](https://python-pptx.readthedocs.io/) is the easier tool. For a Word file, [officer](https://davidgohel.github.io/officer/) is the easier tool.
- **Ask for the next operation.** [`Discover("Export")`](docs/api/API.md) lists the arguments for the call you are about to make.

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
| **TextEngine** | R and Python, same constructors | One note: prose, a metric, an equation, code | An HTML file, or one placed slide |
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
    border_color = "#dce5e9", radius = 16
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
        border_color="#dce5e9", radius=16
    ),
)

Export(note, "field-note.html")
```

</td>
</tr>
</table>

Open `field-note.html`. Read `-0`, then `1.0000000000000002`, then 422.79 ppm. The uncertainty line is the sentence you supplied.

## A number with its source

**Where does 422.79 ppm come from?** The [two-year note](docs/images/readme/annual.png) places the supplied 2024 and 2023 global annual means, the supplied uncertainties 0.09 ppm and 0.10 ppm, and the NOAA file on one card. TextEngine records those strings. It does not estimate them. The file is [`co2_annmean_gl.txt`](https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt), revision 9 October 2026.

| [![The dry-air ratio, typeset and not solved](docs/images/readme/ratio.png)](dev/examples/readme_gallery.py) | [![The NOAA reference under 419.35 ppm](docs/images/readme/provenance.png)](dev/examples/readme_gallery.py) | [![A handover with the signed zero](docs/images/readme/handover.png)](dev/examples/readme_gallery.py) |
|:---:|:---:|:---:|
| The ratio is drawn. It is not solved. | The 2023 mean keeps its source. | The next reader can check the text. |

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
