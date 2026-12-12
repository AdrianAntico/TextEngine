# Persistence and host integration

Save stores one native version-3 component, Open validates it, Export writes a
standalone component HTML carrier. `format="pptx"` (or a `.pptx` path) instead writes
one editable slide through the installed Python writer when `textengine-py[slides]` is
installed. R uses the same names and records `executor: "python"`. Metric text is copied
as supplied. MCP `export_component` remains HTML. MCP create/update already Save; save_component
exists to admit an existing native readback, not to maintain a second state store.
File names are scoped to the host-configured workspace. No tool fetches arbitrary
URLs, lists private files, or executes user code. Relative paths, device names and
symlink targets refuse. Inspect/file updates do not see unsent browser edits.

Load Assets() once, then Render(component, assets=False) for independent fragments
(R: assets=FALSE). AssetParams(fonts="document"|"full"|"none", formats="all"|"woff2")
selects KaTeX font files; the default remains the complete stylesheet. Hosts own layout,
authentication, transport and storage. Each mounted root exposes .textEngine with
Inspect, Update, Open, Save, Export, Theme, Animation, Destroy, ready, acceptsInput,
focus, and whenReady. Await TextEngineRuntime.whenReady(element, {acceptsInput: true})
and call focus() before sending keystrokes. Native revisions and
textengine:change/ready/destroy belong to that mounted instance. Pass its validated
readback to the package or MCP Save; never describe a retained-file digest as an
actual native editor revision.

The Python MCP adapter does not execute R. R agents use Discover(), public native
constructors, Update, Inspect and Save/Open/Export. Portable files support exchange;
this is not automatic live synchronization. See docs/guides/INTEGRATION.md in the
repository for the complete existing host contract.

For MCP Save-as, inspect_component(include_document=True) returns the validated
native document explicitly. Pass that document unchanged to save_component with
a new filename. Do not reconstruct the original component or invent a new format.
The default inspection remains compact. This retained readback is not live DOM.
