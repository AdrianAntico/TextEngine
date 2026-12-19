# Slides

Send the 2025 global mean, 425.63 ppm, as HTML and as one 16:9 slide named slides.pptx.

<iframe class="live" src="../live/slides.html" title="Slides"></iframe>

![Slides](../images/slides.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    path <- "co2_annual.csv"
    rows <- utils::read.csv(path, colClasses = "character")
    last <- rows[nrow(rows), ]
    note <- Text(
      Heading(paste0("Global mean, ", last$year)),
      Metric(label = "Global annual mean", value = last$mean, unit = "ppm", uncertainty = last$unc, source = paste0("NOAA GML, ", last$year)),
      Paragraph(paste0("Supplied uncertainty ", last$unc, " ppm. Not a confidence interval.")),
      title = paste0("Global mean, ", last$year),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "slides.html")
    Export(note, "slides.pptx")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/slides.R)

=== "Python"

    ```python
    import csv
    import textengine as te

    with open("co2_annual.csv", encoding="utf-8", newline="") as handle:
        last = list(csv.DictReader(handle))[-1]
    note = te.Text(
        te.Heading(f"Global mean, {last['year']}"),
        te.Metric(label="Global annual mean", value=last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
        te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
        title=f"Global mean, {last['year']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    html = "slides.html"
    te.Export(note, html)
    te.Export(note, "slides.pptx")
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/slides.py)


## Options that matter

- A .pptx path writes one slide. A longer deck is a series of AddToSlide calls into a deck you already opened.
- Install the slides extra with textengine-py[slides]. Import the package as textengine.
- PptxFrameParams is the box in English Metric Units. Integers only.
