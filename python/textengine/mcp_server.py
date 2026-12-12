"""Optional local MCP stdio transport. Set TEXTENGINE_WORKSPACE explicitly."""
from __future__ import annotations
import json
import os
from typing import Literal, Any


def build_server(workspace=None):
    try:
        from mcp.server import MCPServer
        from mcp.server.mcpserver.exceptions import ToolError
        from mcp.types import ToolAnnotations
    except ImportError as error:
        raise ImportError("Install textengine-py[agent] to run the optional MCP server.") from error
    from textengine.agent.interface import Workspace, capabilities, parameters, example, explain_error as recovery, construct, CONSTRUCTORS
    from pydantic import BaseModel, ConfigDict, Field
    # Protocol input only; the saved object remains the native version-3 component.
    class ConstructorCall(BaseModel):
        model_config = ConfigDict(extra="forbid")
        constructor: Literal.__getitem__(CONSTRUCTORS)
        arguments: dict[str, Any] = Field(description="Named public constructor arguments. Inspect get_parameters; misspellings and incompatible values refuse.")
    globals()["ConstructorCall"] = ConstructorCall
    root=workspace or os.environ.get("TEXTENGINE_WORKSPACE")
    if not root:raise ValueError("Set TEXTENGINE_WORKSPACE to an existing authorized directory.")
    store=Workspace(root)
    server=MCPServer("TextEngine", instructions="Native TextEngine authoring in one configured workspace. Python execution only. R uses equivalent public constructors and native portable files. Inspect before updating; pass the current state_digest. File state is NOT an independently mounted browser or native editor revision. Scientific values are supplied strings. No code execution or analytical estimation.")
    read=ToolAnnotations(read_only_hint=True, open_world_hint=False)
    write=ToolAnnotations(read_only_hint=False, destructive_hint=False, open_world_hint=False)
    def call(fn,*args,**kwargs):
        try:return fn(*args,**kwargs)
        except (ValueError, TypeError, OSError, RecursionError) as error:
            raise ToolError(json.dumps({"ok":False,"error":str(error),"guidance":recovery(error)})) from error

    @server.tool(annotations=read)
    def discover_capabilities(task: str = "", limit: int = 5) -> dict:
        """Find supported rich-text workflows, public operations and a short example id."""
        return call(capabilities,task,limit)

    @server.tool(annotations=read)
    def get_parameters(operation: str) -> dict:
        """Inspect exact installed public arguments, defaults, help and R help entry."""
        return call(parameters,operation)

    @server.tool(annotations=read)
    def get_example(example_id: Literal["scientific","edit","format","persistence","embedding","refusal"]) -> dict:
        """Return one bounded constructor/edit example, not an entire manual."""
        return call(example,example_id)

    @server.tool(annotations=write)
    def create_component(filename: str, spec: ConstructorCall) -> dict:
        """Construct and Save a NEW native .json file. Spec is {constructor:'Text', arguments:{content:[strings or constructor records], id, title, named Params}}. Every record uses constructor/arguments; unknown arguments refuse."""
        return call(store.create,filename,spec.model_dump())

    @server.tool(annotations=read)
    def inspect_component(filename: str, target: str | None = None, query: str | None = None, limit: int = 20, include_document: bool = False) -> dict:
        """Open a native file, list/find stable nodes and digest. target returns that exact node. Default summaries are bounded. include_document returns explicit full native readback for Save-as/host exchange; retained files are not live DOM."""
        return call(store.inspect,filename,target,query,limit,include_document)

    @server.tool(annotations=write)
    def update_component(filename: str, expected_digest: str, target: str | None = None, content: ConstructorCall | None = None, action: Literal["replace","before","after","remove","move"] = "replace", before: str | None = None, configuration: list[ConstructorCall] | None = None) -> dict:
        """Call public Update then native Save under a file guard. Node edits preserve target identity. Configuration is a list of complete named Params constructor records; do not mix it with node edits. No full-document resend is required."""
        return call(store.update,filename,expected_digest,target,content.model_dump() if content else None,action,before,[x.model_dump() for x in configuration] if configuration is not None else None)

    @server.tool(annotations=read)
    def validate_component(spec: ConstructorCall) -> dict:
        """Construct and validate without writing; returns compact public Inspect metadata."""
        return call(lambda:store.summary(construct(spec.model_dump())))

    @server.tool(annotations=write)
    def save_component(filename: str, document: dict, expected_digest: str | None = None) -> dict:
        """Validate and Save a native version-3 browser/host readback. A preexisting file requires its digest. No alternative document format is stored."""
        return call(store.write,filename,document,expected_digest)

    @server.tool(annotations=write)
    def export_component(filename: str, output: str, expected_digest: str, mode: Literal["standalone","fragment","assets"] = "standalone", include_assets: bool | None = None) -> dict:
        """Open the guarded file and write fresh .html: standalone uses Export, fragment uses Render, assets uses Assets. include_assets controls fragments only. Host owns assembly and live mount."""
        return call(store.export,filename,output,expected_digest,mode,include_assets)

    @server.tool(annotations=read)
    def explain_error(message: str) -> dict:
        """Explain a known refusal; preserve unknown messages without inventing a cause."""
        from textengine.agent.interface import explain_error as explain
        return explain(message)

    @server.resource("textengine://contract")
    def contract() -> str:
        """Stable agent and scientific boundaries."""
        return json.dumps({"wire":"constructor/arguments are calls to public constructors, not a persistence format","files":"native TextEngine version 3","workspace":"host configured; simple filenames only; no links or traversal","scientific":"exact supplied strings, units and uncertainty; no estimation","updates":"public Update; file digest guard is not a native browser revision","integration":"Assets once, or AssetParams for the fonts a document uses; Render(assets=False). Await TextEngineRuntime.whenReady before focusing an editor. Browser handles and events remain host-owned","language":"MCP executes Python; installed R public API and portable files verified separately"})

    @server.prompt()
    def edit_existing_component() -> str:
        """A short safe authoring workflow; does not authorize a write."""
        return "Discover the task; inspect the target file and stable node; read the relevant signature; use update_component with the current state_digest; inspect exact affected values; export only if requested. Never infer scientific values."
    return server


def main():
    build_server().run()

if __name__ == "__main__":main()
