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
Link(text, href)
~~~

Create a safe HTTP(S), mailto, or fragment link; executable URL schemes are refused.

## List

~~~python
List(items, ordered=False, start=1, id=None, StyleParams=None)
~~~

Create bullet or ordered items. Items are strings or sequences of typed blocks; ordered lists support an explicit starting number.

## Quote

~~~python
Quote(content, id=None, StyleParams=None)
~~~

Create a quotation containing typed blocks, without inferring or fetching an attribution.

## Equation

~~~python
Equation(latex, inline=False, id=None)
~~~

Create a KaTeX expression, block by default or inline=True. Typesets supplied LaTeX without analytical computation.

## Code

~~~python
Code(text, language='plaintext', id=None)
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
Reference(label, content, href, id=None)
~~~

Create an explicit reference with safe URL and caller-supplied content; bibliographic retrieval and numbering are not performed.

## Footnote

~~~python
Footnote(label, content, id=None)
~~~

Create a caller-labelled footnote. Use Citation to link it to prose.

## Disclosure

~~~python
Disclosure(summary, content, open=False, id=None)
~~~

Create an expandable native details section containing typed blocks; open controls its saved presentation state.

## Image

~~~python
Image(src, alt, caption='', id=None)
~~~

Embed a safe raster data URI or link an HTTPS image, with alternative text and caption. Linked images remain network-dependent.

## StyleParams

~~~python
StyleParams(show: 'bool' = True, align: 'str | None' = None, color: 'str | None' = None, background: 'str | None' = None, font_size: 'int | None' = None, tooltip: 'str | None' = None, font_family: 'str' = 'inherit', font_weight: 'int | None' = None, letter_spacing: 'float | None' = None, line_height: 'float | None' = None, direction: 'str' = 'inherit', text_indent: 'float' = 0, padding: 'int' = 0, border_width: 'int' = 0, border_color: 'str | None' = None, radius: 'int' = 0, shadow: 'bool' = False, gradient_start: 'str | None' = None, gradient_end: 'str | None' = None, offset_x: 'float' = 0, offset_y: 'float' = 0, gradient_text: 'bool' = False, text_shadow: 'bool' = False) -> None
~~~

StyleParams(show: 'bool' = True, align: 'str | None' = None, color: 'str | None' = None, background: 'str | None' = None, font_size: 'int | None' = None, tooltip: 'str | None' = None, font_family: 'str' = 'inherit', font_weight: 'int | None' = None, letter_spacing: 'float | None' = None, line_height: 'float | None' = None, direction: 'str' = 'inherit', text_indent: 'float' = 0, padding: 'int' = 0, border_width: 'int' = 0, border_color: 'str | None' = None, radius: 'int' = 0, shadow: 'bool' = False, gradient_start: 'str | None' = None, gradient_end: 'str | None' = None, offset_x: 'float' = 0, offset_y: 'float' = 0, gradient_text: 'bool' = False, text_shadow: 'bool' = False)

## TypographyParams

~~~python
TypographyParams(font_family: 'str' = 'serif', font_size: 'int' = 18, line_height: 'float' = 1.75, max_width: 'int' = 860, font_weight: 'int' = 400, letter_spacing: 'float' = 0, align: 'str' = 'left', direction: 'str' = 'auto', min_font_size: 'int' = 16, fluid: 'bool' = False, FontAxisParams: 'tuple[FontAxisParams, ...]' = ()) -> None
~~~

TypographyParams(font_family: 'str' = 'serif', font_size: 'int' = 18, line_height: 'float' = 1.75, max_width: 'int' = 860, font_weight: 'int' = 400, letter_spacing: 'float' = 0, align: 'str' = 'left', direction: 'str' = 'auto', min_font_size: 'int' = 16, fluid: 'bool' = False, FontAxisParams: 'tuple[FontAxisParams, ...]' = ())

## FontAxisParams

~~~python
FontAxisParams(tag: 'str', value: 'float') -> None
~~~

One supplied four-character OpenType variation axis and finite value. The caller provides an installed or host-loaded variable font; no font is downloaded.

## EditorParams

~~~python
EditorParams(editable: 'bool' = False, toolbar: 'bool' = False, inspector: 'bool' = False) -> None
~~~

EditorParams(editable: 'bool' = False, toolbar: 'bool' = False, inspector: 'bool' = False)

## ThemeParams

~~~python
ThemeParams(mode: 'str' = 'paper', accent: 'str | None' = None) -> None
~~~

ThemeParams(mode: 'str' = 'paper', accent: 'str | None' = None)

## AnimationParams

~~~python
AnimationParams(enabled: 'bool' = False, effect: 'str' = 'fade', duration: 'int' = 700, delay: 'int' = 0, iterations: 'int' = 1, on_update: 'bool' = False) -> None
~~~

Configure native fade/rise/reveal animation. Reduced motion is always respected; no text or scientific values are changed.

## Render

~~~python
Render(document)
~~~

Return embeddable HTML with component-scoped styles and independent editor instances.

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
Open(path)
~~~

Read and validate a TextEngine JSON component; rejects duplicate keys and malformed structure.

## Export

~~~python
Export(document, path)
~~~

Write standalone component HTML with bundled editor, highlighting, KaTeX and fonts. HTTPS image resources remain external.

## Discover

~~~python
Discover(operation=None)
~~~

Return actual public signatures, optionally for one named operation. No source inspection is required.

## Configuration semantics

TypographyParams configures the reading surface. StyleParams configures that surface or one node/span. Nullable typography inherits. FontAxisParams takes typed axis objects; fonts remain host-owned.

Update without a target replaces the complete supplied Params record. Do not mix node actions and whole-component configuration. The browser takes the same validated record shape through its independent handle.

See README for examples, limitations, and host integration.
