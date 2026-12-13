# Equations

An equation is the LaTeX you supply, typeset and not evaluated.

<iframe class="live" src="../live/equations.html" title="Equations"></iframe>

![Equations](../images/equations.png){.shot}

=== "R"

    ```r
    library(TextEngine)

    note <- Text(
      Paragraph("The expression is typeset. It is not computed."),
      Equation("\\bar{x}=\\frac{1}{n}\\sum_{i=1}^{n} x_i"),
      title = "Equation"
    )
    Export(note, "equations.html")
    ```

    [Download the R program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/equations.R)

=== "Python"

    ```python
    import textengine as te
    from pathlib import Path

    def render(folder):
        folder = Path(folder)
        note = te.Text(
            te.Paragraph("The expression is typeset. It is not computed."),
            te.Equation(r"\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i"),
            title="Equation",
        )
        dest = folder / "equations.html"
        te.Export(note, dest)
        return [dest]

    if __name__ == "__main__":
        render(Path("."))
    ```

    [Download the Python program](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/examples/equations.py)


## Options that matter

- inline=False is a block equation. inline=True sits in a paragraph.
- The LaTeX is typeset. It is not calculated.
- A component that contains an equation keeps the math fonts in the HTML file.
