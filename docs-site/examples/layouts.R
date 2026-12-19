library(TextEngine)

note <- Text(
  Heading("What was counted"),
  List(list("Boats at the desk", "The hour of the count", "The person who counted")),
  Quote(list(Paragraph("Eighteen boats were at the desk."))),
  Disclosure(summary = "How to read this", content = list(Paragraph("The list is the three items above."))),
  title = "Layout"
)
Export(note, "layouts.html")
