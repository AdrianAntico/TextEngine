"""Write the GitHub README and the PyPI page from the docs sources."""
from __future__ import annotations

import sys
from pathlib import Path

from generate import EXAMPLES, scale_facts

ROOT = Path(__file__).resolve().parents[1]
SITE = Path(__file__).resolve().parent
PICTURES = (
    "hero", "themes", "annual", "ratio", "witness", "protocol",
    "findings", "scope", "ink", "provenance", "handover", "example",
)


def why(prefix):
    text = (SITE / "why.md").read_text(encoding="utf-8").strip()
    for folder in ("reference/", "components/", "guides/"):
        text = text.replace("](" + folder, "](" + prefix + folder)
    return text


def scale_line():
    _data, rows = scale_facts()
    slides, seconds, size = next(row for row in rows if row[0] == 400)
    return (
        f"A {slides}-slide deck took {seconds:.2f} seconds. "
        f"The file was {size / 1_000_000:.2f} MB."
    )


def gallery():
    cells = []
    row = []
    for name in PICTURES:
        row.append(
            f'<td align="center"><img src="docs/images/readme/{name}.png" width="280" alt="Launch picture {name}"></td>'
        )
        if len(row) == 3:
            cells.append("<tr>" + "".join(row) + "</tr>")
            row = []
    return "<table>\n" + "\n".join(cells) + "\n</table>"


def github():
    python = (EXAMPLES / "field-note.py").read_text(encoding="utf-8").strip()
    r = (EXAMPLES / "field-note.R").read_text(encoding="utf-8").strip()
    return f"""# TextEngine

Build the same note in R and Python. Send it as HTML, or as one slide.

[![Version 2.2.0](https://img.shields.io/badge/version-2.2.0-3776ab)](pyproject.toml)
[![Python 3.10 or newer](https://img.shields.io/badge/Python-3.10%2B-3776ab)](pyproject.toml)
[![R](https://img.shields.io/badge/R-4.5%20and%204.6-276DC3)](DESCRIPTION)
[![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)
[![Documentation](https://img.shields.io/badge/docs-R%20%7C%20Python-indigo)](docs-site/docs/index.md)

![TextEngine field note](docs-site/docs/images/field-note.png)

{why("docs-site/docs/")}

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
{r}
```

</td>
<td valign="top">

```python
{python}
```

</td>
</tr>
</table>

Open `field-note.html`. [The same program is the getting-started page](docs-site/docs/start/python.md).

## Built for big jobs

{scale_line()}

Ten slides and one hundred slides were timed on the same machine. The middle run at each size, the host, and every trial are in [deck-results.json](dev/tools/deck-results.json). [Read the note](docs-site/docs/guides/scale.md).

## Real measurements

The notes in the gallery read public files retrieved on 13 December 2026.

![Annual carbon dioxide](docs-site/docs/images/rw-co2.png)

[Sources](docs-site/real-world-gallery/SOURCES.md) · [The ten notes](docs-site/docs/gallery/real-world.md)

## Launch pictures

These twelve pictures are written by [dev/examples/readme_gallery.py](dev/examples/readme_gallery.py). Each picture is one note. TextEngine does not place them side by side.

{gallery()}

## Continue

[Documentation](docs-site/docs/index.md) · [R reference](docs-site/docs/reference/r.md) · [Python reference](docs-site/docs/reference/python.md) · [Limitations](docs-site/docs/limitations.md) · [Integration](docs/guides/INTEGRATION.md)

## License

TextEngine is available under the [Apache License, Version 2.0](LICENSE).
Bundled components retain their own licenses. See [third-party notices](THIRD_PARTY_NOTICES).
"""


def pypi():
    python = (EXAMPLES / "field-note.py").read_text(encoding="utf-8").strip()
    r = (EXAMPLES / "field-note.R").read_text(encoding="utf-8").strip()
    raw = "https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/"
    pictures = "\n".join(f"![Launch picture {name}]({raw}{name}.png)" for name in PICTURES)
    base = "https://github.com/AdrianAntico/TextEngine/blob/main/"
    return f"""# TextEngine

Build the same note in R and Python. Send it as HTML, or as one slide.

Version 2.2.0.

```sh
pip install textengine-py
```

Install as `textengine-py`, import as `textengine`.

{why(base + "docs-site/docs/")}

## A note in 30 seconds

```r
{r}
```

```python
{python}
```

Open `field-note.html`.

## Built for big jobs

{scale_line()}

[Every trial]({base}dev/tools/deck-results.json)

## Pictures

{pictures}

[TextEngine on GitHub]({base[:-1]}) · [Apache License 2.0]({base}LICENSE)
"""


def emit(check):
    planned = {
        ROOT / "README.md": github(),
        ROOT / "python" / "README.md": pypi(),
    }
    if check:
        drifted = [str(path.relative_to(ROOT)) for path, text in planned.items() if path.read_text(encoding="utf-8") != text]
        if drifted:
            raise SystemExit("README drift: " + ", ".join(drifted))
        print("README matches")
        return
    for path, text in planned.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    print("wrote README.md and python/README.md")


if __name__ == "__main__":
    emit("--check" in sys.argv)
