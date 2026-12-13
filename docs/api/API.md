# Public component API

Generated from the installed Python package. R exposes matching named operations; use Discover() and explicit R help.

## Text

~~~python
Text(*content, title='Text component', id=None, TypographyParams=None, EditorParams=None, ThemeParams=None, StyleParams=None, AnimationParams=None)
~~~

Build one text component from strings, rich inline content or typed blocks. Configuration uses matching *Params objects; no HTML or executable content is accepted.

## Paragraph

~~~python
Paragraph(content='', id=None, StyleParams=None)
~~~

Create a paragraph from plain text or an ordered sequence of Span, Link, Citation, and inline Equation nodes.

## Break

~~~python
Break()
~~~

Create one native inline hard break, without inventing another paragraph.

## Rule

~~~python
Rule(id=None, StyleParams=None)
~~~

Create a native horizontal rule with stable identity and optional StyleParams.

## Heading

~~~python
Heading(content, level=2, id=None, StyleParams=None)
~~~

Create a heading at level 1 through 6. A stable id supports scoped citations and targeted updates.

## Span

~~~python
Span(text, bold=False, italic=False, underline=False, strike=False, code=False, superscript=False, subscript=False, StyleParams=None)
~~~

Create inline text with explicit formatting flags and optional StyleParams.

## Link

~~~python
Link(text, href, StyleParams=None)
~~~

Create a safe HTTP(S), mailto, or fragment link; executable URL schemes are refused.

## List

~~~python
List(items, ordered=False, start=1, type=None, id=None, StyleParams=None)
~~~

Create bullet or ordered items. Items are strings or sequences of typed blocks; ordered lists support start and native type (1, a, A, i, I); numbering on a bullet list refuses.

## Quote

~~~python
Quote(content, id=None, StyleParams=None)
~~~

Create a quotation containing typed blocks, without inferring or fetching an attribution.

## Equation

~~~python
Equation(latex, inline=False, id=None, StyleParams=None)
~~~

Create a stable, styled KaTeX expression, block by default or inline=True. Both support native click-to-edit properties. Typesets supplied LaTeX without analytical computation.

## Code

~~~python
Code(text, language='plaintext', id=None, StyleParams=None)
~~~

Create a highlighted code block. Supported language identifiers are plaintext, python, r, javascript, json, sql, and bash.

## Metric

~~~python
Metric(label, value, unit='', uncertainty='', source='', id=None, StyleParams=None)
~~~

Present exact supplied decimal text with unit, uncertainty text and source. Values must be strings; no rounding or estimation is performed.

## Citation

~~~python
Citation(target, label)
~~~

Link a caller-labelled inline citation to an existing stable Reference or Footnote identity.

## Reference

~~~python
Reference(label, content, href, id=None, StyleParams=None)
~~~

Create an explicit reference with safe URL and caller-supplied content; bibliographic retrieval and numbering are not performed.

## Footnote

~~~python
Footnote(label, content, id=None, StyleParams=None)
~~~

Create a caller-labelled footnote. Use Citation to link it to prose.

## Disclosure

~~~python
Disclosure(summary, content, open=False, id=None, StyleParams=None)
~~~

Create an expandable native details section containing typed blocks; open controls its saved presentation state.

## Image

~~~python
Image(src, alt, caption='', id=None, StyleParams=None)
~~~

Embed a safe raster data URI or link an HTTPS image, with alternative text and caption. Linked images remain network-dependent.

## StyleParams

~~~python
StyleParams(show: 'bool' = True, align: 'str | None' = None, color: 'str | None' = None, background: 'str | None' = None, font_size: 'int | None' = None, tooltip: 'str | None' = None, font_family: 'str' = 'inherit', font_weight: 'int | None' = None, letter_spacing: 'float | None' = None, line_height: 'float | None' = None, direction: 'str' = 'inherit', text_indent: 'float' = 0, padding: 'int' = 0, border_width: 'int' = 0, border_color: 'str | None' = None, radius: 'int' = 0, shadow: 'bool' = False, gradient_start: 'str | None' = None, gradient_end: 'str | None' = None, offset_x: 'float' = 0, offset_y: 'float' = 0, gradient_text: 'bool' = False, text_shadow: 'bool' = False) -> None
~~~

Node/container presentation. show controls visibility; nullable typography inherits. Explicit component StyleParams overrides TypographyParams defaults, and node/span settings win locally. Supply both gradient colors; metric font settings affect its displayed value.

## TypographyParams

~~~python
TypographyParams(font_family: 'str' = 'serif', font_size: 'int' = 18, line_height: 'float' = 1.75, max_width: 'int' = 860, font_weight: 'int' = 400, letter_spacing: 'float' = 0, align: 'str' = 'left', direction: 'str' = 'auto', min_font_size: 'int' = 16, fluid: 'bool' = False, FontAxisParams: 'tuple[FontAxisParams, ...]' = ()) -> None
~~~

Component typography defaults. fluid enables responsive sizing between min_font_size and font_size. FontAxisParams is a typed sequence; custom fonts remain host resources. Explicit StyleParams typography wins over these defaults.

## FontAxisParams

~~~python
FontAxisParams(tag: 'str', value: 'float') -> None
~~~

One supplied four-character OpenType variation axis and finite value. The caller provides an installed or host-loaded variable font; no font is downloaded.

## EditorParams

~~~python
EditorParams(editable: 'bool' = False, toolbar: 'bool' = False, inspector: 'bool' = False) -> None
~~~

Control direct editing, toolbar, and local property inspector. Read-only still permits host updates. Inline and block math share click/keyboard editing when the inspector is enabled.

## ThemeParams

~~~python
ThemeParams(mode: 'str' = 'paper', accent: 'str | None' = None) -> None
~~~

Select paper or ink and an optional six-digit hex accent; no global theme registration is performed.

## AnimationParams

~~~python
AnimationParams(enabled: 'bool' = False, effect: 'str' = 'fade', duration: 'int' = 700, delay: 'int' = 0, iterations: 'int' = 1, on_update: 'bool' = False) -> None
~~~

Configure native fade/rise/reveal animation. Reduced motion is always respected; no text or scientific values are changed.

## AssetParams

~~~python
AssetParams(fonts: 'str' = 'full', formats: 'str' = 'all') -> None
~~~

Select the font files and formats embedded by Assets, Render, and Export. fonts is full, document, or none. formats is all or woff2. full with all is the portable default. document keeps only the KaTeX families required by the supplied component. none is prose and code without mathematics. The editor runtime stays complete.

## PptxFrameParams

~~~python
PptxFrameParams(left: 'int', top: 'int', width: 'int', height: 'int') -> None
~~~

Integer English Metric Units for the component box. left and top are zero or positive. width and height are greater than zero. Floats, booleans, and missing values refuse. The component is not drawn outside this box.

## SlideExportParams

~~~python
SlideExportParams(fallback: 'str' = 'picture', picture: 'str | None' = None, title: 'bool' = False, caption: 'bool' = False, alt_text: 'str | None' = None, values: 'str' = 'display', sidecar: 'bool' = True) -> None
~~~

Native PowerPoint mapping options. fallback is picture or refuse. picture is a PNG from TextEngine's own renderer when a part has no native object. title and caption are off by default so a host can draw them. values is accepted and ignored; metric text stays the exact supplied decimal. sidecar embeds the native document when true.

## SlideTargetParams

~~~python
SlideTargetParams(path: 'str', index: 'int') -> None
~~~

An existing .pptx path and a zero-based slide index. AddToSlide opens that deck, adds one component, and saves it atomically. R always uses this object. Python also accepts a live Slide from the slides extra.

## Assets

~~~python
Assets(document=None, AssetParams=None)
~~~

Return trusted runtime and stylesheet HTML. AssetParams selects font files. fonts='document' requires the component. Render(component, assets=False) emits a lightweight fragment; load Assets before mounting it.

## Render

~~~python
Render(document, assets=True, AssetParams=None)
~~~

Return embeddable HTML with an independent editor. The default includes the full stylesheet. Pass AssetParams to embed only the fonts that component needs.

## Update

~~~python
Update(document, target=None, content=None, action='replace', before=None, TypographyParams=None, EditorParams=None, ThemeParams=None, StyleParams=None, AnimationParams=None)
~~~

Return an isolated updated component; named Params replace whole component configurations. Actions: replace, before, after, remove, move. Replacement preserves target identity; move requires before.

## Inspect

~~~python
Inspect(document)
~~~

Return a detached component value plus stable node identities. This reads retained Python state, not an independently open browser.

## Save

~~~python
Save(document, path)
~~~

Validate and write the structured TextEngine JSON component in UTF-8. Use browser Save to capture browser edits first.

## Open

~~~python
Open(source)
~~~

Restore a validated, detached component from a file path or decoded browser snapshot. Files reject duplicate keys and malformed structure.

## AddToSlide

~~~python
AddToSlide(document, slide, PptxFrameParams, SlideExportParams=None)
~~~

Write one text component into a live Slide from the slides extra, or a SlideTargetParams deck. Returns the slides/1 manifest. Does not add slides or change slide size, masters, or other shapes. Requires textengine-py[slides]. The executor recorded in the manifest is Python.

## Export

~~~python
Export(document, path, AssetParams=None, format=None, PptxFrameParams=None, SlideExportParams=None)
~~~

Write one component. format=None follows the file extension. html is the standalone HTML carrier and is unchanged. pptx writes one editable 16:9 slide through AddToSlide when textengine-py[slides] is installed, and returns the slides/1 manifest. AssetParams applies only to HTML. Metric values are copied as supplied text.

## Discover

~~~python
Discover(operation=None)
~~~

Return actual public signatures, optionally for one named operation. No source inspection is required.

## Configuration semantics

TypographyParams configures the reading surface. StyleParams configures that surface or one node/span. Nullable typography inherits. FontAxisParams takes typed axis objects; fonts remain host-owned.

Update without a target replaces the complete supplied Params record. Do not mix node actions and whole-component configuration. The browser takes the same validated record shape through its independent handle.

See README for examples, limitations, and host integration.
