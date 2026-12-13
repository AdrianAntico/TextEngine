library(TextEngine)

note <- Text(
  Paragraph("The expression is typeset. It is not computed."),
  Equation("\\bar{x}=\\frac{1}{n}\\sum_{i=1}^{n} x_i"),
  title = "Equation"
)
Export(note, "equations.html")
