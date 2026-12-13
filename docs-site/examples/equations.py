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
