# Getting started in R

Install the package from this repository. Slide export uses the Python package, so install `textengine-py[slides]` and set `TEXTENGINE_PYTHON` to that interpreter.

The other language is the [Python guide](python.md). The program below is the same note.

<iframe class="live" src="../live/field-note.html" title="Field note"></iframe>

![Field note](../images/field-note.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Heading("Field note"),
      Paragraph("Eighteen boats were at the desk."),
      title = "Field note"
    )
    Export(note, "field-note.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/field-note.R)

=== "Python"

    ```python
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        note = te.Text(
            te.Heading("Field note"),
            te.Paragraph("Eighteen boats were at the desk."),
            title="Field note",
        )
        dest = folder / "field-note.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/field-note.py)


## Options that matter

- Text accepts strings and blocks. A string becomes a paragraph.
- Export writes HTML when the path ends in .html.
- The default surface is paper. Pass ThemeParams(mode="ink") for the dark surface.

Open the HTML file beside the program. For a slide, change the path to end in `.pptx` after the slides extra is installed.
