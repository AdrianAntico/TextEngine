# TextEngine

Write the page or the slide in R and in Python, and send the file.

Version 2.2.0.

![2025 briefing with 425.63 ppm from NOAA GML, 1.19 degrees Celsius from NASA GISTEMP, and a 4.0 percent unemployment rate on 2026-11-01](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs-site/docs/images/rw-briefing.png)

425.63 ppm for 2025, uncertainty 0.05 ppm, NOAA GML. 1.19 degrees Celsius for 2025, NASA GISTEMP. 4.0 percent unemployment on 2026-11-01, Bureau of Labor Statistics. [Python](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-briefing.py) · [R](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-briefing.R)

```sh
pip install textengine-py
```

The slides extra is `pip install textengine-py[slides]`. Install as `textengine-py`, import as `textengine`. Python 3.10 or newer.

```r
remotes::install_github("AdrianAntico/TextEngine")
```

Slide export from R uses the Python package.

```r
Sys.setenv(TEXTENGINE_PYTHON = "path/to/python")
```

- **The same briefing in R and in Python.** The [R reference](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/reference/r.md) and the [Python reference](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/reference/python.md) use the same blocks, so the page you write in one language is the page you write in the other.
- **425.63 ppm, with the unit and the source on the page.** The [metrics](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/components/metrics.md) page prints the NOAA annual mean, the uncertainty, and the source from that file.
- **The equation, on the page.** [Equations](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/components/equations.md) set the LaTeX you write, as a block or inside a sentence.
- **That page as a slide, and a 400-slide deck in one file.** [Slides](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/components/slides.md) write the 2025 global mean as one 16:9 slide. [Built for big jobs](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/guides/scale.md) records a 400-slide deck in 3.07 seconds and a 0.97 MB file.
- **Paper for the memo, ink for the dark deck.** [Paper](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/themes/paper.md) is the light surface. [Ink](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/themes/ink.md) is the dark surface. The words stay the words you wrote.
- **NOAA, NASA, and the unemployment date on one page you can send.** The [2025 briefing](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/gallery/real-world.md) is that page.

## The briefing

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

Open `rw-briefing.html`.

## Built for big jobs

A 400-slide deck took 3.07 seconds. The file was 0.97 MB.

[Every trial](https://github.com/AdrianAntico/TextEngine/blob/main/dev/tools/deck-results.json)

## Gallery

![A Python block and an R block, each highlighted for its language](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs-site/docs/images/code.png)

Python and R, highlighted on the page. The same program writes code.pptx. [Python](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/code.py) · [R](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/code.R)

![The 2025 global mean, 425.63 ppm, on the page that also writes the slide](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs-site/docs/images/slides.png)

The 2025 global mean, 425.63 ppm, on the page. The same program writes slides.pptx. [Python](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/slides.py) · [R](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/slides.R)

![2024 and 2023 annual means with the NOAA source line](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/annual.png)

Two years, each with its uncertainty. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L100)

![The 2023 mean on the paper surface and on the ink surface](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/themes.png)

Paper and ink, same words. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L293)

![The mole-fraction equation typeset on the page](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ratio.png)

The equation, set in place. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L109)

![Three notes from the 2024 annual mean: the figure, the record, and the witness](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/hero.png)

Three notes from the same annual mean: the figure, the record, and the witness. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L270)

![419.35 ppm with the NOAA source under the metric](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/provenance.png)

The figure keeps its source. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L148)

![The 2023 mean on the dark ink surface](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ink.png)

The same mean, on ink. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L140)

![Signed zero and the 17-digit witness printed as typed](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/witness.png)

Signed zero and the 17-digit witness. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L87)

![The 2024 record shown as a code block](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/protocol.png)

The record, shown as source. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L74)

![A numbered list of three checks for the next reader](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/findings.png)

Three checks for the next reader. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L121)

![The 2024 mean and the checks before you forward the note](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/handover.png)

What to check before you forward it. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L156)

![The typeset mole fraction with the sentence beside it](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/scope.png)

The ratio, with your sentence. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L132)

![Signed zero, the 17-digit witness, and the 2024 mean](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/example.png)

A short note beside the briefing. [Script](https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L184)

[TextEngine on GitHub](https://github.com/AdrianAntico/TextEngine/blob/main) · [Apache License 2.0](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE)
