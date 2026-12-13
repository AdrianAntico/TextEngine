# Save and reopen

Save writes the component. Open reads that file. The picture is the reopened note.

<iframe class="live" src="../live/save.html" title="Save and reopen"></iframe>

![Save and reopen](../images/save.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Paragraph("The reopened note has the same sentence."),
      title = "Saved note"
    )
    Save(note, "saved-note.json")
    Export(Open("saved-note.json"), "save.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/save.R)

=== "Python"

    ```python
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        note = te.Text(
            te.Paragraph("The reopened note has the same sentence."),
            title="Saved note",
        )
        te.Save(note, folder / "saved-note.json")
        dest = folder / "save.html"
        te.Export(te.Open(folder / "saved-note.json"), dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/save.py)


## Options that matter

- Save writes the component as JSON. Open reads that file back.
- The picture is the component after Open, exported to HTML.
- A browser edit is not in the file until that browser save has written it.
