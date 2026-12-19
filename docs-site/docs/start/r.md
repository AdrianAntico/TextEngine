# Getting started in R

R 4.5 or 4.6. Version 2.2.0. Slide export uses the Python package, so install `textengine-py[slides]` first.

```r
remotes::install_github("AdrianAntico/TextEngine")

Sys.setenv(TEXTENGINE_PYTHON = "path/to/python")
```

`TEXTENGINE_PYTHON` is the interpreter that has the slides extra.

The other language is the [Python guide](python.md). The program below is the briefing.

<iframe class="live tall" src="../live/rw-briefing.html" title="2025 briefing"></iframe>

![2025 briefing](../images/rw-briefing.png){.shot}

=== "R"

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

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-briefing.R)

=== "Python"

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

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-briefing.py)


## Options that matter

- The three figures are the published values: 425.63 ppm for 2025, 1.19 degrees Celsius for 2025, and 4.0 percent on 2026-11-01.
- Export writes rw-briefing.html.
- TypographyParams(max_width=960) sets the column.
- The surface is paper.

Open `rw-briefing.html`. For a slide, the [slides page](../components/slides.md) writes `slides.pptx`.
