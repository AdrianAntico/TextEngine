# ink

The dark surface. The words are the ones in the program.

<iframe class="live" src="../live/theme-ink.html" title="ink"></iframe>

![ink](../images/theme-ink.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    build <- function(mode) {
      Text(
        Heading("Field note"),
        Paragraph("The same words on paper and on ink."),
        Metric("Boats at the desk", "18", unit = "boats", source = "Tuesday count"),
        title = "Field note",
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
    from pathlib import Path

    def build(mode):
        return te.Text(
            te.Heading("Field note"),
            te.Paragraph("The same words on paper and on ink."),
            te.Metric("Boats at the desk", "18", unit="boats", source="Tuesday count"),
            title="Field note",
            ThemeParams=te.ThemeParams(mode=mode),
        )

    def render(folder):
        folder = Path(folder)
        paper = folder / "theme-paper.html"
        ink = folder / "theme-ink.html"
        te.Export(build("paper"), paper)
        te.Export(build("ink"), ink)
        return [paper, ink]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/themes.py)


## Options that matter

- mode="ink" is the dark surface.
- Ink does not change metrics, equations, or the supplied words.
