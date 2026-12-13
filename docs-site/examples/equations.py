import textengine as te

note = te.Text(
    te.Paragraph("The sample mean, typeset."),
    te.Equation(r"\bar{x}=\frac{1}{n}\sum_{i=1}^{n} x_i"),
    title="Equation",
)
dest = "equations.html"
te.Export(note, dest)
