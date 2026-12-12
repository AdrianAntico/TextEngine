# Host integration contract

TextEngine is a rich-text component engine. Hosts own placement, layout, authorization,
transport and storage. No report builder, state synchronization service, global component
registry, or third-party package integration is created here.

## Construction and assets

Construct with Text, typed content, and matching Params objects. R uses lists only for
ordered sequences of typed content; Python uses lists/tuples. Configuration uses named
constructors with actual signatures in Discover() and help.

Load Assets() once per host. Render(component, assets=False) emits a lightweight fragment
with validated JSON and a small native mount bootstrap (R: assets=FALSE).
Default Render remains self-contained for single-component delivery and embeds every
bundled font format. Both languages emit the same runtime, stylesheet, and schema.

`AssetParams(fonts, formats)` selects stylesheet bytes:

| `fonts` | What is embedded |
|---|---|
| `full` (default) | Every KaTeX family. Safe for a host page that later mounts any component. |
| `document` | Only the families required by the supplied component. Requires that component. A component with no equation omits the KaTeX layout rules and every font file. |
| `none` | Component presentation and code highlighting only. Refuses when the component contains an equation. |

`formats` is `all` (woff2, woff, and truetype) or `woff2`. The style tag records the choice in
`data-textengine-font-families` and `data-textengine-font-formats`. `Assets()` with no arguments
remains the complete stylesheet, byte for byte. Pass the same `AssetParams` to `Render` and
`Export` when a standalone file should carry only those fonts. A family that was not embedded
is not added if a later edit introduces new notation; load `fonts="full"` for an editor that
must accept every bundled alphabet. The editor, mathematics engine, and highlighting runtime
stay in the one script either way. On this package the runtime is 899,771 bytes in every
payload. A scientific note that needs only KaTeX Main and Math, in woff2, carries 182,111
bytes of stylesheet instead of the complete 1,463,735. Measured cold and warm times are in
[asset and readiness measurements](../qualification/ASSET-READINESS.md).

```python
from textengine import AssetParams, Assets, Render, Text, Equation
note = Text(Equation(r"C_{CO_2}=422.79", id="eq"), id="note")
shared = Assets(note, AssetParams=AssetParams(fonts="document", formats="woff2"))
fragment = Render(note, assets=False)
```

```r
note <- Text(Equation("C_{CO_2}=422.79", id = "eq"), id = "note")
shared <- Assets(note, AssetParams = AssetParams(fonts = "document", formats = "woff2"))
fragment <- Render(note, assets = FALSE)
```

Custom fonts are ordinary host CSS or FontFace resources. TypographyParams selects the family
and FontAxisParams sets supplied OpenType axes. TextEngine does not download fonts or create a
font manager.

A host can instead load the installed runtime.js/style.css once and call
TextEngineRuntime.mount(emptyElement, componentValue). Each mount returns an independent
handle. Duplicate mounting into a nonempty or mounted root refuses. Authored IDs are scoped
in the DOM; ordinary links to host anchors stay host-owned. Host classes/attributes survive
mount and Destroy. Do not place unrelated children inside the mount root.

## Live updates and edits

## Editor readiness

Do not display or focus an editable control until the public ready signal says the view can
accept input. `TextEngineRuntime.whenReady(element, options)` returns a promise for the live
handle. It may be called before `mount`. The promise resolves on a microtask after a live
editor is ready, so a destroy followed by another mount in the same turn resolves to the
replacement, not the destroyed handle.

```javascript
const root = document.querySelector('[data-te-mount]');
const handle = await TextEngineRuntime.whenReady(root, {acceptsInput: true});
handle.focus();
// The next keystroke is stored. focus() is synchronous.
```

`handle.ready` is true once the view is mounted. `handle.acceptsInput` is true only when that
view is editable. A read-only mount resolves `whenReady(root)` with `acceptsInput === false`;
keystrokes are ignored there. `whenReady(root, {acceptsInput: true})` stays pending until an
`EditorParams` update enables editing, then resolves. The same transition dispatches
`textengine:ready` on the root. Its `detail` is `{id, revision, ready, acceptsInput}`.

After `Open` or a remount, call `focus()` again before typing. `ready` stays true across
`Open` on the same view. `Destroy` sets `ready` and `acceptsInput` to false and dispatches
`textengine:destroy`. The handle method `whenReady(options)` refuses after `Destroy`; the
static `TextEngineRuntime.whenReady(element, options)` is the call that can outlive one mount.

The returned handle is also available as root.textEngine.
- Inspect() returns revision, document (the current validated component value), selection,
  and native editor version. Returned component JSON is detached.
- Update(targetId, typedNode, action, before) supports replace/before/after/remove/move.
  Replacement preserves target identity. Inline and block equations both have stable IDs.
- Update(null, {ThemeParams: completeRecord}) replaces a complete named configuration.
  The other named records are TypographyParams, StyleParams, EditorParams, AnimationParams.
  Supply a record constructed by the package, not an undocumented partial dictionary.
- Open(componentValue), or Open(rawJSON) with duplicate-key refusal, explicitly restores content/configuration in the SAME editor/view.
  It clears undo history through a fresh native EditorState; it is not the lightweight
  replacement for a targeted Update.
- Native editor is exposed as handle.editor for advanced trusted Tiptap operations.
  R/Python construction and the supported host operations validate before admission. For immediate programmatic selection followed by native keyboard input, focus the public ProseMirror view synchronously (editor.view.focus()) before editor.commands.setTextSelection(...). The higher-level Tiptap focus command intentionally schedules browser focus asynchronously.
- Animation("play"|"pause"|"stop") controls native effects; reduced motion disables movement.
- Destroy() removes the owned editor/listeners/DOM and restores the root's original attributes.
  The same empty root may subsequently mount another component.

Listen on the root or an ancestor for textengine:change. Its detached detail contains
id, revision and reason: content, configuration, open, or theme. Read Inspect().document
when storage is needed rather than sending full content on every keystroke.
textengine:destroy identifies unmounting. Events do not imply a network request or storage
success. Native content changes and explicit configuration changes are distinguished;
changing editable mode does not masquerade as a content edit.

## State exchange and persistence

1. Read handle.Inspect().document after actual edits.
2. Transport that JSON using the host's authenticated channel.
3. Python: component = Open(decoded_state). R: component <- Open(decoded_state).
4. Save(component, path) writes validated current JSON.
5. Open(path) in a fresh process restores it. Render/Export deliver the restored value.
6. To return a host edit to the existing browser, use the handle's targeted Update,
   or explicit Open when full restoration/reset is intended.

Host-side Update returns a new isolated value; it does not silently send a command to an
independently open browser. Browser Save captures browser edits; host Save captures the value
passed to it. Never confuse those two states.

Export(component, path) produces standalone component HTML with bundled runtime/fonts.
Browser Export likewise includes the loaded tagged Assets and current edited value.
If a host loads external files without those tagged inline assets, browser Export refuses
with a clear instruction to use the package Export operation. No network fetch is guessed.

## Security and ownership

Component TypographyParams supplies defaults; explicit component StyleParams typography overrides those defaults, and explicit node/span StyleParams wins locally. Metric font settings apply to its displayed value. No supplied data is modified by presentation.

Only validated typed content is admitted. Links reject executable schemes; images support
HTTPS or raster data URIs, not arbitrary HTML/SVG. KaTeX uses trust=false. Code is displayed,
never executed. Exact metric values are strings. No computation or confidence inference occurs.
Host callback code stays outside saved content. Apply the normal CSP policy to trusted library
scripts/styles and your host's own authenticated data transport.

See dev/examples/integration.py and dev/examples/integration.R. The optional --table host smoke uses
an already installed TableEngine and its public grid_assets/Render(embed=True) contract.
It neither installs nor modifies TableEngine. ReportIntelligence and PlotEngine source remain
untouched. The host scaffold is an example, not a new TextEngine composition API.

The R integration example intentionally restores the state created by the Python integration example. Run integration.py first; the six ordinary component examples remain independently runnable in each language.

## Admission consistency

Metric decimals use ASCII numeric syntax while ordinary prose remains Unicode.
Malformed native marks refuse: a link requires href and spanStyle requires its
complete style record. Node Update rejects irrelevant content/before arguments;
configuration updates reject node actions. These refusals preserve the current
component and revision. Supported font-family strings use ASCII family names,
spaces, commas, underscores, apostrophes and hyphens; a host may give other font
resources an ordinary ASCII CSS family alias.
