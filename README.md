# TextEngine

**Rich text as an independent, editable component for R, Python, and host applications.**

A character, an equation, an exact analytical value, or an expressive rich-text component.
Tiptap/ProseMirror owns editing; KaTeX typesets mathematics; lowlight highlights code.
TextEngine supplies typed content, component styling, targeted updates, and portable persistence.
ReportIntelligence owns report composition; Studio owns application authoring.

![Installed cinematic component](docs/components/cinematic.png)

[Quick start](#start-with-one-character) | [API reference](docs/api/API.md) | [Examples and gallery](#six-independent-component-studies) | [Customization](#construct---customize---inspect---edit---save---reopen) | [Integration](docs/guides/INTEGRATION.md) | [Limitations](#verification-and-meaningful-limits) | [Documentation index](docs/README.md)

## Start with one character

~~~python
from textengine import Text, Render, Export

component = Text("A")
Render(component)  # notebook HTML, or explicitly embed .html into a trusted host template
Export(component, "character.html")
~~~

~~~r
library(TextEngine)

component <- Text("A")
Render(component)  # htmltools HTML for a host UI
Export(component, "character.html")
~~~

Install R with `R CMD INSTALL .` (jsonlite and htmltools), or Python with `python -m pip install .`.
Both packages bundle runtime, KaTeX fonts, and highlighting; consumers do not run npm.

## Six independent component studies

Each screenshot comes from an installed package. Run [Python](examples/components.py) or
[R](examples/components.R) with an output directory, then open its six editable HTML files.

| Study | Experience |
|---|---|
| [Editorial](#editorial) | Typography, scoped citations, source and units |
| [Scientific](#scientific) | Equation properties and keyboard-operable explanation |
| [Dynamic](#dynamic) | Exact metric, supplied uncertainty, isolated update |
| [Editing](#editing) | Native selection, formatting state, history, Unicode |
| [Cinematic](#cinematic) | Controlled animation and responsive typography |
| [Technical](#technical) | Code, mathematical notation, and precise annotations |

<a id="editorial"></a>
<details>
<summary>Editorial - hierarchy, rich spans, and scoped citations</summary>

![Installed editorial component](docs/components/editorial.png)

Use `TypographyParams` and `StyleParams` for family, weight, size, leading, alignment, direction,
spacing, indentation, relative offsets, borders, backgrounds, gradients, and shadows.
`FontAxisParams(tag, value)` supplies OpenType variation settings for a caller-provided variable
font. No font download or font service is implied.
</details>

<a id="scientific"></a>
<details>
<summary>Scientific - click-to-edit equation and expandable scope</summary>

![Installed scientific component](docs/components/equation.png)

Click an inline or block equation, or focus it and press Enter, to expose its LaTeX property. Leave the edited field to
commit a native transaction (Ctrl/Cmd+Enter also commits). Activate the disclosure with mouse, Enter, or Space.
KaTeX typesets supplied notation; it does not calculate atmospheric concentration.
</details>

<a id="dynamic"></a>
<details>
<summary>Dynamic - exact supplied observations, units, and uncertainty</summary>

![Installed analytical component](docs/components/dynamic.png)

The NOAA annual record supplies **419.35 ppm / uncertainty 0.10 ppm for 2023** and
**422.79 ppm / uncertainty 0.09 ppm for 2024**. These are frozen from the
[NOAA GML annual file](https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt),
revision 9 October 2026. Uncertainty is not relabelled as a confidence interval.
Values remain decimal strings. No trend, scientific estimate, or business narrative is generated.
</details>

<a id="editing"></a>
<details>
<summary>Editing - native selection, formatting state, and history</summary>

![Installed editable component](docs/components/editable.png)

Enable `EditorParams(editable=True, toolbar=True, inspector=True)` in Python; use `TRUE` in R.
The toolbar reflects native selected marks and available undo/redo history. Paste and shortcuts
use the native editor. Read-only prevents direct typing while still allowing host-directed Update.
</details>

<a id="cinematic"></a>
<details>
<summary>Cinematic - useful animation, pause/replay, and reduced motion</summary>

![Installed cinematic component](docs/components/cinematic.png)

`AnimationParams(enabled=True, effect="rise", duration=900)` supports fade, rise, and reveal.
Duration/delay are milliseconds. The handle provides play, pause, and stop. Reduced-motion
preference always disables movement. Animation never changes text or scientific values.
</details>

<a id="technical"></a>
<details>
<summary>Technical - highlighted code, mathematics, and annotations</summary>

![Installed technical component](docs/components/technical.png)

Code is displayed, never executed. `1.0000000000000002` and `-0` stay literal supplied text.
Use labelled references/footnotes, safe links, raster media, and Unicode icons without adding
chart, table, report, or page-layout responsibilities.
</details>

## Construct - customize - inspect - edit - save - reopen

<details open>
<summary>Python - an exact observation and targeted update</summary>

~~~python
from textengine import (
    Text, Paragraph, Metric, StyleParams, Update, Inspect, Save, Open, Export,
)

component = Text(
    Metric(
        label="2023 / NOAA GML",
        value="419.35",
        unit="ppm",
        uncertainty="Supplied uncertainty: 0.10 ppm",
        source="https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt",
        id="observation",
    ),
    Paragraph(
        "Supplied annual observations; no estimation.",
        id="scope",
    ),
    StyleParams=StyleParams(
        padding=24,
        border_width=1,
        border_color="#dce5e9",
        radius=12,
    ),
)
updated = Update(
    component,
    target="observation",
    content=Metric(
        label="2024 / NOAA GML",
        value="422.79",
        unit="ppm",
        uncertainty="Supplied uncertainty: 0.09 ppm",
        source="https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt",
    ),
)
print(Inspect(updated)["nodes"])
Save(updated, "observation.json")
Export(Open("observation.json"), "observation.html")
~~~
</details>

<details>
<summary>R - the equivalent observation, update, and delivery</summary>

~~~r
library(TextEngine)

component <- Text(
  Metric(
    label = "2023 / NOAA GML",
    value = "419.35",
    unit = "ppm",
    uncertainty = "Supplied uncertainty: 0.10 ppm",
    source = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt",
    id = "observation"
  ),
  Paragraph(
    "Supplied annual observations; no estimation.",
    id = "scope"
  ),
  StyleParams = StyleParams(
    padding = 24,
    border_width = 1,
    border_color = "#dce5e9",
    radius = 12
  )
)
updated <- Update(
  component,
  target = "observation",
  content = Metric(
    label = "2024 / NOAA GML",
    value = "422.79",
    unit = "ppm",
    uncertainty = "Supplied uncertainty: 0.09 ppm",
    source = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"
  )
)
print(Inspect(updated)$nodes)
Save(updated, "observation.json")
Export(Open("observation.json"), "observation.html")
~~~
</details>

## Shared host assets

~~~python
from textengine import Assets, Render, Text

host_assets = str(Assets())  # complete runtime and fonts, once per host
first = str(Render(Text("First"), assets=False))
second = str(Render(Text("Second"), assets=False))
# AssetParams(fonts="document", formats="woff2") keeps only the fonts that component uses.
# Await TextEngineRuntime.whenReady(root, {acceptsInput: true}), then handle.focus(), before typing.
~~~

~~~r
library(TextEngine)

host_assets <- Assets()
first <- Render(Text("First"), assets = FALSE)
second <- Render(Text("Second"), assets = FALSE)
# Pass these trusted HTML values to your host UI.
~~~

## Discover and integrate

Agents can use [task discovery, targeted editing and optional MCP](docs/guides/AGENTS.md),
with a [concise skill](skills/textengine/SKILL.md) and [generated agent API reference](docs/api/AGENT-API.md).
The optional server calls the existing package and uses native saved files; it does not control an unrelated live browser.


`Discover()` returns actual explicit signatures; `Discover("TypographyParams")` narrows discovery.
Python docstrings and R help expose the same operations.
[API](docs/api/API.md) - [Coverage](docs/api/API-COVERAGE.md) - [Integration guide](docs/guides/INTEGRATION.md) - [Architecture](docs/guides/ARCHITECTURE.md) - [Foundation decision](docs/history/FOUNDATION.md).

Update returns an isolated retained value. Replace/before/after/remove/move use stable node IDs;
replacement preserves its target ID. Configuration-only calls such as
`Update(component, ThemeParams=ThemeParams(mode="ink"))` replace that entire named configuration.
Unknown fields, invalid structures, unsupported languages, unsafe URLs, and numeric metric
values refuse before delivery.

Each browser `[data-te-mount]` element exposes its own `.textEngine` handle:
Inspect, Update, Open, Save, Export, Theme, Animation, Destroy, and the native `.editor`.
`Update(null, {ThemeParams: ...})` takes a complete configuration from a validated component;
this is a host runtime interface, not the primary R/Python construction API.
`textengine:change` events identify content revisions without storing executable callbacks.

Multiple components (including repeated authored IDs) have independent editors and scoped DOM IDs.
Mounting does not set the host page title, install a page shell, or create a component registry.
Render returns an embeddable fragment; Export supplies a minimal standalone carrier for ONE
fragment. Browser Save captures current edits. Host Inspect reads retained host state, not an
unrelated browser. Pass decoded browser readback to `Open(state)` to validate and restore it.

## Verification and meaningful limits

Focused checks cover scientific decimal strings, isolation, identity, strict structure, security,
equivalent R/Python content, responsive appearance, native editing, and persistence.
[Chrome driver](tools/component_acceptance.py) - [Contributing](CONTRIBUTING.md).

- Custom fonts must be installed or explicitly supplied by the host.
- R/Python values do not automatically synchronize with an independently open browser.
- Clipboard requires a focused browser tab, permission, and a secure context (localhost qualifies).
- Render is self-contained by default. Load `Assets()` once and use `Render(component, assets=False)` (R: `FALSE`) to share the runtime and fonts. `AssetParams(fonts="document", formats="woff2")` embeds only the mathematics fonts that component uses.
- `Export(component, "note.pptx")` or `Export(..., format="pptx")` writes one editable 16:9 slide after `pip install textengine[slides]`. `.html` is unchanged. Metric values are copied as text. LibreOffice can open the file; that is not Microsoft PowerPoint acceptance.
- Await `TextEngineRuntime.whenReady(element, {acceptsInput: true})` and call `focus()` before the host sends keystrokes.
- Hosts must integrate trusted runtime assets with their normal CSP. Arbitrary HTML/JavaScript
  is not a content type. Linked HTTPS images remain network-dependent.
- Version 3 is the current persistence contract; obsolete private version 1/2 files refuse.
- Verification uses Windows R 4.5.2, Python 3.12, and Chrome. Cross-platform and assistive
  technology certification are not claimed.

See [final closure evidence](docs/qualification/FINAL-CLOSURE.md), [asset and readiness measurements](docs/qualification/ASSET-READINESS.md), and [earlier qualification](docs/qualification/QUALIFICATION.md) for the supported boundaries and dimension-by-dimension engineering assessment. This is not independent certification.
