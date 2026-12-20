# Metrics

Print one figure with its unit, its uncertainty, and its source.

<iframe class="live" src="../live/metrics.html" title="Metrics"></iframe>

![Metrics](../images/metrics.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    path <- "co2_annual.csv"
    rows <- data.table::fread(path, colClasses = "character")
    last <- tail(rows, 1)
    note <- Text(
      Metric(label = "Global annual mean", value = last$mean, unit = "ppm", uncertainty = last$unc, source = paste0("NOAA GML, ", last$year)),
      Paragraph(paste0("Supplied uncertainty ", last$unc, " ppm. Not a confidence interval.")),
      title = paste0("Global annual mean, ", last$year),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "metrics.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/metrics.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "co2_annual.csv"
    last = pl.read_csv(path, infer_schema=False).row(-1, named=True)
    note = te.Text(
        te.Metric(label="Global annual mean", value=last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
        te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
        title=f"Global annual mean, {last['year']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "metrics.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/metrics.py)


## Options that matter

- label, value, unit, uncertainty, and source are strings.
- This page reads the last row of the NOAA annual file. The number on the page is 425.63 ppm for 2025, with uncertainty 0.05.
