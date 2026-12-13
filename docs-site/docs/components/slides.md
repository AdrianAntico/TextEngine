# Slides

The picture is the HTML note. The same program also writes that note as one 16:9 slide, slides.pptx.

<iframe class="live" src="../live/slides.html" title="Slides"></iframe>

![Slides](../images/slides.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    path <- file.path(here, "..", "real-world-gallery", "data", "co2_annual.csv")
    rows <- utils::read.csv(path, colClasses = "character")
    last <- rows[nrow(rows), ]
    note <- Text(
      Heading(paste0("Global mean, ", last$year)),
      Metric("Global annual mean", last$mean, unit = "ppm", uncertainty = last$unc, source = paste0("NOAA GML, ", last$year)),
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
    from pathlib import Path

    def load():
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "co2_annual.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))[-1]

    def render(folder):
        folder = Path(folder)
        last = load()
        note = te.Text(
            te.Heading(f"Global mean, {last['year']}"),
            te.Metric("Global annual mean", last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
            te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
            title=f"Global mean, {last['year']}",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        html = folder / "slides.html"
        te.Export(note, html)
        te.Export(note, folder / "slides.pptx")
        return [html]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/slides.py)


## Options that matter

- A .pptx path writes one slide. A longer deck is a series of AddToSlide calls.
- AddToSlide does not add slides or change the slide size.
- Install the slides extra with textengine-py[slides]. Import the package as textengine.
- PptxFrameParams is the box in English Metric Units. Integers only.
