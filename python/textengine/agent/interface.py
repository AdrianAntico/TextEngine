"""Data-only constructor calls and native-file editing; no second document model."""
from __future__ import annotations
from contextlib import contextmanager
from copy import deepcopy
from hashlib import sha256
import inspect
import json
from pathlib import Path
import re
import os
import tempfile
import textengine as te

MAX_BYTES = 2_000_000
MAX_NODES = 1000
CONSTRUCTORS = tuple(n for n in te.__all__ if n not in {
    "Assets", "Render", "Update", "Inspect", "Save", "Open", "Export", "AddToSlide", "Discover",
})
ROUTES = (
    ("construct", "Construct formatted components", "Text Paragraph Heading Span List Quote", "scientific"),
    ("scientific", "Preserve exact metrics and supplied uncertainty", "Metric value signed zero precision units source uncertainty", "scientific"),
    ("edit", "Find replace insert remove or reorder a stable node", "Inspect Update target before after remove move text", "edit"),
    ("format", "Apply typography and targeted formatting", "StyleParams TypographyParams FontAxisParams font color bold gradient", "format"),
    ("theme", "Configure component theme and editing controls", "ThemeParams EditorParams AnimationParams ink paper", "format"),
    ("persist", "Save reopen and export a native component", "Save Open Export file json html browser readback", "persistence"),
    ("slides", "Export editable PowerPoint text", "AddToSlide Export PptxFrameParams SlideExportParams SlideTargetParams pptx", "persistence"),
    ("embed", "Embed independent components with shared assets", "Assets Render host lifecycle events live revision Destroy", "embedding"),
    ("refusal", "Diagnose invalid or unsupported requests", "error invalid unknown unsupported javascript estimate round security", "refusal"),
)
EXAMPLES = {
    "scientific": {"constructor": "Text", "arguments": {"id": "study", "content": [
        {"constructor": "Heading", "arguments": {"content": "Supplied observation", "id": "heading"}},
        {"constructor": "Paragraph", "arguments": {"content": "Prepared, not estimated.", "id": "note"}},
        {"constructor": "Metric", "arguments": {"label": "Measurement", "value": "1.0000000000000002", "unit": "m", "uncertainty": "supplied +/-0.01", "source": "owner", "id": "metric"}},
        {"constructor": "Metric", "arguments": {"label": "Zero", "value": "-0", "id": "zero"}},
    ]}},
    "edit": {"target": "note", "content": {"constructor": "Paragraph", "arguments": {"content": "Revised explanation"}}, "action": "replace"},
    "format": {"configuration": [{"constructor": "ThemeParams", "arguments": {"mode": "ink"}}, {"constructor": "TypographyParams", "arguments": {"font_size": 20}}]},
    "persistence": {"python": "Save(component, 'study.json'); restored = Open('study.json'); Export(restored, 'study.html')", "r": "Save(component, 'study.json'); restored <- Open('study.json'); Export(restored, 'study.html')"},
    "embedding": {"python": "host_assets = Assets(); first = Render(Text('First'), assets=False); second = Render(Text('Second'), assets=False)", "r": "host_assets <- Assets(); first <- Render(Text('First'), assets=FALSE); second <- Render(Text('Second'), assets=FALSE)", "boundary": "Host owns mounted handles, actual browser revisions, transport and storage; MCP does not control an unrelated browser."},
    "refusal": {"invalid": {"constructor": "Metric", "arguments": {"label": "Value", "value": 1.2}}, "recovery": "Supply the exact value as a string; do not infer uncertainty or convert it through float."},
}

class AgentError(ValueError):
    def __init__(self, code, detail):
        self.code = code
        super().__init__(code + ": " + detail)


def _json(value):
    try:
        raw = json.dumps(value, allow_nan=False, ensure_ascii=True).encode("utf8")
    except (ValueError, TypeError, RecursionError) as error:
        raise AgentError("DATA_ONLY", "Use finite JSON values, never executable objects.") from error
    if len(raw) > MAX_BYTES:
        raise AgentError("LIMIT", "Input exceeds the 2 MB agent boundary; use direct package APIs for larger content.")
    return raw


def capabilities(task="", limit=5):
    if not isinstance(task, str) or len(task) > 1000 or type(limit) is not int or not 1 <= limit <= 8:
        raise AgentError("QUERY", "Use a short task string and limit from 1 to 8.")
    terms=set(re.findall(r"[a-z]+", task.lower()))
    found=[]
    for ident, title, words, sample in ROUTES:
        score=len(terms & set(re.findall(r"[a-z]+", (title+' '+words).lower())))
        if not terms or score:
            found.append({"id": ident, "title": title, "operations": [word for word in words.split() if word in te.__all__], "example": sample, "score": score})
    found.sort(key=lambda x: -x["score"])
    return {"matches": found[:limit], "transport": "Python MCP; R uses equivalent public APIs and portable version-3 files", "limits": {"bytes": MAX_BYTES, "nodes": MAX_NODES}, "state": "retained file, not a live browser"}


def parameters(operation):
    if operation not in te.__all__:
        raise AgentError("OPERATION", "Use Discover() or a named public TextEngine operation.")
    fn=getattr(te, operation);sig=inspect.signature(fn)
    return {"operation": operation, "signature": str(sig), "description": inspect.getdoc(fn), "parameters": [
        {"name": p.name, "kind": p.kind.name, "required": p.default is inspect.Parameter.empty and p.kind not in (p.VAR_POSITIONAL,p.VAR_KEYWORD), "default": None if p.default is inspect.Parameter.empty else p.default}
        for p in sig.parameters.values()
    ], "R_help": "?"+operation, "R_execution": "Not executed by this Python transport."}


def example(example_id):
    if example_id not in EXAMPLES:
        raise AgentError("EXAMPLE", "Choose "+", ".join(EXAMPLES))
    return deepcopy(EXAMPLES[example_id])


def explain_error(message):
    text=str(message)
    rules=[
        ("SLIDES_UNAVAILABLE", "Install textengine-py[slides] and retry. R uses TEXTENGINE_PYTHON when it is set."),
        ("SLIDES_TEXT_OVERFLOW", "Give the frame more room or shorten the component. TextEngine does not shrink type to fit."),
        ("SLIDES_FRAME", "Use PptxFrameParams with integer EMU values: left and top are zero or positive, and width and height are greater than zero."),
        ("SLIDES_TEXT_XML", "Remove control characters from the text. Slide text is stored as XML."),
        ("SLIDES_TARGET", "Pass a live Slide from the slides extra, or SlideTargetParams for an existing deck and zero-based slide index."),
        ("SLIDES_PICTURE_REQUIRED", "Supply SlideExportParams picture with a PNG from TextEngine's renderer, or remove the unmapped image."),
        ("SLIDES_UNSUPPORTED", "That part has no native slide object. Use fallback picture with a PNG, or omit the part."),
        ("STALE", "Reinspect the file and pass its current state_digest; no change was written."),
        ("PATH", "Use a simple .json or .html filename inside the configured workspace. Links and traversal refuse."),
        ("EXISTS", "Use a new filename, or inspect the existing component before a guarded update."),
        ("Unresolved citation", "Keep the referenced node while a citation points to it. If removal is intended, first replace the referencing paragraph to remove the citation."),
        ("Incomplete text mark", "Use Link for a link with its URL, or Span with typed StyleParams; do not omit semantic attributes."),
        ("Unknown target", "Inspect node ids and pass an existing stable target to Update."),
        ("Unknown operation", "Call Discover() or get_parameters for a supported operation."),
        ("decimal", "Metric.value must be exact supplied decimal text, including -0; do not estimate or round."),
        ("ARGUMENT", "Inspect the constructor signature; only its named arguments are accepted."),
        ("Invalid", "Inspect the named Params signature and supported value constraints; failed requests are not saved."),
        ("LOCKED", "Another cooperating writer is active. Retry after it finishes; do not remove its lock."),
        ("CONSTRUCTOR", "Use a public content or Params constructor; raw native dictionaries and executable calls refuse."),
    ]
    for token, advice in rules:
        if token.lower() in text.lower():return {"known": True, "message": text, "recovery": advice}
    return {"known": False, "message": text, "recovery": "Keep the original package error. Use get_parameters and a supported example; no cause is invented."}


def construct(spec):
    """Resolve only allowlisted public constructor calls, with exact named arguments."""
    _json(spec);count=0
    def build(value, depth=0):
        nonlocal count
        if depth > 30:raise AgentError("LIMIT", "Constructor nesting exceeds 30.")
        if isinstance(value, list):return [build(x, depth+1) for x in value]
        if not isinstance(value, dict):return value
        count+=1
        if count > MAX_NODES:raise AgentError("LIMIT", "At most 1000 constructor records per request.")
        if set(value)!={"constructor", "arguments"} or value["constructor"] not in CONSTRUCTORS or not isinstance(value["arguments"],dict):
            raise AgentError("CONSTRUCTOR", "Use {constructor: public name, arguments: named values}; native node dictionaries refuse.")
        name=value["constructor"];fn=getattr(te,name);args={k:build(v,depth+1) for k,v in value["arguments"].items()}
        try:
            if name=="Text":
                content=args.pop("content",[])
                if not isinstance(content,list):raise AgentError("ARGUMENT", "Text content is an ordered array.")
                inspect.signature(fn).bind(*content,**args);return fn(*content,**args)
            inspect.signature(fn).bind(**args);return fn(**args)
        except TypeError as error:raise AgentError("ARGUMENT", str(error)) from error
    return build(spec)


class Workspace:
    """Native files under one host-authorized directory; no global document registry."""
    def __init__(self, root):
        self.root=Path(root).resolve(strict=True)
        if not self.root.is_dir():raise AgentError("PATH", "Workspace must be an existing directory.")

    def path(self, filename, extension="json"):
        if not isinstance(filename,str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,63}\."+extension,filename):
            raise AgentError("PATH", "Only a simple workspace ."+extension+" filename is accepted.")
        if filename.split(".")[0].upper() in {"CON","PRN","AUX","NUL",*["COM"+str(i) for i in range(1,10)],*["LPT"+str(i) for i in range(1,10)]}:
            raise AgentError("PATH", "Reserved device names refuse.")
        path=self.root/filename
        if path.is_symlink() or path.resolve().parent!=self.root:
            raise AgentError("PATH", "File links and traversal are forbidden.")
        return path

    @contextmanager
    def lock(self, path):
        lock=path.with_suffix(path.suffix+".lock")
        try:fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
        except FileExistsError as error:raise AgentError("LOCKED", "A writer lock exists; no file was changed.") from error
        try:yield
        finally:os.close(fd);lock.unlink()

    def read(self, filename):
        path=self.path(filename)
        if not path.is_file():raise AgentError("PATH", "Component file does not exist in the workspace.")
        if path.stat().st_size>MAX_BYTES:raise AgentError("LIMIT", "Component exceeds agent file boundary.")
        raw=path.read_bytes()
        # Open's duplicate-key and native validation are authoritative.
        document=te.Open(path)
        if path.read_bytes()!=raw:raise AgentError("STALE", "File changed while opening; retry inspection.")
        return document,sha256(raw).hexdigest()

    def summary(self, document, filename=None, digest=None):
        info=te.Inspect(document)
        return {"id":info["id"],"title":info["title"],"nodes":info["nodes"][:20],"node_count":len(info["nodes"]),"filename":filename,"state_digest":digest,"state":"retained file; not mounted editor revision"}

    def write(self, filename, document, expected_digest=None):
        _json(document);document=te.Open(document);path=self.path(filename)
        with self.lock(path):
            if path.exists():
                if expected_digest is None:raise AgentError("EXISTS", "Use update_component with the current state_digest.")
                if sha256(path.read_bytes()).hexdigest()!=expected_digest:raise AgentError("STALE", "File differs from expected_digest.")
            elif expected_digest is not None:raise AgentError("STALE", "Expected file no longer exists.")
            fd,temp=tempfile.mkstemp(prefix=".textengine-",suffix=".json",dir=self.root);os.close(fd)
            try:
                te.Save(document,temp)
                if Path(temp).stat().st_size>MAX_BYTES:raise AgentError("LIMIT", "Saved component exceeds agent boundary.")
                os.replace(temp,path)
            finally:
                if Path(temp).exists():Path(temp).unlink()
        return self.summary(document,filename,sha256(path.read_bytes()).hexdigest())

    def create(self, filename, spec):
        document=construct(spec)
        if not isinstance(document,dict) or document.get("format")!="TextEngine":raise AgentError("CONSTRUCTOR", "create_component requires Text.")
        return self.write(filename,document)

    def inspect(self, filename, target=None, query=None, limit=20, include_document=False):
        if type(limit) is not int or not 1<=limit<=100:raise AgentError("QUERY", "Inspection limit is 1 to 100.")
        if target is not None and (not isinstance(target,str) or not target):raise AgentError("QUERY", "target must be a nonempty stable id.")
        if query is not None and (not isinstance(query,str) or len(query)>1000):raise AgentError("QUERY", "query must be text of at most 1000 characters.")
        if type(include_document) is not bool:raise AgentError("QUERY", "include_document must be boolean.")
        document,digest=self.read(filename);info=self.summary(document,filename,digest);nodes=[]
        def walk(node):
            ident=node.get("attrs",{}).get("id")
            if ident and (not target or target==ident):
                text=json.dumps(node,ensure_ascii=False)
                if not query or query.casefold() in text.casefold():nodes.append(node)
            for child in node.get("content",[]):walk(child)
        walk(document["content"])
        if target and not nodes:raise AgentError("TARGET", "Unknown target "+str(target))
        info["nodes_total"]=info["node_count"];info["nodes"]=te.Inspect(document)["nodes"][:limit]
        info["matches"]=[deepcopy(n) if target else {"id":n["attrs"]["id"],"type":n["type"]} for n in nodes[:limit]]
        info["truncated"]=len(nodes)>limit or info["nodes_total"]>limit
        if include_document:info["document"]=deepcopy(document)
        return info

    def update(self, filename, expected_digest, target=None, content=None, action="replace", before=None, configuration=None):
        document,digest=self.read(filename)
        if digest!=expected_digest:raise AgentError("STALE", "Reinspect before editing.")
        kwargs={}
        for item in configuration or []:
            name=item.get("constructor") if isinstance(item,dict) else None
            if name not in ("TypographyParams","EditorParams","ThemeParams","StyleParams","AnimationParams") or name in kwargs:raise AgentError("CONSTRUCTOR", "Use each complete component Params record at most once.")
            kwargs[name]=construct(item)
        updated=te.Update(document,target=target,content=construct(content) if content is not None else None,action=action,before=before,**kwargs)
        return self.write(filename,updated,expected_digest)

    def export(self, filename, output, expected_digest, mode="standalone", include_assets=None):
        document,digest=self.read(filename)
        if digest!=expected_digest:raise AgentError("STALE", "Reinspect before exporting.")
        path=self.path(output,"html")
        with self.lock(path):
            if path.exists():raise AgentError("EXISTS", "Export uses a fresh output filename.")
            if mode=="standalone":
                if include_assets is not None:raise AgentError("ARGUMENT", "include_assets applies only to fragment export.")
                te.Export(document,path)
            elif mode=="fragment":
                if include_assets is not None and type(include_assets) is not bool:raise AgentError("ARGUMENT", "include_assets must be boolean.")
                path.write_text(str(te.Render(document,assets=True if include_assets is None else include_assets)),encoding="utf8")
            elif mode=="assets":
                if include_assets is not None:raise AgentError("ARGUMENT", "Asset export has no include_assets setting.")
                path.write_text(str(te.Assets()),encoding="utf8")
            else:raise AgentError("ARGUMENT", "Export mode is standalone, fragment or assets.")
        return {"filename":output,"component_id":document["id"],"bytes":path.stat().st_size,"state_digest":digest,"mode":mode,"assets":"host loads shared Assets before fragments; linked HTTPS images remain external"}
