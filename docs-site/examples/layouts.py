import textengine as te

note = te.Text(
    te.Heading("What was counted"),
    te.List(["Boats at the desk", "The hour of the count", "The person who counted"]),
    te.Quote([te.Paragraph("Eighteen boats were at the desk.")]),
    te.Disclosure("How to read this", [te.Paragraph("The list is the three items above.")]),
    title="Layout",
)
dest = "layouts.html"
te.Export(note, dest)
