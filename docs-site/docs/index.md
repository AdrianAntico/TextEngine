# TextEngine

Write the page or the slide in R and in Python, and send the file.

<iframe class="live tall" src="live/rw-briefing.html" title="2025 briefing"></iframe>

![2025 briefing](images/rw-briefing.png){.shot}

425.63 ppm for 2025, NOAA GML, supplied uncertainty 0.05 ppm. 1.19 degrees Celsius for 2025, NASA GISTEMP. 4.0 percent unemployment on 2026-11-01.

[Build this briefing in R](start/r.md) · [Build it in Python](start/python.md)

- **The same briefing in R and in Python.** The [R reference](reference/r.md) and the [Python reference](reference/python.md) use the same blocks, so the page you write in one language is the page you write in the other.
- **425.63 ppm, with the unit and the source on the page.** The [metrics](components/metrics.md) page prints the NOAA annual mean, the uncertainty, and the source from that file.
- **The equation, on the page.** [Equations](components/equations.md) set the LaTeX you write, as a block or inside a sentence.
- **That page as a slide, and a 400-slide deck in one file.** [Slides](components/slides.md) write the 2025 global mean as one 16:9 slide. [Built for big jobs](guides/scale.md) records a 400-slide deck in 3.07 seconds and a 0.97 MB file.
- **Paper for the memo, ink for the dark deck.** [Paper](themes/paper.md) is the light surface. [Ink](themes/ink.md) is the dark surface. The words stay the words you wrote.
- **NOAA, NASA, and the unemployment date on one page you can send.** The [2025 briefing](gallery/real-world.md) is that page.

## The briefing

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


The figures are the last rows of files retrieved on 13 December 2026. [Open the ten notes](gallery/real-world.md).
