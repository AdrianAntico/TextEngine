# R reference

Generated from the Rd files in `man/`. The usage line is the call. The full help page is built with the site.

## AddToSlide

```r
AddToSlide (document, slide, PptxFrameParams, SlideExportParams = NULL)
```

[Full text](../rd/AddToSlide.html)

## AnimationParams

```r
AnimationParams (enabled = FALSE, effect = "fade", duration = 700L, delay = 0L, iterations = 1L, on_update = FALSE)
```

[Full text](../rd/AnimationParams.html)

## AssetParams

```r
AssetParams (fonts = "full", formats = "all")
```

[Full text](../rd/AssetParams.html)

## Assets

```r
Assets (document = NULL, AssetParams = NULL)
```

[Full text](../rd/Assets.html)

## Break

```r
Break ()
```

[Full text](../rd/Break.html)

## Citation

```r
Citation (target, label)
```

[Full text](../rd/Citation.html)

## Code

```r
Code (text, language = "plaintext", id = NULL, StyleParams = NULL)
```

[Full text](../rd/Code.html)

## Disclosure

```r
Disclosure (summary, content, open = FALSE, id = NULL, StyleParams = NULL)
```

[Full text](../rd/Disclosure.html)

## Discover

```r
Discover (operation = NULL)
```

[Full text](../rd/Discover.html)

## EditorParams

```r
EditorParams (editable = FALSE, toolbar = FALSE, inspector = FALSE)
```

[Full text](../rd/EditorParams.html)

## Equation

```r
Equation (latex, inline = FALSE, id = NULL, StyleParams = NULL)
```

[Full text](../rd/Equation.html)

## Export

```r
Export (document, path, AssetParams = NULL, format = NULL, PptxFrameParams = NULL, SlideExportParams = NULL)
```

[Full text](../rd/Export.html)

## FontAxisParams

```r
FontAxisParams (tag, value)
```

[Full text](../rd/FontAxisParams.html)

## Footnote

```r
Footnote (label, content, id = NULL, StyleParams = NULL)
```

[Full text](../rd/Footnote.html)

## Heading

```r
Heading (content, level = 2L, id = NULL, StyleParams = NULL)
```

[Full text](../rd/Heading.html)

## Image

```r
Image (src, alt, caption = "", id = NULL, StyleParams = NULL)
```

[Full text](../rd/Image.html)

## Inspect

```r
Inspect (document)
```

[Full text](../rd/Inspect.html)

## Link

```r
Link (text, href, StyleParams = NULL)
```

[Full text](../rd/Link.html)

## List

```r
List (items, ordered = FALSE, start = 1L, type = NULL, id = NULL, StyleParams = NULL)
```

[Full text](../rd/List.html)

## Metric

```r
Metric (label, value, unit = "", uncertainty = "", source = "", id = NULL, StyleParams = NULL)
```

[Full text](../rd/Metric.html)

## Open

```r
Open (source)
```

[Full text](../rd/Open.html)

## Paragraph

```r
Paragraph (content = "", id = NULL, StyleParams = NULL)
```

[Full text](../rd/Paragraph.html)

## PptxFrameParams

```r
PptxFrameParams (left, top, width, height)
```

[Full text](../rd/PptxFrameParams.html)

## Quote

```r
Quote (content, id = NULL, StyleParams = NULL)
```

[Full text](../rd/Quote.html)

## Reference

```r
Reference (label, content, href, id = NULL, StyleParams = NULL)
```

[Full text](../rd/Reference.html)

## Render

```r
Render (document, assets = TRUE, AssetParams = NULL)
```

[Full text](../rd/Render.html)

## Rule

```r
Rule (id = NULL, StyleParams = NULL)
```

[Full text](../rd/Rule.html)

## Save

```r
Save (document, path)
```

[Full text](../rd/Save.html)

## SlideExportParams

```r
SlideExportParams (fallback = "picture", picture = NULL, title = FALSE, caption = FALSE, alt_text = NULL, values = "display", sidecar = TRUE)
```

[Full text](../rd/SlideExportParams.html)

## SlideTargetParams

```r
SlideTargetParams (path, index)
```

[Full text](../rd/SlideTargetParams.html)

## Span

```r
Span (text, bold = FALSE, italic = FALSE, underline = FALSE, strike = FALSE, code = FALSE, superscript = FALSE, subscript = FALSE, StyleParams = NULL)
```

[Full text](../rd/Span.html)

## StyleParams

```r
StyleParams (show = TRUE, align = NULL, color = NULL, background = NULL, font_size = NULL, tooltip = NULL, font_family = "inherit", font_weight = NULL, letter_spacing = NULL, line_height = NULL, direction = "inherit", text_indent = 0, padding = 0L, border_width = 0L, border_color = NULL, radius = 0L, shadow = FALSE, gradient_start = NULL, gradient_end = NULL, offset_x = 0, offset_y = 0, gradient_text = FALSE, text_shadow = FALSE)
```

[Full text](../rd/StyleParams.html)

## Text

```r
Text (..., title = "Text component", id = NULL, TypographyParams = NULL, EditorParams = NULL, ThemeParams = NULL, StyleParams = NULL, AnimationParams = NULL)
```

[Full text](../rd/Text.html)

## ThemeParams

```r
ThemeParams (mode = "paper", accent = NULL)
```

[Full text](../rd/ThemeParams.html)

## TypographyParams

```r
TypographyParams (font_family = "serif", font_size = 18L, line_height = 1.75, max_width = 860L, font_weight = 400L, letter_spacing = 0, align = "left", direction = "auto", min_font_size = 16L, fluid = FALSE, FontAxisParams = list())
```

[Full text](../rd/TypographyParams.html)

## Update

```r
Update (document, target = NULL, content = NULL, action = "replace", before = NULL, TypographyParams = NULL, EditorParams = NULL, ThemeParams = NULL, StyleParams = NULL, AnimationParams = NULL)
```

[Full text](../rd/Update.html)
