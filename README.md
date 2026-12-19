# [![TextEngine — Rich text and math for R and Python](docs/images/readme/banner.png)](https://adrianantico.github.io/TextEngine/)

Write the page or the slide in R and in Python, and send the file.

[![PyPI](https://img.shields.io/pypi/v/textengine-py)](https://pypi.org/project/textengine-py/)
[![Python 3.10 or newer](https://img.shields.io/badge/Python-3.10%2B-3776ab)](https://pypi.org/project/textengine-py/)
[![R](https://img.shields.io/badge/R-4.5%20and%204.6-276DC3)](https://github.com/AdrianAntico/TextEngine/blob/main/DESCRIPTION)
[![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue)](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE)
[![Documentation](https://img.shields.io/badge/docs-site-indigo)](https://adrianantico.github.io/TextEngine/)

![2025 briefing with 425.63 ppm from NOAA GML, 1.19 degrees Celsius from NASA GISTEMP, and a 4.0 percent unemployment rate on 2026-11-01](docs-site/docs/images/rw-briefing.png)

425.63 ppm for 2025, uncertainty 0.05 ppm, NOAA GML. 1.19 degrees Celsius for 2025, NASA GISTEMP. 4.0 percent unemployment on 2026-11-01, Bureau of Labor Statistics. [Python](docs-site/examples/rw-briefing.py) · [R](docs-site/examples/rw-briefing.R)

- **The same briefing in R and in Python.** The [R reference](docs-site/docs/reference/r.md) and the [Python reference](docs-site/docs/reference/python.md) use the same blocks, so the page you write in one language is the page you write in the other.
- **425.63 ppm, with the unit and the source on the page.** The [metrics](docs-site/docs/components/metrics.md) page prints the NOAA annual mean, the uncertainty, and the source from that file.
- **The equation, on the page.** [Equations](docs-site/docs/components/equations.md) set the LaTeX you write, as a block or inside a sentence.
- **That page as a slide, and a 400-slide deck in one file.** [Slides](docs-site/docs/components/slides.md) write the 2025 global mean as one 16:9 slide. [Built for big jobs](docs-site/docs/guides/scale.md) records a 400-slide deck in 3.07 seconds and a 0.97 MB file.
- **Paper for the memo, ink for the dark deck.** [Paper](docs-site/docs/themes/paper.md) is the light surface. [Ink](docs-site/docs/themes/ink.md) is the dark surface. The words stay the words you wrote.
- **NOAA, NASA, and the unemployment date on one page you can send.** The [2025 briefing](docs-site/docs/gallery/real-world.md) is that page.

## Install

**Python 3.10 or newer.** Install as `textengine-py`, import as `textengine`. Version 2.2.0.

```sh
pip install textengine-py
```

The slides extra is `pip install textengine-py[slides]`. From a checkout, use `python -m pip install ".[slides]"`.

**R 4.5 or 4.6.**

```r
remotes::install_github("AdrianAntico/TextEngine")
```

Slide export from R uses the Python package. Point `TEXTENGINE_PYTHON` at the interpreter that has the slides extra.

```r
Sys.setenv(TEXTENGINE_PYTHON = "path/to/python")
```

## The briefing

<table>
<tr><th>R</th><th>Python</th></tr>
<tr>
<td valign="top">

```r
library(TextEngine)
note <- Text(
  Heading("Three published figures"),
  Paragraph(paste0(
    "NOAA GML records 425.63 ppm for 2025. ",
    "NASA GISTEMP records 1.19 degrees Celsius for 2025. ",
    "The Bureau of Labor Statistics records 4.0 percent unemployment on 2026-11-01."
  )),
  Metric(label = "Global annual mean CO2", value = "425.63", unit = "ppm", uncertainty = "0.05", source = "NOAA GML, 2025"),
  Paragraph("Supplied uncertainty 0.05 ppm. Not a confidence interval."),
  Metric(label = "Global temperature anomaly", value = "1.19", unit = "degrees Celsius", source = "NASA GISTEMP, 2025"),
  Metric(label = "Unemployment rate", value = "4.0", unit = "percent", source = "BLS, 2026-11-01"),
  title = "Briefing",
  ThemeParams = ThemeParams(mode = "paper"),
  TypographyParams = TypographyParams(max_width = 960L)
)
Export(note, "rw-briefing.html")
```

</td>
<td valign="top">

```python
import textengine as te

note = te.Text(
    te.Heading("Three published figures"),
    te.Paragraph(
        "NOAA GML records 425.63 ppm for 2025. "
        "NASA GISTEMP records 1.19 degrees Celsius for 2025. "
        "The Bureau of Labor Statistics records 4.0 percent unemployment on 2026-11-01."
    ),
    te.Metric(label="Global annual mean CO2", value="425.63", unit="ppm", uncertainty="0.05", source="NOAA GML, 2025"),
    te.Paragraph("Supplied uncertainty 0.05 ppm. Not a confidence interval."),
    te.Metric(label="Global temperature anomaly", value="1.19", unit="degrees Celsius", source="NASA GISTEMP, 2025"),
    te.Metric(label="Unemployment rate", value="4.0", unit="percent", source="BLS, 2026-11-01"),
    title="Briefing",
    ThemeParams=te.ThemeParams(mode="paper"),
    TypographyParams=te.TypographyParams(max_width=960),
)
te.Export(note, "rw-briefing.html")
```

</td>
</tr>
</table>

Open `rw-briefing.html`. [The same program is the getting-started page](docs-site/docs/start/python.md).

## Built for big jobs

A 400-slide deck took 3.07 seconds. The file was 0.97 MB.

Ten slides and one hundred slides were timed on the same machine. The middle run at each size, the host, and every trial are in [deck-results.json](dev/tools/deck-results.json). [Read the note](docs-site/docs/guides/scale.md).

## Real measurements

The briefing reads public files retrieved on 13 December 2026. [Sources](docs-site/real-world-gallery/SOURCES.md) · [The ten notes](docs-site/docs/gallery/real-world.md)

## Gallery

![A Python block and an R block, each highlighted for its language](docs-site/docs/images/code.png)

Python and R, highlighted on the page. The same program writes code.pptx. [Python](docs-site/examples/code.py) · [R](docs-site/examples/code.R)

![The 2025 global mean, 425.63 ppm, on the page that also writes the slide](docs-site/docs/images/slides.png)

The 2025 global mean, 425.63 ppm, on the page. The same program writes slides.pptx. [Python](docs-site/examples/slides.py) · [R](docs-site/examples/slides.R)

![2024 and 2023 annual means with the NOAA source line](docs/images/readme/annual.png)

Two years, each with its uncertainty. [Script](dev/examples/readme_gallery.py#L100)

![The 2023 mean on the paper surface and on the ink surface](docs/images/readme/themes.png)

Paper and ink, same words. [Script](dev/examples/readme_gallery.py#L293)

![The mole-fraction equation typeset on the page](docs/images/readme/ratio.png)

The equation, set in place. [Script](dev/examples/readme_gallery.py#L109)

<table>
<tr><td align="center"><img src="docs/images/readme/hero.png" width="280" alt="Three notes from the 2024 annual mean: the figure, the record, and the witness"><br>Three notes from the same annual mean: the figure, the record, and the witness.<br><a href="dev/examples/readme_gallery.py#L270">Script</a></td><td align="center"><img src="docs/images/readme/provenance.png" width="280" alt="419.35 ppm with the NOAA source under the metric"><br>The figure keeps its source.<br><a href="dev/examples/readme_gallery.py#L148">Script</a></td><td align="center"><img src="docs/images/readme/ink.png" width="280" alt="The 2023 mean on the dark ink surface"><br>The same mean, on ink.<br><a href="dev/examples/readme_gallery.py#L140">Script</a></td></tr>
<tr><td align="center"><img src="docs/images/readme/witness.png" width="280" alt="Signed zero and the 17-digit witness printed as typed"><br>Signed zero and the 17-digit witness.<br><a href="dev/examples/readme_gallery.py#L87">Script</a></td><td align="center"><img src="docs/images/readme/protocol.png" width="280" alt="The 2024 record shown as a code block"><br>The record, shown as source.<br><a href="dev/examples/readme_gallery.py#L74">Script</a></td><td align="center"><img src="docs/images/readme/findings.png" width="280" alt="A numbered list of three checks for the next reader"><br>Three checks for the next reader.<br><a href="dev/examples/readme_gallery.py#L121">Script</a></td></tr>
<tr><td align="center"><img src="docs/images/readme/handover.png" width="280" alt="The 2024 mean and the checks before you forward the note"><br>What to check before you forward it.<br><a href="dev/examples/readme_gallery.py#L156">Script</a></td><td align="center"><img src="docs/images/readme/scope.png" width="280" alt="The typeset mole fraction with the sentence beside it"><br>The ratio, with your sentence.<br><a href="dev/examples/readme_gallery.py#L132">Script</a></td><td align="center"><img src="docs/images/readme/example.png" width="280" alt="Signed zero, the 17-digit witness, and the 2024 mean"><br>A short note beside the briefing.<br><a href="dev/examples/readme_gallery.py#L184">Script</a></td></tr>
</table>

## Continue

[Documentation](https://adrianantico.github.io/TextEngine/) · [R reference](docs-site/docs/reference/r.md) · [Python reference](docs-site/docs/reference/python.md) · [Limitations](docs-site/docs/limitations.md) · [Integration](docs/guides/INTEGRATION.md)

## License

TextEngine is available under the [Apache License, Version 2.0](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE).
Bundled components retain their own licenses. See [third-party notices](THIRD_PARTY_NOTICES).
