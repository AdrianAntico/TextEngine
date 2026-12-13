# Equations

Typeset the LaTeX you write, as its own block or inside a sentence.

<iframe class="live" src="../live/equations.html" title="Equations"></iframe>

![Equations](../images/equations.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Paragraph("The sample mean, typeset."),
      Equation("\\bar{x}=\\frac{1}{n}\\sum_{i=1}^{n} x_i"),
      title = "Equation"
    )
    Export(note, "equations.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/equations.R)

=== "Python"

    ```python
    import textengine as te

    note = te.Text(
        te.Paragraph("The sample mean, typeset."),
        te.Equation(r"\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i"),
        title="Equation",
    )
    dest = "equations.html"
    te.Export(note, dest)
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/equations.py)


## Options that matter

- inline=False is a block equation. inline=True sits in a paragraph.
- The LaTeX is typeset on the page.
- A component that contains an equation keeps the math fonts in the HTML file.
