library(TextEngine)

note <- Text(
  Heading("What was counted"),
  List(list("Boats at the desk", "The hour of the count", "The person who counted")),
  Quote(list(Paragraph("Eighteen boats were at the desk."))),
  Disclosure("How to read this", list(Paragraph("The list is the supplied items. Nothing was totaled."))),
  title = "Layout"
)
Export(note, "layouts.html")
