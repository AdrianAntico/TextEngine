# Code blocks

Show the source on the page and name the language.

<iframe class="live" src="../live/code.html" title="Code blocks"></iframe>

![Code blocks](../images/code.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    python_source <- paste(
      "def kept_share(cash, supplies):",
      "    return cash / (cash + supplies)",
      sep = "\n"
    )
    r_source <- paste(
      "kept_share <- function(cash, supplies) {",
      "  cash / (cash + supplies)",
      "}",
      sep = "\n"
    )
    note <- Text(
      Heading("The same check, in Python and in R"),
      Paragraph("Each block is highlighted for the language you name."),
      Code(text = python_source, language = "python"),
      Code(text = r_source, language = "r"),
      title = "Code",
      ThemeParams = ThemeParams(mode = "paper"),
      TypographyParams = TypographyParams(max_width = 880L)
    )
    Export(note, "code.html")
    Export(note, "code.pptx")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/code.R)

=== "Python"

    ```python
    import textengine as te

    python_source = "\n".join([
        "def kept_share(cash, supplies):",
        "    return cash / (cash + supplies)",
    ])
    r_source = "\n".join([
        "kept_share <- function(cash, supplies) {",
        "  cash / (cash + supplies)",
        "}",
    ])
    note = te.Text(
        te.Heading("The same check, in Python and in R"),
        te.Paragraph("Each block is highlighted for the language you name."),
        te.Code(text=python_source, language="python"),
        te.Code(text=r_source, language="r"),
        title="Code",
        ThemeParams=te.ThemeParams(mode="paper"),
        TypographyParams=te.TypographyParams(max_width=880),
    )
    te.Export(note, "code.html")
    te.Export(note, "code.pptx")
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/code.py)


## Options that matter

- language is plaintext, python, r, javascript, json, sql, or bash.
- The text is stored as written and shown with that language.
