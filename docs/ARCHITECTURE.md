# Architecture

The common TextEngine format/version 1 envelope contains identity/title,
ThemeParams, TypographyParams, EditorParams and a native ProseMirror JSON doc.
schema.json declares supported node attributes, nesting and mark shapes.
R, Python and browser admission validate this contract.

Host constructors create typed nodes; Update returns an isolated value. The
browser uses the same node/mark model. Tiptap owns text transactions, selection,
undo/redo and editing reconciliation. Targeted operations use native
transactions. Explicit Open installs fresh native EditorState in the existing
editor/view and clears history. No second editing or synchronization engine.

Save serializes structured content. Browser Save explicitly captures browser
edits. Open validates before consumption. Export bundles runtime, style, fonts
and structured JSON. Arbitrary HTML/JavaScript are not public content types.

Custom nodes are small schema extensions: metrics, caller-labelled citations,
references, footnotes, native details, raster images and placeholders.
Existing mathematics and lowlight extensions own typesetting and syntax tokens.
Scientific values remain decimal text, never an estimation pipeline.

Shared runtime assets are copied byte-identically into R and Python packages.
Neither package depends on a sibling local repository.
