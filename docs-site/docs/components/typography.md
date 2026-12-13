# Typography

Bold, italic, and code are flags on a span. They do not change the words.

<iframe class="live" src="../live/typography.html" title="Typography"></iframe>

![Typography](../images/typography.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Paragraph(list(
        Span("The desk counted "),
        Span("eighteen", bold = TRUE),
        Span(" boats, with the word "),
        Span("boats", italic = TRUE),
        Span(" and the token "),
        Span("n = 18", code = TRUE)
      )),
      title = "Typography"
    )
    Export(note, "typography.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/typography.R)

=== "Python"

    ```python
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        note = te.Text(
            te.Paragraph([
                te.Span("The desk counted "),
                te.Span("eighteen", bold=True),
                te.Span(" boats, with the word "),
                te.Span("boats", italic=True),
                te.Span(" and the token "),
                te.Span("n = 18", code=True),
            ]),
            title="Typography",
        )
        dest = folder / "typography.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/typography.py)


## Options that matter

- Span flags are bold, italic, underline, strike, code, superscript, and subscript.
- StyleParams on a span overrides the component typography for that span.
- TypographyParams sets the component defaults. It does not restyle one word.
