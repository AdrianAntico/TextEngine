# Themes

Choose paper or ink. The words on the page stay the words you wrote.

<iframe class="live" src="../live/theme-paper.html" title="Themes"></iframe>

![Themes](../images/theme-paper.png){.shot}

<iframe class="live" src="../live/theme-ink.html" title="Ink"></iframe>

![Ink](../images/theme-ink.png){.shot}

[Ink](../themes/ink.md) is the dark surface.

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

- ThemeParams mode is paper or ink.
- accent is an optional six-digit hex color.
- The theme changes the surface. The words stay the words in the program.
