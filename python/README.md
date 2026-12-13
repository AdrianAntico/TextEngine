# TextEngine

Build the same note in R and Python. Send it as HTML, or as one slide.

Version 2.2.0.

```sh
pip install textengine-py
```

Install as `textengine-py`, import as `textengine`.

Choose TextEngine when the same note has to be built in R and Python, the numbers have to stay the ones you typed, and the file you send is a page or a slide.

- **Use the same block names in R and Python.** The [R reference](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/reference/r.md) and the [Python reference](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/reference/python.md) list one signature per block.
- **Print a supplied figure as itself.** The [metrics](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/components/metrics.md) page places the NOAA annual mean and the uncertainty from that file on the page. TextEngine does not calculate either one.
- **Typeset an equation without evaluating it.** [Equations](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/components/equations.md) render the LaTeX you supply.
- **Send the same component as a page or as one slide.** [Documents](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/components/documents.md) write HTML. [Slides](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/components/slides.md) write one 16:9 slide from that component.
- **Switch the page between paper and ink.** [Themes](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/components/themes.md) keep the words and change the surface.
- **Keep a long deck in one file.** [Built for big jobs](https://github.com/AdrianAntico/TextEngine/blob/main/docs-site/docs/guides/scale.md) records how long a 400-slide deck took on the machine that ran the harness, and how large the file was.

## A note in 30 seconds

```r
library(TextEngine)

note <- Text(
  Heading("Field note"),
  Paragraph("Eighteen boats were at the desk."),
  title = "Field note"
)
Export(note, "field-note.html")
```

```python
import textengine as te
from pathlib import Path

def render(folder):
    folder = Path(folder)
    note = te.Text(
        te.Heading("Field note"),
        te.Paragraph("Eighteen boats were at the desk."),
        title="Field note",
    )
    dest = folder / "field-note.html"
    te.Export(note, dest)
    return [dest]

if __name__ == "__main__":
    render(Path("."))
```

Open `field-note.html`.

## Built for big jobs

A 400-slide deck took 3.07 seconds. The file was 0.97 MB.

[Every trial](https://github.com/AdrianAntico/TextEngine/blob/main/dev/tools/deck-results.json)

## Pictures

![Launch picture hero](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/hero.png)
![Launch picture themes](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/themes.png)
![Launch picture annual](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/annual.png)
![Launch picture ratio](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ratio.png)
![Launch picture witness](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/witness.png)
![Launch picture protocol](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/protocol.png)
![Launch picture findings](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/findings.png)
![Launch picture scope](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/scope.png)
![Launch picture ink](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/ink.png)
![Launch picture provenance](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/provenance.png)
![Launch picture handover](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/handover.png)
![Launch picture example](https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/example.png)

[TextEngine on GitHub](https://github.com/AdrianAntico/TextEngine/blob/main) · [Apache License 2.0](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE)
