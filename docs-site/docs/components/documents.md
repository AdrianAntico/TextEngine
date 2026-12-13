# Documents

A document is one component. The blocks stay in the order you pass them.

<iframe class="live" src="../live/documents.html" title="Documents"></iframe>

![Documents](../images/documents.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Heading("Desk count"),
      Paragraph("Eighteen boats were at the desk. The sentence is the count that was supplied."),
      Reference("Note", "The count is the sentence above. It is not taken from a public file.", "https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/documents.R"),
      title = "Desk count"
    )
    Export(note, "documents.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/documents.R)

=== "Python"

    ```python
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        note = te.Text(
            te.Heading("Desk count"),
            te.Paragraph("Eighteen boats were at the desk. The sentence is the count that was supplied."),
            te.Reference("Note", "The count is the sentence above. It is not taken from a public file.", "https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/documents.py"),
            title="Desk count",
        )
        dest = folder / "documents.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/documents.py)


## Options that matter

- Heading, Paragraph, Metric, and Reference are blocks in one component.
- Reference takes a label, the text you supply, and an http or https URL. It does not fetch the page.
- The title is the component title. It is not copied from the first heading.
