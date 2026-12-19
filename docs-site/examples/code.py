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
