"""Write the GitHub README and the PyPI page from the docs sources."""
from __future__ import annotations

import sys
from pathlib import Path

from generate import EXAMPLES, scale_facts

ROOT = Path(__file__).resolve().parents[1]
SITE = Path(__file__).resolve().parent
GALLERY_PY = ROOT / "dev" / "examples" / "readme_gallery.py"
BRIEFING = (
    "docs-site/docs/images/rw-briefing.png",
    "2025 briefing with 425.63 ppm from NOAA GML, 1.19 degrees Celsius from NASA GISTEMP, and a 4.0 percent unemployment rate on 2026-11-01",
    "425.63 ppm for 2025, uncertainty 0.05 ppm, NOAA GML. 1.19 degrees Celsius for 2025, NASA GISTEMP. 4.0 percent unemployment on 2026-11-01, Bureau of Labor Statistics.",
)
SLIDE = (
    "docs-site/docs/images/slides.png",
    "The 2025 global mean, 425.63 ppm, on the page that also writes the slide",
    "The 2025 global mean, 425.63 ppm, on the page. The same program writes slides.pptx.",
)
CODE = (
    "docs-site/docs/images/code.png",
    "A Python block and an R block, each highlighted for its language",
    "Python and R, highlighted on the page. The same program writes code.pptx.",
)
TILES = (
    ("annual", "2024 and 2023 annual means with the NOAA source line", "Two years, each with its uncertainty.", "annual"),
    ("themes", "The 2023 mean on the paper surface and on the ink surface", "Paper and ink, same words.", "themes-shot"),
    ("ratio", "The mole-fraction equation typeset on the page", "The equation, set in place.", "ratio"),
    ("hero", "Three notes from the 2024 annual mean: the figure, the record, and the witness", "Three notes from the same annual mean: the figure, the record, and the witness.", "hero-shot"),
    ("provenance", "419.35 ppm with the NOAA source under the metric", "The figure keeps its source.", "provenance"),
    ("ink", "The 2023 mean on the dark ink surface", "The same mean, on ink.", "ink"),
    ("witness", "Signed zero and the 17-digit witness printed as typed", "Signed zero and the 17-digit witness.", "witness"),
    ("protocol", "The 2024 record shown as a code block", "The record, shown as source.", "protocol"),
    ("findings", "A numbered list of three checks for the next reader", "Three checks for the next reader.", "findings"),
    ("handover", "The 2024 mean and the checks before you forward the note", "What to check before you forward it.", "handover"),
    ("scope", "The typeset mole fraction with the sentence beside it", "The ratio, with your sentence.", "scope"),
    ("example", "Signed zero, the 17-digit witness, and the 2024 mean", "A short note beside the briefing.", "example"),
)
LEAD = {"annual", "themes", "ratio"}


def why(prefix):
    text = (SITE / "why.md").read_text(encoding="utf-8").strip()
    for folder in ("reference/", "components/", "guides/", "gallery/", "themes/"):
        text = text.replace("](" + folder, "](" + prefix + folder)
    return text


def scale_line():
    _data, rows = scale_facts()
    slides, seconds, size = next(row for row in rows if row[0] == 400)
    return (
        f"A {slides}-slide deck took {seconds:.2f} seconds. "
        f"The file was {size / 1_000_000:.2f} MB."
    )


def line_of(label):
    marker = f"# tile: {label}"
    for number, line in enumerate(GALLERY_PY.read_text(encoding="utf-8").splitlines(), 1):
        if line.strip() == marker:
            return number
    raise SystemExit(f"missing tile marker {label}")


def script_for(label, blob):
    line = line_of(label)
    if blob:
        return f"https://github.com/AdrianAntico/TextEngine/blob/main/dev/examples/readme_gallery.py#L{line}"
    return f"dev/examples/readme_gallery.py#L{line}"


def tile(name, alt, caption, src, href):
    return (
        '<td align="center">'
        f'<img src="{src}{name}.png" width="280" alt="{alt}">'
        f"<br>{caption}<br>"
        f'<a href="{href}">Script</a>'
        "</td>"
    )


def gallery(src, blob):
    blocks = []
    row = []
    rows = []
    for name, alt, caption, label in TILES:
        href = script_for(label, blob)
        if name in LEAD:
            if row:
                rows.append("<tr>" + "".join(row) + "</tr>")
                row = []
            blocks.append(f"![{alt}]({src}{name}.png)\n\n{caption} [Script]({href})")
            continue
        row.append(tile(name, alt, caption, src, href))
        if len(row) == 3:
            rows.append("<tr>" + "".join(row) + "</tr>")
            row = []
    if row:
        rows.append("<tr>" + "".join(row) + "</tr>")
    if rows:
        blocks.append("<table>\n" + "\n".join(rows) + "\n</table>")
    return "\n\n".join(blocks)


def fill(template, **values):
    text = template
    for key, value in values.items():
        text = text.replace("@@" + key + "@@", value)
    return text


def github():
    python = (EXAMPLES / "rw-briefing.py").read_text(encoding="utf-8").strip()
    r = (EXAMPLES / "rw-briefing.R").read_text(encoding="utf-8").strip()
    image, alt, caption = BRIEFING
    slide_image, slide_alt, slide_caption = SLIDE
    return fill(
        """# [![TextEngine — Rich text and math for R and Python](docs/images/readme/banner.png)](https://adrianantico.github.io/TextEngine/)

Write the page or the slide in R and in Python, and send the file.

[![PyPI](https://img.shields.io/pypi/v/textengine-py)](https://pypi.org/project/textengine-py/)
[![Python 3.10 or newer](https://img.shields.io/badge/Python-3.10%2B-3776ab)](https://pypi.org/project/textengine-py/)
[![R](https://img.shields.io/badge/R-4.5%20and%204.6-276DC3)](https://github.com/AdrianAntico/TextEngine/blob/main/DESCRIPTION)
[![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue)](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE)
[![Documentation](https://img.shields.io/badge/docs-site-indigo)](https://adrianantico.github.io/TextEngine/)

![@@ALT@@](@@IMAGE@@)

@@CAPTION@@ [Python](docs-site/examples/rw-briefing.py) · [R](docs-site/examples/rw-briefing.R)

@@WHY@@

## Install

**Python 3.10 or newer.** Install as `textengine-py`, import as `textengine`. Version 2.2.0.

```sh
pip install textengine-py
```

The slides extra is `pip install textengine-py[slides]`. From a checkout, use `python -m pip install ".[slides]"`.

**R 4.5 or 4.6.**

```r
remotes::install_github("AdrianAntico/TextEngine")
```

Slide export from R uses the Python package. Point `TEXTENGINE_PYTHON` at the interpreter that has the slides extra.

```r
Sys.setenv(TEXTENGINE_PYTHON = "path/to/python")
```

## The briefing

<table>
<tr><th>R</th><th>Python</th></tr>
<tr>
<td valign="top">

```r
@@R@@
```

</td>
<td valign="top">

```python
@@PYTHON@@
```

</td>
</tr>
</table>

Open `rw-briefing.html`. [The same program is the getting-started page](docs-site/docs/start/python.md).

## Built for big jobs

@@SCALE@@

Ten slides and one hundred slides were timed on the same machine. The middle run at each size, the host, and every trial are in [deck-results.json](dev/tools/deck-results.json). [Read the note](docs-site/docs/guides/scale.md).

## Real measurements

The briefing reads public files retrieved on 13 December 2026. [Sources](docs-site/real-world-gallery/SOURCES.md) · [The ten notes](docs-site/docs/gallery/real-world.md)

## Gallery

![@@CODE_ALT@@](@@CODE@@)

@@CODE_CAPTION@@ [Python](docs-site/examples/code.py) · [R](docs-site/examples/code.R)

![@@SLIDE_ALT@@](@@SLIDE@@)

@@SLIDE_CAPTION@@ [Python](docs-site/examples/slides.py) · [R](docs-site/examples/slides.R)

@@GALLERY@@

## Continue

[Documentation](https://adrianantico.github.io/TextEngine/) · [R reference](docs-site/docs/reference/r.md) · [Python reference](docs-site/docs/reference/python.md) · [Limitations](docs-site/docs/limitations.md) · [Integration](docs/guides/INTEGRATION.md)

## License

TextEngine is available under the [Apache License, Version 2.0](https://github.com/AdrianAntico/TextEngine/blob/main/LICENSE).
Bundled components retain their own licenses. See [third-party notices](THIRD_PARTY_NOTICES).
""",
        ALT=alt,
        IMAGE=image,
        CAPTION=caption,
        WHY=why("docs-site/docs/"),
        R=r,
        PYTHON=python,
        SCALE=scale_line(),
        SLIDE_ALT=slide_alt,
        SLIDE=slide_image,
        SLIDE_CAPTION=slide_caption,
        CODE_ALT=CODE[1],
        CODE=CODE[0],
        CODE_CAPTION=CODE[2],
        GALLERY=gallery("docs/images/readme/", False),
    )


def pypi():
    python = (EXAMPLES / "rw-briefing.py").read_text(encoding="utf-8").strip()
    r = (EXAMPLES / "rw-briefing.R").read_text(encoding="utf-8").strip()
    raw = "https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/"
    _image, alt, caption = BRIEFING
    slide_image, slide_alt, slide_caption = SLIDE
    pictures = "\n\n".join(
        f"![{item_alt}]({raw}docs/images/readme/{name}.png)\n\n{item_caption} [Script]({script_for(label, True)})"
        for name, item_alt, item_caption, label in TILES
    )
    base = "https://github.com/AdrianAntico/TextEngine/blob/main/"
    return fill(
        """# TextEngine

Write the page or the slide in R and in Python, and send the file.

Version 2.2.0.

![@@ALT@@](@@RAW@@docs-site/docs/images/rw-briefing.png)

@@CAPTION@@ [Python](@@BASE@@docs-site/examples/rw-briefing.py) · [R](@@BASE@@docs-site/examples/rw-briefing.R)

```sh
pip install textengine-py
```

The slides extra is `pip install textengine-py[slides]`. Install as `textengine-py`, import as `textengine`. Python 3.10 or newer.

```r
remotes::install_github("AdrianAntico/TextEngine")
```

Slide export from R uses the Python package.

```r
Sys.setenv(TEXTENGINE_PYTHON = "path/to/python")
```

@@WHY@@

## The briefing

```r
@@R@@
```

```python
@@PYTHON@@
```

Open `rw-briefing.html`.

## Built for big jobs

@@SCALE@@

[Every trial](@@BASE@@dev/tools/deck-results.json)

## Gallery

![@@CODE_ALT@@](@@RAW@@@@CODE@@)

@@CODE_CAPTION@@ [Python](@@BASE@@docs-site/examples/code.py) · [R](@@BASE@@docs-site/examples/code.R)

![@@SLIDE_ALT@@](@@RAW@@@@SLIDE@@)

@@SLIDE_CAPTION@@ [Python](@@BASE@@docs-site/examples/slides.py) · [R](@@BASE@@docs-site/examples/slides.R)

@@PICTURES@@

[TextEngine on GitHub](@@REPO@@) · [Apache License 2.0](@@BASE@@LICENSE)
""",
        ALT=alt,
        RAW=raw,
        CAPTION=caption,
        BASE=base,
        WHY=why(base + "docs-site/docs/"),
        R=r,
        PYTHON=python,
        SCALE=scale_line(),
        SLIDE_ALT=slide_alt,
        SLIDE=slide_image,
        SLIDE_CAPTION=slide_caption,
        CODE_ALT=CODE[1],
        CODE=CODE[0],
        CODE_CAPTION=CODE[2],
        PICTURES=pictures,
        REPO=base[:-1],
    )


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
