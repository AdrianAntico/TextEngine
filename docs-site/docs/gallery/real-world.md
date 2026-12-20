# Real-world notes

For the CSV examples, install Polars with `python -m pip install 'polars>=1.35'` or data.table with `install.packages('data.table')`. Keep measurements as text so displayed decimals match the source.

Ten notes built from the files in `real-world-gallery/data/`. The programs read those files. Sources, licenses, and the retrieval date are in [SOURCES.md](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/real-world-gallery/SOURCES.md).

## A one-page briefing

425.63 ppm for 2025, NOAA GML, with supplied uncertainty 0.05 ppm. 1.19 degrees Celsius for 2025, NASA GISTEMP. 4.0 percent unemployment on 2026-11-01.

<iframe class="live tall" src="../live/rw-briefing.html" title="A one-page briefing"></iframe>

![A one-page briefing](../images/rw-briefing.png){.shot}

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


## Annual carbon dioxide

2025 annual mean 425.63 ppm, supplied uncertainty 0.05 ppm, NOAA GML.

<iframe class="live" src="../live/rw-co2.html" title="Annual carbon dioxide"></iframe>

![Annual carbon dioxide](../images/rw-co2.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    rows <- data.table::fread("co2_annual.csv", colClasses = "character")
    last <- tail(rows, 1)
    note <- Text(
      Heading(paste0("Global mean CO2, ", last$year)),
      Metric(label = "Global annual mean", value = last$mean, unit = "ppm", uncertainty = last$unc, source = paste0("NOAA GML, ", last$year)),
      Paragraph(paste0("Supplied uncertainty ", last$unc, " ppm. Not a confidence interval.")),
      Reference(label = "NOAA", content = "Globally averaged marine surface annual mean.", href = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
      title = paste0("Global mean CO2, ", last$year),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-co2.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-co2.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "co2_annual.csv"
    last = pl.read_csv(path, infer_schema=False).row(-1, named=True)
    note = te.Text(
        te.Heading(f"Global mean CO2, {last['year']}"),
        te.Metric(label="Global annual mean", value=last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
        te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
        te.Reference(label="NOAA", content="Globally averaged marine surface annual mean.", href="https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
        title=f"Global mean CO2, {last['year']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-co2.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-co2.py)


## Global temperature anomaly

2025 J-D anomaly 1.19 degrees Celsius, NASA GISTEMP.

<iframe class="live" src="../live/rw-temperature.html" title="Global temperature anomaly"></iframe>

![Global temperature anomaly](../images/rw-temperature.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    rows <- data.table::fread("gistemp_annual.csv", colClasses = "character")
    last <- tail(rows, 1)
    note <- Text(
      Heading(paste0("Global anomaly, ", last$year)),
      Metric(label = "Annual anomaly", value = last$anomaly, unit = "degrees Celsius", source = paste0("NASA GISTEMP, ", last$year)),
      Paragraph("The value is the published J-D mean for that year."),
      title = paste0("Global anomaly, ", last$year),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-temperature.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-temperature.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "gistemp_annual.csv"
    last = pl.read_csv(path, infer_schema=False).row(-1, named=True)
    note = te.Text(
        te.Heading(f"Global anomaly, {last['year']}"),
        te.Metric(label="Annual anomaly", value=last["anomaly"], unit="degrees Celsius", source=f"NASA GISTEMP, {last['year']}"),
        te.Paragraph("The value is the published J-D mean for that year."),
        title=f"Global anomaly, {last['year']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-temperature.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-temperature.py)


## Two Treasury yields

2026-12-10: two-year 4.78, ten-year 4.93, spread 0.15.

<iframe class="live" src="../live/rw-treasury.html" title="Two Treasury yields"></iframe>

![Two Treasury yields](../images/rw-treasury.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    rows <- data.table::fread("treasury.csv", colClasses = "character")
    last <- tail(rows, 1)
    note <- Text(
      Heading(paste0("Treasury yields, ", last$date)),
      Metric(label = "Two-year", value = last$dgs2, unit = "percent", source = last$date),
      Metric(label = "Ten-year", value = last$dgs10, unit = "percent", source = last$date),
      Paragraph(paste0("The spread is ", last$spread, " percentage points, the ten-year print minus the two-year print.")),
      title = paste0("Treasury yields, ", last$date),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-treasury.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-treasury.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "treasury.csv"
    last = pl.read_csv(path, infer_schema=False).row(-1, named=True)
    note = te.Text(
        te.Heading(f"Treasury yields, {last['date']}"),
        te.Metric(label="Two-year", value=last["dgs2"], unit="percent", source=last["date"]),
        te.Metric(label="Ten-year", value=last["dgs10"], unit="percent", source=last["date"]),
        te.Paragraph(f"The spread is {last['spread']} percentage points, the ten-year print minus the two-year print."),
        title=f"Treasury yields, {last['date']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-treasury.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-treasury.py)


## Earthquakes of magnitude 6 and over

The strongest event in the USGS extract, then the next four.

<iframe class="live" src="../live/rw-earthquakes.html" title="Earthquakes of magnitude 6 and over"></iframe>

![Earthquakes of magnitude 6 and over](../images/rw-earthquakes.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    rows <- data.table::fread("earthquakes.csv", colClasses = "character")
    top <- head(rows[order(-as.numeric(magnitude))], 5)
    items <- paste0(top$place, ": magnitude ", top$magnitude, ", depth ", top$depth_km, " km")
    note <- Text(
      Heading("Magnitude 6 and over"),
      Paragraph(paste0("The strongest event in this extract is magnitude ", top$magnitude[[1]], ", ", top$place[[1]], ".")),
      List(as.list(items)),
      Paragraph("The five lines are ordered by the published magnitude. The order was applied in this program."),
      title = "Earthquakes",
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-earthquakes.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-earthquakes.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "earthquakes.csv"
    ranked = (
        pl.read_csv(path, infer_schema=False)
        .sort(pl.col("magnitude").cast(pl.Float64), descending=True, maintain_order=True)
        .head(5)
    )
    items = ranked.select(
        pl.format("{}: magnitude {}, depth {} km", "place", "magnitude", "depth_km")
    ).to_series().to_list()
    note = te.Text(
        te.Heading("Magnitude 6 and over"),
        te.Paragraph(f"The strongest event in this extract is magnitude {ranked[0]['magnitude']}, {ranked[0]['place']}."),
        te.List(items),
        te.Paragraph("The five lines are ordered by the published magnitude. The order was applied in this program."),
        title="Earthquakes",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-earthquakes.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-earthquakes.py)


## One country's GDP

United States, 2024: 29298013000000 current US dollars.

<iframe class="live" src="../live/rw-gdp.html" title="One country's GDP"></iframe>

![One country's GDP](../images/rw-gdp.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    rows <- data.table::fread("gdp.csv", colClasses = "character")
    usa <- rows[country == "United States"]
    note <- Text(
      Heading("United States GDP, 2024"),
      Metric(label = "GDP", value = usa$gdp, unit = "current US dollars", source = "World Bank, 2024"),
      Paragraph(paste0("The United States published ", usa$gdp, " current US dollars for 2024.")),
      title = "United States GDP, 2024",
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-gdp.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-gdp.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "gdp.csv"
    usa = pl.read_csv(path, infer_schema=False).filter(pl.col("country") == "United States").row(0, named=True)
    note = te.Text(
        te.Heading("United States GDP, 2024"),
        te.Metric(label="GDP", value=usa["gdp"], unit="current US dollars", source="World Bank, 2024"),
        te.Paragraph(f"The United States published {usa['gdp']} current US dollars for 2024."),
        title="United States GDP, 2024",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-gdp.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-gdp.py)


## Unemployment rate

4.0 percent on 2026-11-01.

<iframe class="live" src="../live/rw-unemployment.html" title="Unemployment rate"></iframe>

![Unemployment rate](../images/rw-unemployment.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    rows <- data.table::fread("unemployment.csv", colClasses = "character")
    last <- tail(rows, 1)
    note <- Text(
      Heading(paste0("Unemployment, ", last$date)),
      Metric(label = "Unemployment rate", value = last$rate, unit = "percent", source = last$date),
      Paragraph("The rate is the published percent. It was not divided or multiplied here."),
      title = paste0("Unemployment, ", last$date),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-unemployment.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-unemployment.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "unemployment.csv"
    last = pl.read_csv(path, infer_schema=False).row(-1, named=True)
    note = te.Text(
        te.Heading(f"Unemployment, {last['date']}"),
        te.Metric(label="Unemployment rate", value=last["rate"], unit="percent", source=last["date"]),
        te.Paragraph("The rate is the published percent. It was not divided or multiplied here."),
        title=f"Unemployment, {last['date']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-unemployment.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-unemployment.py)


## Consumer price index

337.196 on 2026-11-01, index level 1982-84=100.

<iframe class="live" src="../live/rw-prices.html" title="Consumer price index"></iframe>

![Consumer price index](../images/rw-prices.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    rows <- data.table::fread("cpi.csv", colClasses = "character")
    last <- tail(rows, 1)
    note <- Text(
      Heading(paste0("Consumer prices, ", last$date)),
      Metric(label = "Consumer price index", value = last$index, unit = "1982-84 = 100", source = last$date),
      Paragraph("The index is the published level for that month."),
      title = paste0("Consumer prices, ", last$date),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-prices.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-prices.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "cpi.csv"
    last = pl.read_csv(path, infer_schema=False).row(-1, named=True)
    note = te.Text(
        te.Heading(f"Consumer prices, {last['date']}"),
        te.Metric(label="Consumer price index", value=last["index"], unit="1982-84 = 100", source=last["date"]),
        te.Paragraph("The index is the published level for that month."),
        title=f"Consumer prices, {last['date']}",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-prices.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-prices.py)


## One country's population

United States, 2024: 340003797.

<iframe class="live" src="../live/rw-population.html" title="One country's population"></iframe>

![One country's population](../images/rw-population.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    rows <- data.table::fread("population.csv", colClasses = "character")
    usa <- rows[name == "United States"]
    note <- Text(
      Heading("United States, 2024"),
      Metric(label = "Population", value = usa$population, unit = "people", source = "World Bank, 2024"),
      Paragraph("This is the published country value. Region rows in the file have an empty population cell, and no region total is added here."),
      title = "United States, 2024",
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-population.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-population.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    path = "population.csv"
    usa = pl.read_csv(path, infer_schema=False).filter(pl.col("name") == "United States").row(0, named=True)
    note = te.Text(
        te.Heading("United States, 2024"),
        te.Metric(label="Population", value=usa["population"], unit="people", source="World Bank, 2024"),
        te.Paragraph("This is the published country value. Region rows in the file have an empty population cell, and no region total is added here."),
        title="United States, 2024",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-population.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-population.py)


## Mauna Loa, month by month

The last published months at Mauna Loa, each as a monthly average in ppm.

<iframe class="live" src="../live/rw-mlo.html" title="Mauna Loa, month by month"></iframe>

![Mauna Loa, month by month](../images/rw-mlo.png){.shot}

=== "R"

    ```r
    library(TextEngine)
    months <- c("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
    rows <- data.table::fread("co2_monthly.csv", colClasses = "character")
    rows <- utils::tail(rows, 12)
    items <- paste0(months[as.integer(rows$month)], " ", rows$year, ": ", rows$average, " ppm")
    note <- Text(
      Heading("Mauna Loa monthly mean"),
      Paragraph("Each line is a published monthly average."),
      List(as.list(items)),
      title = "Mauna Loa",
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-mlo.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-mlo.R)

=== "Python"

    ```python
    import polars as pl
    import textengine as te

    MONTHS = [None, "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

    path = "co2_monthly.csv"
    rows = pl.read_csv(path, infer_schema=False).tail(12)
    month = pl.col("month").cast(pl.Int32).replace_strict(range(1, 13), MONTHS[1:])
    items = rows.select(pl.format("{} {}: {} ppm", month, "year", "average")).to_series().to_list()
    note = te.Text(
        te.Heading("Mauna Loa monthly mean"),
        te.Paragraph("Each line is a published monthly average."),
        te.List(items),
        title="Mauna Loa",
        ThemeParams=te.ThemeParams(mode="paper"),
    )
    dest = "rw-mlo.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-mlo.py)

