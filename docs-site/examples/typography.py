import textengine as te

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
dest = "typography.html"
te.Export(note, dest)
