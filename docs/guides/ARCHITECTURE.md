# Component architecture

The version 3 envelope represents ONE text component: stable identity, accessible title, theme,
typography, style, editor options, animation, and native ProseMirror JSON. Its internal doc is a
rich-text schema root, not a report, page, or composition authority. schema.json is admitted by
R, Python, and browser validators. PptxFrameParams, SlideExportParams, and SlideTargetParams
are export arguments, not document fields. The version-3 envelope does not store them, and
browser admission continues to ignore them while still refusing unknown document keys.

Matching Params names configure typed content. The native editor owns selection, transactions,
clipboard, keyboard behavior, and history. Targeted Update dispatches native transactions.
Open explicitly installs fresh EditorState in the same editor/view and clears history.
Read-only means no direct typing, not no host updates.

Each mount has scoped DOM IDs and its own handle. Authored content IDs survive persistence.
Repeated authored identities in different mounts never share citation targets. Component CSS
does not style host body, page dimensions, or global controls. The math node-view adapter carries
native identity/style attributes and uses the extension's click hook for native selection;
KaTeX remains the sole typesetter.

Assets emits shared trusted runtime and style once. AssetParams can limit that style to the KaTeX families and font formats the supplied component uses; the default remains the complete stylesheet. Render with assets FALSE emits lightweight component fragments; default Render emits embeddable HTML (htmltools HTML in R; repr-enabled HTML in Python). A mounted editor exposes ready and acceptsInput, and TextEngineRuntime.whenReady resolves when that view can take the host's next focus and keystroke.
Export wraps one component in a minimal standalone carrier. Report generation, page layout,
dashboards, charts, analytical tables, and scientific estimators remain outside TextEngine.
Large hosts may load installed assets once and use TextEngineRuntime.mount(root,value).
Handles expose native Tiptap editors and textengine:change events. Both inline and block math use the same native click/keyboard property editing. Host callback code stays
outside saved content.

Metrics are decimal strings. No rounding, estimation, confidence inference, code execution,
arbitrary markup, or executable URL is accepted by content constructors. Save preserves content
and presentation; browser Save captures browser edits. Open validates before installation.
Native Web Animations always respects reduced motion and never modifies text. Fonts are host
resources. No second editor, synchronization service, or component registry was added.
