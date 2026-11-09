# Public API

Signatures and help below come from the installed Python package. R uses the same operation names; see its explicit help and Discover().

## Text

~~~python
Text(*content, title='Untitled', id=None, TypographyParams=None, EditorParams=None, ThemeParams=None)
~~~

Build a validated structured document from typed blocks. Configuration uses matching *Params objects; no HTML or executable content is accepted.

## Paragraph

~~~python
Paragraph(content='', id=None, StyleParams=None)
~~~

Create a paragraph from plain text or an ordered sequence of Span, Link, Citation, and inline Equation nodes.

## Heading

~~~python
Heading(content, level=2, id=None, StyleParams=None)
~~~

Create a heading at level 1 through 6. A stable id supports outline navigation and targeted updates.

## Span

~~~python
Span(text, bold=False, italic=False, underline=False, strike=False, code=False, StyleParams=None)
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

## Placeholder

~~~python
Placeholder(kind, label, reference='', id=None)
~~~

Create a labelled component slot. Does not embed or reimplement chart, table, or report engines.

## Image

~~~python
Image(src, alt, caption='', id=None)
~~~

Embed a safe raster data URI or link an HTTPS image, with alternative text and caption. Linked images remain network-dependent.

## StyleParams

~~~python
StyleParams(show: 'bool' = True, align: 'str' = 'left', color: 'str | None' = None, background: 'str | None' = None, font_size: 'int | None' = None, tooltip: 'str | None' = None) -> None
~~~

StyleParams(show: 'bool' = True, align: 'str' = 'left', color: 'str | None' = None, background: 'str | None' = None, font_size: 'int | None' = None, tooltip: 'str | None' = None)

## TypographyParams

~~~python
TypographyParams(font_family: 'str' = 'serif', font_size: 'int' = 18, line_height: 'float' = 1.75, max_width: 'int' = 860) -> None
~~~

TypographyParams(font_family: 'str' = 'serif', font_size: 'int' = 18, line_height: 'float' = 1.75, max_width: 'int' = 860)

## EditorParams

~~~python
EditorParams(editable: 'bool' = True, toolbar: 'bool' = True, navigation: 'bool' = True) -> None
~~~

EditorParams(editable: 'bool' = True, toolbar: 'bool' = True, navigation: 'bool' = True)

## ThemeParams

~~~python
ThemeParams(mode: 'str' = 'paper', accent: 'str | None' = None) -> None
~~~

ThemeParams(mode: 'str' = 'paper', accent: 'str | None' = None)

## Update

~~~python
Update(document, target, content=None, action='replace', before=None)
~~~

Return an isolated updated document. Actions: replace, before, after, remove, move. Replacement preserves target identity; move requires before.

## Inspect

~~~python
Inspect(document)
~~~

Return a detached document plus stable node identities. This reads retained Python state, not an independently open browser.

## Save

~~~python
Save(document, path)
~~~

Validate and write the structured TextEngine JSON document in UTF-8. Use browser Save to capture browser edits first.

## Open

~~~python
Open(path)
~~~

Read and validate a TextEngine JSON document; rejects duplicate keys and malformed structure.

## Export

~~~python
Export(document, path)
~~~

Write standalone editable HTML with bundled editor, highlighting, KaTeX and fonts. HTTPS image resources remain external.

