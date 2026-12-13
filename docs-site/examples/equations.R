library(TextEngine)

note <- Text(
  Paragraph("The sample mean, typeset."),
  Equation("\\bar{x}=\\frac{1}{n}\\sum_{i=1}^{n} x_i"),
  title = "Equation"
)
Export(note, "equations.html")
