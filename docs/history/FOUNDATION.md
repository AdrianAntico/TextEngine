> Historical 1.0 foundation decision and prototype evidence. Current component behavior is in [README](../../README.md) and the [architecture guide](../guides/ARCHITECTURE.md). Historical page screenshots are not the current product. The correction retains Tiptap/ProseMirror, KaTeX, and lowlight without repeating the comparison.

# Foundation selection / 2026-11-08

Selected **Tiptap 3.33.0 / ProseMirror**, **KaTeX 0.16.25** and **lowlight 3.3.0**.
No paid/hosted editor service or duplicate editing framework is shipped.

| Candidate | Focused hands-on result | Fit and tradeoff |
|---|---|---|
| Tiptap 3.33.0 | Physical typing, programmatic insertion, native-state save/reopen passed | Structured JSON, mature transactions, framework-neutral integration, existing mathematics/code extensions. Toolbars/scientific nodes need product implementation. |
| Lexical 0.53.0 | Same basic document and physical/structured operations passed | MIT, small framework-neutral core, accessibility focus. Scientific nodes, attribution and UI require more assembly; not found incapable. |
| BlockNote 0.57.0 | Same basic document and physical/structured operations passed | Strongest ready-made block UI. React/Mantine add dependencies; block semantics are a less direct fit for our inline/scientific contract. Installed core license: MPL-2.0. |
| CKEditor 5 | Official documentation/licensing review; not installed | Broad polished capabilities. GPL 2+ or commercial license and feature/service restrictions; not selected for this private standalone product. |

The identical basic specimen contains NOAA's supplied observation, headings,
rich prose, quotation, lists, links, scientific notation, code, source and
footnote text. All three were edited in Chrome and captured; native JSON
equality after reopen passed. The shared shell is not a benchmark of each
engine's best possible appearance.

Observed BlockNote Control+End landed inside the scientific-notation block;
preserved as observed, not generalized to all keyboard behavior.

A richer import probe adds details, embedded raster media and a placeholder.
Unsupported conversion in a minimally configured adapter indicates adapter
work, not lack of underlying capability. Full scientific typesetting,
expandable-state persistence and structured scientific attributes are
implemented and verified on the selected foundation only. They were not
exhaustively implemented across all competitors. No comparative speed or
accessibility certification is inferred.

Selected production packages use permissive licenses. Original dependency
license texts are bundled. BlockNote XL, Tiptap hosted/premium services and
CKEditor commercial features are excluded. License/maintenance conclusions
use official docs and the actual pinned npm packages, not a blanket promise
about every optional feature.

Official sources:
- [Tiptap overview](https://tiptap.dev/docs/editor/getting-started/overview)
- [Tiptap persistence](https://tiptap.dev/docs/editor/core-concepts/persistence)
- [Tiptap mathematics](https://tiptap.dev/docs/editor/extensions/nodes/mathematics)
- [Lexical architecture](https://lexical.dev/docs/intro)
- [BlockNote integration](https://www.blocknotejs.org/docs/getting-started)
- [BlockNote licensing/XL](https://www.blocknotejs.org/pricing)
- [CKEditor legal terms](https://ckeditor.com/docs/ckeditor5/latest/getting-started/licensing/license-and-legal.html)
- [CKEditor distribution](https://ckeditor.com/docs/ckeditor5/latest/getting-started/licensing/license-key-and-activation.html)

No cross-engine throughput, memory or long-document benchmark campaign was
conducted. This is a bounded foundation decision, not a ranking.

## Richer probe actually observed

| Configured adapter | State reopen equal | Supplied value | Typeset math | Highlight tokens | Details | Raster image |
|---|---:|---:|---:|---:|---:|---:|
| Tiptap + mathematics + lowlight | yes | retained | 1 | 2 | 0 | 0 |
| Lexical registered rich/list/link/code nodes | yes | retained | 0 | 0 | 0 | 0 |
| BlockNote default schema | yes | retained | 0 | 0 | 0 | 1 |

These are adapter observations, not library capability ceilings. Lexical's rich
HTML probe required wrapping bare inline conversion results in root paragraphs.
BlockNote's responsive warning requests interactive-widget=resizes-content;
no mobile certification is claimed for the comparison. The selected production
runtime implements explicit details/media/scientific nodes rather than relying
on lossy generic HTML import.

Reproduce with [the focused prototype sources](../../tools/foundation-comparison/).

Actual captures: [Tiptap](images/tiptap-comparison.png), [Lexical](images/lexical-comparison.png), [BlockNote](images/blocknote-comparison.png).
