# [![Field note for 2024: 422.79 ppm, the dry-air ratio, displayed code, and a signed zero](docs/images/readme/hero.png)](dev/examples/readme_gallery.py)

[![Apache 2.0 license](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)
[![Installed package tests](https://github.com/AdrianAntico/TextEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/AdrianAntico/TextEngine/actions/workflows/ci.yml)
[![Documentation](https://img.shields.io/badge/docs-R%20%7C%20Python-indigo)](docs/README.md)

Write the same field note in R and Python. The characters you type are the characters on the page.

[Install](#install) · [Try the 30-second example](#a-note-in-30-seconds) · [Gallery](#gallery)

[![419.35 ppm on paper and on ink](docs/images/readme/themes.png)](dev/examples/readme_gallery.py)

Paper on the left, ink on the right. Both say **419.35 ppm**. [Rebuild the pictures](dev/examples/readme_gallery.py).

## Gallery

Nine notes from [dev/examples/readme_gallery.py](dev/examples/readme_gallery.py). Open a tile for the full picture.

<table>
<tr>
<td align="center">
<a href="docs/images/readme/annual.png">
<img src="docs/images/readme/annual.png" width="300" alt="2024 at 422.79 ppm and 2023 at 419.35 ppm, each with the uncertainty sentence and the NOAA source">
<br><strong>422.79 and 419.35</strong></a>
</td>
<td align="center">
<a href="docs/images/readme/ratio.png">
<img src="docs/images/readme/ratio.png" width="300" alt="The dry-air ratio typeset as a display equation, with an inline 10 to the minus 6">
<br><strong>The ratio</strong></a>
</td>
<td align="center">
<a href="docs/images/readme/witness.png">
<img src="docs/images/readme/witness.png" width="300" alt="Signed zero rendered as -0, beside the witness 1.0000000000000002">
<br><strong>-0</strong></a>
</td>
</tr>
<tr>
<td align="center">
<a href="docs/images/readme/protocol.png">
<img src="docs/images/readme/protocol.png" width="300" alt="A Python record shown with highlighting. The page does not run it">
<br><strong>Displayed code</strong></a>
</td>
<td align="center">
<a href="docs/images/readme/findings.png">
<img src="docs/images/readme/findings.png" width="300" alt="An ordered list of the decimal text, the unit, and the source file">
<br><strong>Three checks</strong></a>
</td>
<td align="center">
<a href="docs/images/readme/scope.png">
<img src="docs/images/readme/scope.png" width="300" alt="A quotation: TextEngine typesets the ratio and does not solve for a concentration">
<br><strong>The quotation</strong></a>
</td>
</tr>
<tr>
<td align="center">
<a href="docs/images/readme/ink.png">
<img src="docs/images/readme/ink.png" width="300" alt="419.35 ppm on the dark ink surface">
<br><strong>Ink</strong></a>
</td>
<td align="center">
<a href="docs/images/readme/provenance.png">
<img src="docs/images/readme/provenance.png" width="300" alt="419.35 ppm with the NOAA reference under the value">
<br><strong>The file</strong></a>
</td>
<td align="center">
<a href="docs/images/readme/handover.png">
<img src="docs/images/readme/handover.png" width="300" alt="A handover note with 422.79 ppm and three checks for the next reader">
<br><strong>The handover</strong></a>
</td>
</tr>
</table>

[Look up a constructor](docs/api/API.md) · [Embed the page](docs/guides/INTEGRATION.md) · [What the page will not calculate](#limits)

## Why TextEngine?

- **Open the same note from R or Python.** The [30-second note](#a-note-in-30-seconds) is one `Text` call on both sides.
- **Read `-0` back as `-0`.** The [witness](docs/images/readme/witness.png) also keeps `1.0000000000000002`.
- **Leave the unit on the number.** [422.79 ppm and 419.35 ppm](docs/images/readme/annual.png) sit next to the NOAA file.
- **See the expression you wrote.** [The dry-air ratio](docs/images/readme/ratio.png) is drawn on the page.
- **Hand someone one HTML file.** [`Export`](docs/guides/INTEGRATION.md) writes that file. A slide needs `textengine-py[slides]`.
- **Look up the next call.** [`Discover("Export")`](docs/api/API.md) lists its arguments.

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
| [python-pptx](https://python-pptx.readthedocs.io/) | Python | Shapes, pictures, and tables | A deck built from shapes |
| [officer](https://davidgohel.github.io/officer/) | R | Paragraphs and native PowerPoint tables | A Word document, or a native table on a slide |

Choose **python-pptx** when the deck is a Python arrangement of shapes. Choose **officer** when the deliverable is a Word document. TextEngine fits a note that has to read the same way in both languages, with the unit on the value.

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

Can a page show a signed zero, a 17-digit witness, and 422.79 ppm without turning any of them into a float?

[![Signed zero, the witness 1.0000000000000002, and 422.79 ppm](docs/images/readme/example.png)](dev/examples/readme_gallery.py)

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

Open `field-note.html`. Read **-0**, then `1.0000000000000002`, then **422.79 ppm**. The line under the mean is the sentence you wrote.

## Where 422.79 comes from

The 2024 global annual mean on the card is **422.79 ppm**. The 2023 mean is **419.35 ppm**. Both strings are from [`co2_annmean_gl.txt`](https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt), file revision 9 October 2026. The uncertainty sentence for 2024 is "Supplied uncertainty 0.09 ppm. Not a confidence interval."

| [![2024 and 2023 on one card](docs/images/readme/annual.png)](docs/images/readme/annual.png) | [![The NOAA line under 419.35 ppm](docs/images/readme/provenance.png)](docs/images/readme/provenance.png) | [![The dry-air ratio, drawn on the page](docs/images/readme/ratio.png)](docs/images/readme/ratio.png) |
|:---:|:---:|:---:|
| Both years, with the uncertainty line under each. | 419.35 ppm keeps the file under the number. | The ratio is drawn. The page does not solve it. |

## Paper and ink

Leave the theme unset for paper. `ThemeParams(mode = "ink")` in R, or `ThemeParams(mode="ink")` in Python, is the dark surface. The pair under the title is the same 419.35 ppm on both.

## Continue with the note

**Write** · [Look up a constructor](docs/api/API.md) · [Embed the page](docs/guides/INTEGRATION.md)

**Check** · [What the page will not calculate](#limits) · [Rebuild the pictures](dev/examples/readme_gallery.py)

**Agents** · [Optional MCP setup](docs/guides/AGENTS.md)

`Discover()` lists the public operations. `Discover("Export")` shows that one.

## Limits

TextEngine does not estimate, round, or invent a confidence interval. Code on the page is displayed and is not executed. Export writes HTML, or PPTX when `textengine-py[slides]` is installed. It does not write a Word document.

## License

TextEngine is available under the [Apache License, Version 2.0](LICENSE). Bundled components keep their own licenses. See [NOTICE](NOTICE) and [third-party notices](THIRD_PARTY_NOTICES).
