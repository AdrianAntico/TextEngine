# paper

The light surface. It is the default.

<iframe class="live" src="../live/theme-paper.html" title="paper"></iframe>

![paper](../images/theme-paper.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    build <- function(mode) {
      Text(
        Heading("Global annual mean"),
        Paragraph("The same figure on paper and on ink."),
        Metric(label = "Global annual mean", value = "425.63", unit = "ppm", uncertainty = "0.05", source = "NOAA GML, 2025"),
        title = "2025 global mean",
        ThemeParams = ThemeParams(mode = mode)
      )
    }
    Export(build("paper"), "theme-paper.html")
    Export(build("ink"), "theme-ink.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/themes.R)

=== "Python"

    ```python
    import textengine as te

    def build(mode):
        return te.Text(
            te.Heading("Global annual mean"),
            te.Paragraph("The same figure on paper and on ink."),
            te.Metric(label="Global annual mean", value="425.63", unit="ppm", uncertainty="0.05", source="NOAA GML, 2025"),
            title="2025 global mean",
            ThemeParams=te.ThemeParams(mode=mode),
        )

    paper = "theme-paper.html"
    ink = "theme-ink.html"
    te.Export(build("paper"), paper)
    te.Export(build("ink"), ink)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/themes.py)


## Options that matter

- mode="paper" is the default light surface.
- The same build() call with mode="ink" is the dark surface.
