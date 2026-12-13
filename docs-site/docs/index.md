# TextEngine

Build the same note in R and Python. Send it as HTML, or as one slide.

<iframe class="live" src="live/field-note.html" title="Field note"></iframe>

![Field note](images/field-note.png){.shot}

[Build this note in R](start/r.md) · [Build it in Python](start/python.md)

Choose TextEngine when the same note has to be built in R and Python, the numbers have to stay the ones you typed, and the file you send is a page or a slide.

- **Use the same block names in R and Python.** The [R reference](reference/r.md) and the [Python reference](reference/python.md) list one signature per block.
- **Print a supplied figure as itself.** The [metrics](components/metrics.md) page places the NOAA annual mean and the uncertainty from that file on the page. TextEngine does not calculate either one.
- **Typeset an equation without evaluating it.** [Equations](components/equations.md) render the LaTeX you supply.
- **Send the same component as a page or as one slide.** [Documents](components/documents.md) write HTML. [Slides](components/slides.md) write one 16:9 slide from that component.
- **Switch the page between paper and ink.** [Themes](components/themes.md) keep the words and change the surface.
- **Keep a long deck in one file.** [Built for big jobs](guides/scale.md) records how long a 400-slide deck took on the machine that ran the harness, and how large the file was.

## A note in 30 seconds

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


## Real measurements

The gallery uses files retrieved on 13 December 2026. [Open the ten notes](gallery/real-world.md).

<iframe class="live" src="live/rw-co2.html" title="Annual carbon dioxide"></iframe>

![Annual carbon dioxide](images/rw-co2.png){.shot}
