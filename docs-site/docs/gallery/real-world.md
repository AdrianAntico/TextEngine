# Real-world notes

Ten notes built from the files in `real-world-gallery/data/`. The programs read those files. They do not download anything. Sources, licenses, and the retrieval date are in [SOURCES.md](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/real-world-gallery/SOURCES.md).

## Annual carbon dioxide

The last row of the NOAA global annual file, with the uncertainty that file supplies.

<iframe class="live" src="../live/rw-co2.html" title="Annual carbon dioxide"></iframe>

![Annual carbon dioxide](../images/rw-co2.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    rows <- read_rows("co2_annual.csv")
    last <- rows[nrow(rows), ]
    note <- Text(
      Heading(paste0("Global mean CO2, ", last$year)),
      Metric("Global annual mean", last$mean, unit = "ppm", uncertainty = last$unc, source = paste0("NOAA GML, ", last$year)),
      Paragraph(paste0("Supplied uncertainty ", last$unc, " ppm. Not a confidence interval.")),
      Reference("NOAA", "Globally averaged marine surface annual mean.", "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
      title = paste0("Global mean CO2, ", last$year),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-co2.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-co2.R)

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
            te.Heading(f"Global mean CO2, {last['year']}"),
            te.Metric("Global annual mean", last["mean"], unit="ppm", uncertainty=last["unc"], source=f"NOAA GML, {last['year']}"),
            te.Paragraph(f"Supplied uncertainty {last['unc']} ppm. Not a confidence interval."),
            te.Reference("NOAA", "Globally averaged marine surface annual mean.", "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"),
            title=f"Global mean CO2, {last['year']}",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-co2.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-co2.py)


## Mauna Loa, month by month

The last published months at Mauna Loa, as a list.

<iframe class="live" src="../live/rw-mlo.html" title="Mauna Loa, month by month"></iframe>

![Mauna Loa, month by month](../images/rw-mlo.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    months <- c("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
    rows <- read_rows("co2_monthly.csv")
    rows <- utils::tail(rows, 12)
    items <- paste0(months[as.integer(rows$month)], " ", rows$year, ": ", rows$average, " ppm")
    note <- Text(
      Heading("Mauna Loa monthly mean"),
      Paragraph("Each line is a published monthly average. The deseasonalized value stays in the file and is not drawn here."),
      List(as.list(items)),
      title = "Mauna Loa",
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-mlo.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-mlo.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    MONTHS = [None, "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "co2_monthly.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))[-12:]
        items = [f"{MONTHS[int(row['month'])]} {row['year']}: {row['average']} ppm" for row in rows]
        note = te.Text(
            te.Heading("Mauna Loa monthly mean"),
            te.Paragraph("Each line is a published monthly average. The deseasonalized value stays in the file and is not drawn here."),
            te.List(items),
            title="Mauna Loa",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-mlo.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-mlo.py)


## Global temperature anomaly

The last complete annual anomaly in the NASA GISTEMP file.

<iframe class="live" src="../live/rw-temperature.html" title="Global temperature anomaly"></iframe>

![Global temperature anomaly](../images/rw-temperature.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    rows <- read_rows("gistemp_annual.csv")
    last <- rows[nrow(rows), ]
    note <- Text(
      Heading(paste0("Global anomaly, ", last$year)),
      Metric("Annual anomaly", last$anomaly, unit = "degrees Celsius", source = paste0("NASA GISTEMP, ", last$year)),
      Paragraph("The value is the published J-D mean. A year with no J-D value is not in the file."),
      title = paste0("Global anomaly, ", last$year),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-temperature.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-temperature.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "gistemp_annual.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            last = list(csv.DictReader(handle))[-1]
        note = te.Text(
            te.Heading(f"Global anomaly, {last['year']}"),
            te.Metric("Annual anomaly", last["anomaly"], unit="degrees Celsius", source=f"NASA GISTEMP, {last['year']}"),
            te.Paragraph("The value is the published J-D mean. A year with no J-D value is not in the file."),
            title=f"Global anomaly, {last['year']}",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-temperature.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-temperature.py)


## Two Treasury yields

The latest published two-year and ten-year prints, and their difference as stored in the snapshot.

<iframe class="live" src="../live/rw-treasury.html" title="Two Treasury yields"></iframe>

![Two Treasury yields](../images/rw-treasury.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    rows <- read_rows("treasury.csv")
    last <- rows[nrow(rows), ]
    note <- Text(
      Heading(paste0("Treasury yields, ", last$date)),
      Metric("Two-year", last$dgs2, unit = "percent", source = last$date),
      Metric("Ten-year", last$dgs10, unit = "percent", source = last$date),
      Paragraph(paste0("The spread in the snapshot is ", last$spread, " percentage points. It is the ten-year print minus the two-year print, calculated while the snapshot was built.")),
      title = paste0("Treasury yields, ", last$date),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-treasury.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-treasury.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "treasury.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            last = list(csv.DictReader(handle))[-1]
        note = te.Text(
            te.Heading(f"Treasury yields, {last['date']}"),
            te.Metric("Two-year", last["dgs2"], unit="percent", source=last["date"]),
            te.Metric("Ten-year", last["dgs10"], unit="percent", source=last["date"]),
            te.Paragraph(f"The spread in the snapshot is {last['spread']} percentage points. It is the ten-year print minus the two-year print, calculated while the snapshot was built."),
            title=f"Treasury yields, {last['date']}",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-treasury.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-treasury.py)


## Unemployment rate

The latest rate in the snapshot, already expressed in percent.

<iframe class="live" src="../live/rw-unemployment.html" title="Unemployment rate"></iframe>

![Unemployment rate](../images/rw-unemployment.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    rows <- read_rows("unemployment.csv")
    last <- rows[nrow(rows), ]
    note <- Text(
      Heading(paste0("Unemployment, ", last$date)),
      Metric("Unemployment rate", last$rate, unit = "percent", source = last$date),
      Paragraph("The rate is the published percent. It was not divided or multiplied here."),
      title = paste0("Unemployment, ", last$date),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-unemployment.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-unemployment.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "unemployment.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            last = list(csv.DictReader(handle))[-1]
        note = te.Text(
            te.Heading(f"Unemployment, {last['date']}"),
            te.Metric("Unemployment rate", last["rate"], unit="percent", source=last["date"]),
            te.Paragraph("The rate is the published percent. It was not divided or multiplied here."),
            title=f"Unemployment, {last['date']}",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-unemployment.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-unemployment.py)


## Earthquakes of magnitude 6 and over

The strongest event in the USGS extract, then the next four.

<iframe class="live" src="../live/rw-earthquakes.html" title="Earthquakes of magnitude 6 and over"></iframe>

![Earthquakes of magnitude 6 and over](../images/rw-earthquakes.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    rows <- read_rows("earthquakes.csv")
    order <- order(as.numeric(rows$magnitude), decreasing = TRUE)
    top <- utils::head(rows[order, ], 5)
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
    import csv
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "earthquakes.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        ranked = sorted(rows, key=lambda row: float(row["magnitude"]), reverse=True)[:5]
        items = [f"{row['place']}: magnitude {row['magnitude']}, depth {row['depth_km']} km" for row in ranked]
        note = te.Text(
            te.Heading("Magnitude 6 and over"),
            te.Paragraph(f"The strongest event in this extract is magnitude {ranked[0]['magnitude']}, {ranked[0]['place']}."),
            te.List(items),
            te.Paragraph("The five lines are ordered by the published magnitude. The order was applied in this program."),
            title="Earthquakes",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-earthquakes.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-earthquakes.py)


## One country's population

The United States population published for 2024. No region total is added.

<iframe class="live" src="../live/rw-population.html" title="One country's population"></iframe>

![One country's population](../images/rw-population.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    rows <- read_rows("population.csv")
    usa <- rows[rows$name == "United States", ]
    note <- Text(
      Heading("United States, 2024"),
      Metric("Population", usa$population, unit = "people", source = "World Bank, 2024"),
      Paragraph("This is the published country value. Region rows in the file have an empty population cell, and no region total is added here."),
      title = "United States, 2024",
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-population.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-population.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "population.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            usa = next(row for row in csv.DictReader(handle) if row["name"] == "United States")
        note = te.Text(
            te.Heading("United States, 2024"),
            te.Metric("Population", usa["population"], unit="people", source="World Bank, 2024"),
            te.Paragraph("This is the published country value. Region rows in the file have an empty population cell, and no region total is added here."),
            title="United States, 2024",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-population.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-population.py)


## One country's GDP

The United States 2024 GDP published in current US dollars.

<iframe class="live" src="../live/rw-gdp.html" title="One country's GDP"></iframe>

![One country's GDP](../images/rw-gdp.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    rows <- read_rows("gdp.csv")
    usa <- rows[rows$country == "United States", ]
    note <- Text(
      Heading("United States GDP, 2024"),
      Metric("GDP", usa$gdp, unit = "current US dollars", source = "World Bank, 2024"),
      Paragraph("The file keeps the twelve largest published values, ordered while the snapshot was built."),
      title = "United States GDP, 2024",
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-gdp.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-gdp.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "gdp.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            usa = next(row for row in csv.DictReader(handle) if row["country"] == "United States")
        note = te.Text(
            te.Heading("United States GDP, 2024"),
            te.Metric("GDP", usa["gdp"], unit="current US dollars", source="World Bank, 2024"),
            te.Paragraph("The file keeps the twelve largest published values, ordered while the snapshot was built."),
            title="United States GDP, 2024",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-gdp.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-gdp.py)


## Consumer price index

The latest monthly index in the snapshot.

<iframe class="live" src="../live/rw-prices.html" title="Consumer price index"></iframe>

![Consumer price index](../images/rw-prices.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    rows <- read_rows("cpi.csv")
    last <- rows[nrow(rows), ]
    note <- Text(
      Heading(paste0("Consumer prices, ", last$date)),
      Metric("Consumer price index", last$index, unit = "1982-84 = 100", source = last$date),
      Paragraph("The index is the published level. It is not a rate of change."),
      title = paste0("Consumer prices, ", last$date),
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-prices.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-prices.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / "cpi.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            last = list(csv.DictReader(handle))[-1]
        note = te.Text(
            te.Heading(f"Consumer prices, {last['date']}"),
            te.Metric("Consumer price index", last["index"], unit="1982-84 = 100", source=last["date"]),
            te.Paragraph("The index is the published level. It is not a rate of change."),
            title=f"Consumer prices, {last['date']}",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-prices.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-prices.py)


## A one-page briefing

Carbon dioxide, the temperature anomaly, and the unemployment rate on one page.

<iframe class="live" src="../live/rw-briefing.html" title="A one-page briefing"></iframe>

![A one-page briefing](../images/rw-briefing.png){.shot}

=== "R"

    ```r
    args <- commandArgs(trailingOnly = FALSE)
    match <- grep("^--file=", args, value = TRUE)
    here <- dirname(normalizePath(sub("^--file=", "", match[[1]])))
    read_rows <- function(name) {
      utils::read.csv(file.path(here, "..", "real-world-gallery", "data", name), colClasses = "character")
    }

    library(TextEngine)
    carbon <- read_rows("co2_annual.csv")
    carbon <- carbon[nrow(carbon), ]
    temperature <- read_rows("gistemp_annual.csv")
    temperature <- temperature[nrow(temperature), ]
    unemployment <- read_rows("unemployment.csv")
    unemployment <- unemployment[nrow(unemployment), ]
    note <- Text(
      Heading("Three published figures"),
      Metric("Global annual mean CO2", carbon$mean, unit = "ppm", uncertainty = carbon$unc, source = paste0("NOAA GML, ", carbon$year)),
      Paragraph(paste0("Supplied uncertainty ", carbon$unc, " ppm. Not a confidence interval.")),
      Metric("Global temperature anomaly", temperature$anomaly, unit = "degrees Celsius", source = paste0("NASA GISTEMP, ", temperature$year)),
      Metric("Unemployment rate", unemployment$rate, unit = "percent", source = unemployment$date),
      title = "Briefing",
      ThemeParams = ThemeParams(mode = "paper")
    )
    Export(note, "rw-briefing.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-briefing.R)

=== "Python"

    ```python
    import csv
    import textengine as te
    from pathlib import Path

    def last_row(name):
        path = Path(__file__).resolve().parents[1] / "real-world-gallery" / "data" / name
        with path.open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))[-1]

    def render(folder):
        folder = Path(folder)
        carbon = last_row("co2_annual.csv")
        temperature = last_row("gistemp_annual.csv")
        unemployment = last_row("unemployment.csv")
        note = te.Text(
            te.Heading("Three published figures"),
            te.Metric("Global annual mean CO2", carbon["mean"], unit="ppm", uncertainty=carbon["unc"], source=f"NOAA GML, {carbon['year']}"),
            te.Paragraph(f"Supplied uncertainty {carbon['unc']} ppm. Not a confidence interval."),
            te.Metric("Global temperature anomaly", temperature["anomaly"], unit="degrees Celsius", source=f"NASA GISTEMP, {temperature['year']}"),
            te.Metric("Unemployment rate", unemployment["rate"], unit="percent", source=unemployment["date"]),
            title="Briefing",
            ThemeParams=te.ThemeParams(mode="paper"),
        )
        dest = folder / "rw-briefing.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/rw-briefing.py)

