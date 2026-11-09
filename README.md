# TextEngine

**Source-bound analytical text. Real editing. Portable documents.**

TextEngine turns typed R/Python content into a polished, editable document.
Tiptap/ProseMirror owns editing, KaTeX typesets supplied equations, and lowlight
highlights code. TextEngine owns the common content contract, scientific
presentation, typed configuration, persistence and package interfaces.

![Installed TextEngine analytical document](docs/atmosphere-desktop.png)

## Start small

Install R with **R CMD INSTALL .** (requires jsonlite).
Install Python with **python -m pip install .**.
No JavaScript build is required to consume either package: the pinned runtime
and fonts are bundled.

<details open>
<summary>Python: construct, customize, save and export</summary>

~~~python
from textengine import (
    Text, Heading, Paragraph, Metric, ThemeParams,
    Update, Inspect, Save, Open, Export,
)

document = Text(
    Heading(
        "Atmosphere / 2024",
        level=1,
        id="headline",
    ),
    Metric(
        label="Global atmospheric carbon dioxide",
        value="422.80",
        unit="ppm",
        uncertainty="±0.10 ppm, as published; coverage not inferred.",
        source="NOAA GML, Annual Greenhouse Gas Index, 2024.",
        id="co2",
    ),
    Paragraph(
        "Keep the observation, source and scope together.",
        id="scope",
    ),
    title="Atmosphere / field note",
    ThemeParams=ThemeParams(
        mode="paper",
        accent="#087e8b",
    ),
)
changed = Update(
    document,
    target="scope",
    content=Paragraph("An edited explanation; the observation is unchanged."),
)
Save(changed, "field-note.json")
reopened = Open("field-note.json")
Export(reopened, "field-note.html")
print(Inspect(reopened)["nodes"])
~~~

</details>

<details>
<summary>R: the same document and lifecycle</summary>

~~~r
library(TextEngine)

document <- Text(
  Heading(
    "Atmosphere / 2024",
    level = 1L,
    id = "headline"
  ),
  Metric(
    label = "Global atmospheric carbon dioxide",
    value = "422.80",
    unit = "ppm",
    uncertainty = "\u00b10.10 ppm, as published; coverage not inferred.",
    source = "NOAA GML, Annual Greenhouse Gas Index, 2024.",
    id = "co2"
  ),
  Paragraph(
    "Keep the observation, source and scope together.",
    id = "scope"
  ),
  title = "Atmosphere / field note",
  ThemeParams = ThemeParams(
    mode = "paper",
    accent = "#087e8b"
  )
)
changed <- Update(
  document,
  target = "scope",
  content = Paragraph("An edited explanation; the observation is unchanged.")
)
Save(changed, "field-note.json")
reopened <- Open("field-note.json")
Export(reopened, "field-note.html")
print(Inspect(reopened)$nodes)
~~~

</details>

The [NOAA source](https://gml.noaa.gov/aggi/aggi.html) reports **422.80 ± 0.10 ppm**
for the 2024 marine boundary layer. These examples present that published
observation; they do not estimate concentration or infer a confidence level.

## Content and configuration

| Task | Public operations |
|---|---|
| Prose and structure | Text, Heading, Paragraph, Span, List, Quote |
| Scientific presentation | Metric, Equation, Code |
| Attribution | Link, Citation, Reference, Footnote |
| Interactive content | Disclosure, Placeholder, Image |
| Appearance | StyleParams, TypographyParams, ThemeParams |
| Editing surface | EditorParams |
| Structured operations | Update, Inspect, Discover |
| Portable lifecycle | Save, Open, Export |

Configuration arguments and constructors have identical names:
**TypographyParams=TypographyParams(...)**, for example. Unknown named arguments
are refused. There is no raw HTML or executable-JavaScript content constructor.

Paragraph/Heading accept text or inline nodes. Python uses a sequence; R uses
list(...). Quote and Disclosure contain typed blocks. List items can be strings
or sequences of blocks. Explicit IDs let agents address stable content; omitted
IDs are generated. Inline text is edited within its parent.

<details>
<summary>Rich spans, equations, references and expandable methods</summary>

~~~python
from textengine import *

document = Text(
    Heading(
        "Methods",
        level=1,
        id="heading",
    ),
    Paragraph(
        [
            Span("Supplied values ", bold=True),
            Span("retain their meaning.", italic=True),
            Citation("source", "[1]"),
        ],
        id="intro",
    ),
    Equation(
        r"c = \frac{n_{\mathrm{CO_2}}}{n_{\mathrm{dry\ air}}}\,10^6",
        id="equation",
    ),
    Disclosure(
        summary="Inspect the supplied observation",
        content=[
            Code('value = "422.80"', language="python", id="code"),
            Paragraph("No estimation is performed.", id="method"),
        ],
        open=False,
        id="methods",
    ),
    Reference(
        label="[1] NOAA",
        content="Annual Greenhouse Gas Index, 2024 observations.",
        href="https://gml.noaa.gov/aggi/aggi.html",
        id="source",
    ),
    TypographyParams=TypographyParams(
        font_family="serif",
        max_width=860,
    ),
    EditorParams=EditorParams(
        editable=True,
        toolbar=True,
        navigation=True,
    ),
)
Export(document, "methods.html")
~~~

The complete [R example](examples/atmosphere.R) and
[Python example](examples/atmosphere.py) demonstrate the same source, exact
measurement, mathematics, references, embedded raster media and placeholder.

</details>

<details>
<summary>Targeted editing, insertion, deletion and rearrangement</summary>

Update(document, target, content, action, before) returns an isolated document.
Actions: **replace, before, after, remove, move**. Replacement retains the target
identity. Move takes a destination before identity; moving into a descendant is
refused.

In exported documents, **window.TextEngine.Update(...)** applies operations
through native ProseMirror transactions, preserving the editor instance.
**window.TextEngine.Inspect()** reads current browser state. Host-language
Inspect reads retained R/Python state; it does not capture an independent browser.

~~~python
document = Update(
    document,
    target="intro",
    content=Paragraph("Additional supplied context.", id="extra"),
    action="after",
)
document = Update(
    document,
    target="extra",
    action="move",
    before="methods",
)
~~~

Duplicate identities, unresolved citations, malformed children, unsafe URLs and
invalid configuration are refused before programmatic application. Removing a
referenced block requires first changing its citations. Native text editing
remains owned by Tiptap; Save validates the resulting complete document.

</details>

## Use the editor

Select text and use **Bold, Italic, Underline, Heading, List or Quote**. Native
keyboard shortcuts, selection and undo/redo are available. Use **Insert
paragraph, Move up or Delete block** for structural editing. Select a structured
block to edit its named fields in the inspector. Expand methods, follow the
outline and inspect references.

**Save** downloads current browser JSON. **Reopen** imports JSON into the same
editor instance and starts fresh undo history. **Export HTML** downloads current
state as a standalone editable document. Browser edits do not automatically
write back to an R/Python process.

**Theme** switches paper/ink. Omit accent for mode-appropriate defaults; an explicit accent remains caller-owned. Typography and style are supplied through typed
host configuration. **StyleParams(show=False)** is explicit caller-controlled
visibility, not executable conditional logic.

## Discover and automate

Use **Discover()**, **Discover("Update")**, IDE completion, Python help or R help.
[API reference](docs/API.md) ? [Architecture](docs/ARCHITECTURE.md).

~~~sh
python -m textengine discover --operation Update
python -m textengine inspect field-note.json
python -m textengine export field-note.json field-note.html
python -m textengine update field-note.json changed.json --target scope --content paragraph.json
~~~

The replacement JSON is a typed node; R/Python constructors remain the primary
authoring interface. CLI errors produce structured refusals and nonzero exit.
A resident server and MCP interface are not implemented in this version.

## Scientific integrity and boundaries

- Metrics require **decimal strings**, preserving trailing zeros, signed zero,
  long decimals and exponents. Units and uncertainty are supplied text.
- KaTeX typesets LaTeX; it does not validate scientific claims or calculate.
- Citation/footnote labels and targets are caller-defined. No automatic
  bibliography retrieval, numbering or renumbering is provided.
- Raster data URIs are embedded. HTTPS-linked images require their original
  network resource. HTML/SVG data documents and executable URLs are refused.
  Fonts/runtime require no CDN.
- Placeholders do not embed PlotEngine, TableEngine or ReportIntelligence.
  There is no competing report-composition authority.
- No collaboration backend, tracked changes, Word conversion, PDF-layout
  engine, upload service or cross-process live R/Shiny/Python session.
- Browser JSON parsing follows normal JavaScript duplicate-key semantics;
  host-language persistence validates duplicate object keys.
- Tested on Windows, R 4.5.2, Python 3.12 and Chrome with reused dependencies.
  No cross-platform, accessibility-conformance or production certification.

[Phone view](docs/atmosphere-phone.png) / [Ink view](docs/atmosphere-ink.png)

## Foundation and reproducibility

[Foundation decision](docs/FOUNDATION.md). Pinned dependencies are recorded in
package-lock.json. Build with **npm ci**, then **npm run build**. Third-party
notices ship in both packages. No paid editor service is required.

Create the maintained example outputs with **python examples/atmosphere.py OUTPUT** and **Rscript examples/atmosphere.R OUTPUT**. Serve OUTPUT on loopback with **python -m http.server 54382 --bind 127.0.0.1 --directory OUTPUT**, then run the browser driver in another terminal.

Focused checks:
**python -m pytest tests/test_contract.py**,
**Rscript tests/r_contract.R OUTPUT_DIRECTORY**,
**python tools/browser_acceptance.py EVIDENCE_DIRECTORY**.

The browser driver uses Playwright CLI and real Chrome. Build products,
installations and full evidence remain outside the source checkout.
