# Public API coverage

The supported model contains 18 native node kinds and nine mark kinds. Every kind has a
public construction path; the internal ProseMirror doc root is constructed by Text.
No arbitrary JSON/configuration dictionary is required for authoring.

| Supported model | Public path |
|---|---|
| paragraph, heading, text | Paragraph, Heading, Span; Text also accepts plain strings |
| hardBreak, horizontalRule | Break, Rule |
| bulletList, orderedList, listItem | List; ordered, start, and native type are explicit |
| blockquote | Quote |
| codeBlock | Code; seven declared languages |
| inlineMath, blockMath | Equation(inline=...), stable IDs and StyleParams in both modes |
| metric | Metric; exact decimal strings, units, uncertainty and source |
| image | Image; HTTPS/raster data URI, alternative text, caption |
| disclosure | Disclosure; saved native open state |
| citation, reference, footnote | Citation, Reference, Footnote |
| bold, italic, underline, strike, code, superscript, subscript | Span flags |
| link | Link, including typed styling and scoped/internal or host anchors |
| spanStyle | Span(..., StyleParams=...) |
| component presentation | TypographyParams, StyleParams, ThemeParams, FontAxisParams |
| editing controls | EditorParams; native browser toolbar/properties and Tiptap editor |
| editor readiness | `TextEngineRuntime.whenReady`, `textengine:ready`, `ready`, `acceptsInput`, `focus` |
| animation | AnimationParams and browser Animation operation |
| shared assets/embedding | Assets, Render, AssetParams, public JS mount |
| retained/targeted edits | Update; same supported native actions through browser handle |
| host exchange/readback | Inspect; Open(decoded snapshot); explicit host transport |
| persistence/delivery | Save, Open, Export; fresh-process R/Python restoration |
| editable slides | PptxFrameParams, SlideExportParams, SlideTargetParams, AddToSlide, Export(format="pptx") |
| discovery/help | Discover, explicit R formals/help and Python signatures/docstrings |

R and Python export the same 36 operation/configuration names. Schema coverage is not a claim
that every possible content combination has been runtime-tested. Installed tests and browser
witnesses cover the maintained six studies, an all-content component, native editing/clipboard,
responsive styling, lifecycle/security, and one authenticated TableEngine coexistence host.

A rich component is not a report or layout authority. Full application controls, authenticated
transport, custom font resources, and report composition remain host responsibilities.
