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

    note = te.Text(
        te.Paragraph("The reopened note has the same sentence."),
        title="Saved note",
    )
    te.Save(note, "saved-note.json")
    dest = "save.html"
    te.Export(te.Open("saved-note.json"), dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/save.py)


## Options that matter

- Save writes the component as JSON. Open reads that file back.
- The picture is the component after Open, exported to HTML.
- A browser edit reaches the file when that browser save writes it.
