# Layouts

Headings, lists, quotations, and disclosures are blocks in the same component.

<iframe class="live" src="../live/layouts.html" title="Layouts"></iframe>

![Layouts](../images/layouts.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Heading("What was counted"),
      List(list("Boats at the desk", "The hour of the count", "The person who counted")),
      Quote(list(Paragraph("Eighteen boats were at the desk."))),
      Disclosure("How to read this", list(Paragraph("The list is the supplied items. Nothing was totaled."))),
      title = "Layout"
    )
    Export(note, "layouts.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/layouts.R)

=== "Python"

    ```python
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        note = te.Text(
            te.Heading("What was counted"),
            te.List(["Boats at the desk", "The hour of the count", "The person who counted"]),
            te.Quote([te.Paragraph("Eighteen boats were at the desk.")]),
            te.Disclosure("How to read this", [te.Paragraph("The list is the supplied items. Nothing was totaled.")]),
            title="Layout",
        )
        dest = folder / "layouts.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/layouts.py)


## Options that matter

- List items are strings or blocks. ordered=True numbers them.
- Quote takes a list of blocks. A bare string is rejected.
- Disclosure takes a summary and the blocks inside it.
