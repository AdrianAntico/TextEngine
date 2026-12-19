# Layouts

Add a heading, a list, a quotation, or a disclosure.

<iframe class="live" src="../live/layouts.html" title="Layouts"></iframe>

![Layouts](../images/layouts.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Heading("What was counted"),
      List(list("Boats at the desk", "The hour of the count", "The person who counted")),
      Quote(list(Paragraph("Eighteen boats were at the desk."))),
      Disclosure(summary = "How to read this", content = list(Paragraph("The list is the three items above."))),
      title = "Layout"
    )
    Export(note, "layouts.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/layouts.R)

=== "Python"

    ```python
    import textengine as te

    note = te.Text(
        te.Heading("What was counted"),
        te.List(["Boats at the desk", "The hour of the count", "The person who counted"]),
        te.Quote([te.Paragraph("Eighteen boats were at the desk.")]),
        te.Disclosure(summary="How to read this", content=[te.Paragraph("The list is the three items above.")]),
        title="Layout",
    )
    dest = "layouts.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/layouts.py)


## Options that matter

- List items are strings or blocks. ordered=True numbers them.
- Quote takes a list of blocks. A bare string is rejected.
- Disclosure takes a summary and the blocks inside it.
