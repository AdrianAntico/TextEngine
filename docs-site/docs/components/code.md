# Code blocks

A code block keeps the source text and names the language.

<iframe class="live" src="../live/code.html" title="Code blocks"></iframe>

![Code blocks](../images/code.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    source <- paste(
      "note <- Text(",
      "  Paragraph(\"Eighteen boats were at the desk.\"),",
      "  title = \"Field note\"",
      ")",
      "Export(note, \"field-note.html\")",
      sep = "\n"
    )
    note <- Text(
      Code(source, language = "r"),
      title = "Code"
    )
    Export(note, "code.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/code.R)

=== "Python"

    ```python
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        source = "\n".join([
            "note <- Text(",
            "  Paragraph(\"Eighteen boats were at the desk.\"),",
            "  title = \"Field note\"",
            ")",
            "Export(note, \"field-note.html\")",
        ])
        note = te.Text(
            te.Code(source, language="r"),
            title="Code",
        )
        dest = folder / "code.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/code.py)


## Options that matter

- language is plaintext, python, r, javascript, json, sql, or bash.
- The text is stored as written. It is not executed.
