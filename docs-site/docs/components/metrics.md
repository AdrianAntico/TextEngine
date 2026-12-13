# Metrics

A metric prints one supplied value, a unit, an uncertainty string, and a source.

<iframe class="live" src="../live/metrics.html" title="Metrics"></iframe>

![Metrics](../images/metrics.png){.shot}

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
      Metric("Global annual mean", last$mean, unit = "ppm", uncertainty = last$unc, source = paste0("NOAA GML, ", last$year)),
      Paragraph(paste0("Supplied uncertainty ", last$unc, " ppm. Not a confidence interval.")),
      title = paste0("Global annual mean, ", last$year),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "metrics.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/metrics.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "co2_annual.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            last = list(csv.DictReader(handle))[-1]
        note = te.Text(
            te.Metric("Global annual mean", last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
            te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
            title=f"Global annual mean, {last['year']}",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "metrics.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/metrics.py)


## Options that matter

- label, value, unit, uncertainty, and source are strings.
- The value is not rounded and the uncertainty is not turned into an interval.
- This page reads the last row of the NOAA annual file. The number on the page is that row.
