# TextEngine

Build the same note in R and Python. Send it as HTML, or as one slide.

[![Version 2.2.0](https://img.shields.io/badge/version-2.2.0-3776ab)](pyproject.toml)
[![Python 3.10 or newer](https://img.shields.io/badge/Python-3.10%2B-3776ab)](pyproject.toml)
[![R](https://img.shields.io/badge/R-4.5%20and%204.6-276DC3)](DESCRIPTION)
[![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)
[![Documentation](https://img.shields.io/badge/docs-R%20%7C%20Python-indigo)](docs-site/docs/index.md)

![TextEngine field note](docs-site/docs/images/field-note.png)

Choose TextEngine when the same note has to be built in R and Python, the numbers have to stay the ones you typed, and the file you send is a page or a slide.

- **Use the same block names in R and Python.** The [R reference](docs-site/docs/reference/r.md) and the [Python reference](docs-site/docs/reference/python.md) list one signature per block.
- **Print a supplied figure as itself.** The [metrics](docs-site/docs/components/metrics.md) page places the NOAA annual mean and the uncertainty from that file on the page. TextEngine does not calculate either one.
- **Typeset an equation without evaluating it.** [Equations](docs-site/docs/components/equations.md) render the LaTeX you supply.
- **Send the same component as a page or as one slide.** [Documents](docs-site/docs/components/documents.md) write HTML. [Slides](docs-site/docs/components/slides.md) write one 16:9 slide from that component.
- **Switch the page between paper and ink.** [Themes](docs-site/docs/components/themes.md) keep the words and change the surface.
- **Keep a long deck in one file.** [Built for big jobs](docs-site/docs/guides/scale.md) records how long a 400-slide deck took on the machine that ran the harness, and how large the file was.

## Install

**Python 3.10 or newer.** Install as `textengine-py`, import as `textengine`. Version 2.2.0.

```sh
pip install textengine-py
```

The slides extra is `pip install textengine-py[slides]`. From a checkout, use `python -m pip install ".[slides]"`.

**R.** Install this repository. Set `TEXTENGINE_PYTHON` to the interpreter that has the slides extra.

## A note in 30 seconds

<table>
<tr><th>R</th><th>Python</th></tr>
<tr>
<td valign="top">

```r
library(TextEngine)

note <- Text(
  Heading("Field note"),
  Paragraph("Eighteen boats were at the desk."),
  title = "Field note"
)
Export(note, "field-note.html")
```

</td>
<td valign="top">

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

</td>
</tr>
</table>

Open `field-note.html`. [The same program is the getting-started page](docs-site/docs/start/python.md).

## Built for big jobs

A 400-slide deck took 3.07 seconds. The file was 0.97 MB.

Ten slides and one hundred slides were timed on the same machine. The middle run at each size, the host, and every trial are in [deck-results.json](dev/tools/deck-results.json). [Read the note](docs-site/docs/guides/scale.md).

## Real measurements

The notes in the gallery read public files retrieved on 13 December 2026.

![Annual carbon dioxide](docs-site/docs/images/rw-co2.png)

[Sources](docs-site/real-world-gallery/SOURCES.md) · [The ten notes](docs-site/docs/gallery/real-world.md)

## Launch pictures

These twelve pictures are written by [dev/examples/readme_gallery.py](dev/examples/readme_gallery.py). Each picture is one note. TextEngine does not place them side by side.

<table>
<tr><td align="center"><img src="docs/images/readme/hero.png" width="280" alt="Launch picture hero"></td><td align="center"><img src="docs/images/readme/themes.png" width="280" alt="Launch picture themes"></td><td align="center"><img src="docs/images/readme/annual.png" width="280" alt="Launch picture annual"></td></tr>
<tr><td align="center"><img src="docs/images/readme/ratio.png" width="280" alt="Launch picture ratio"></td><td align="center"><img src="docs/images/readme/witness.png" width="280" alt="Launch picture witness"></td><td align="center"><img src="docs/images/readme/protocol.png" width="280" alt="Launch picture protocol"></td></tr>
<tr><td align="center"><img src="docs/images/readme/findings.png" width="280" alt="Launch picture findings"></td><td align="center"><img src="docs/images/readme/scope.png" width="280" alt="Launch picture scope"></td><td align="center"><img src="docs/images/readme/ink.png" width="280" alt="Launch picture ink"></td></tr>
<tr><td align="center"><img src="docs/images/readme/provenance.png" width="280" alt="Launch picture provenance"></td><td align="center"><img src="docs/images/readme/handover.png" width="280" alt="Launch picture handover"></td><td align="center"><img src="docs/images/readme/example.png" width="280" alt="Launch picture example"></td></tr>
</table>

## Continue

[Documentation](docs-site/docs/index.md) · [R reference](docs-site/docs/reference/r.md) · [Python reference](docs-site/docs/reference/python.md) · [Limitations](docs-site/docs/limitations.md) · [Integration](docs/guides/INTEGRATION.md)

## License

TextEngine is available under the [Apache License, Version 2.0](LICENSE).
Bundled components retain their own licenses. See [third-party notices](THIRD_PARTY_NOTICES).
