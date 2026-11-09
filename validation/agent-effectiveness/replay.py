"""Execute a real agent-authored program, recording public calls and checking artifacts."""
from pathlib import Path
import functools,json,runpy,sys,time,traceback
from html.parser import HTMLParser
import textengine as te

solution=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=False)
events=[];depth=0;sequence=0
for name in te.__all__:
    original=getattr(te,name)
    if not callable(original) or isinstance(original,type):continue
    def wrap(fn,name):
        @functools.wraps(fn)
        def measured(*args,**kwargs):
            global depth,sequence
            outer=depth==0;depth+=1;event={"operation":name,"error":False}
            try:
                value=fn(*args,**kwargs)
                if outer and name in {"Text","Update","Open"} and isinstance(value,dict) and value.get("format")=="TextEngine":
                    sequence+=1;folder=out/"trace";folder.mkdir(exist_ok=True);(folder/(str(sequence).zfill(3)+"-api.json")).write_text(json.dumps(value),encoding="utf8")
                return value
            except Exception as error:
                event.update(error=True,message=str(error));raise
            finally:
                depth-=1
                if outer:events.append(event)
        return measured
    setattr(te,name,wrap(original,name))
start=time.perf_counter();status="completed";error=None
try:
    sys.argv=[str(solution),str(out)];runpy.run_path(str(solution),run_name="__main__")
except BaseException as exc:status="failed";error=str(exc);traceback.print_exc()
seconds=time.perf_counter()-start
(out/"api.jsonl").write_text("".join(json.dumps(e)+"\n" for e in events),encoding="utf8")
# Restore observation wrappers before objective checks.
for name in te.__all__:
    obj=getattr(te,name)
    if hasattr(obj,"__wrapped__"):setattr(te,name,obj.__wrapped__)
checks={};details=[]
try:
    d=te.Open(out/"component.json");nodes={n["attrs"]["id"]:n for n in d["content"]["content"]};ids=list(nodes)
    checks["identity"]=d["id"]=="trial" and set(nodes)=={"heading","note","keep","signal","zero","math","code"}
    checks["targeted_text"]=nodes["note"]["content"][0]["text"]=="Verified explanation" and nodes["keep"]["content"][0]["text"]=="Keep this exact." and ids.index("keep")<ids.index("note")
    checks["formatting"]=d["theme"]["mode"]=="ink" and d["typography"]["font_size"]==21 and d["typography"]["line_height"]==1.6 and nodes["note"]["attrs"]["style"]["color"]=="#146C94" and nodes["note"]["attrs"]["style"]["font_weight"]==700 and any(m["type"]=="bold" for m in nodes["note"]["content"][0].get("marks",[]))
    a=nodes["signal"]["attrs"];checks["scientific"]=a["value"]=="9007199254740993.0000000000000002" and a["unit"]=="mV" and a["uncertainty"]=="owner supplied +/-0.2" and a["source"]=="Lab A r7" and nodes["zero"]["attrs"]["value"]=="-0"
    checks["code_math"]=nodes["math"]["attrs"]["latex"]=="x^2" and nodes["code"]["content"][0]["text"]=="raise RuntimeError('not executed')"
    html=(out/"component.html").read_text(encoding="utf8");embed=(out/"embed.html").read_text(encoding="utf8")
    checks["export"]=a["value"] in html and "data-te-mount" in html
    class EmbeddedHTML(HTMLParser):
        def __init__(self):super().__init__();self.mounts=0;self.runtimes=0
        def handle_starttag(self,tag,attrs):
            a=dict(attrs)
            if "data-te-mount" in a:self.mounts+=1
            if tag=="script" and a.get("data-textengine-assets")=="runtime":self.runtimes+=1
    parsed=EmbeddedHTML();parsed.feed(embed)
    checks["embedding"]=parsed.mounts==2 and parsed.runtimes==1
    observed=events[:]
    if (out/"protocol.jsonl").exists():observed += [json.loads(x) for x in (out/"protocol.jsonl").read_text().splitlines()]
    checks["refusal_and_recovery"]=sum(bool(x.get("error")) for x in observed)>=2
    traces=[]
    for p in sorted((out/"trace").glob('*.json')):
        v=te.Open(p)
        if v["id"]=="trial":traces.append(v)
    checks["observed_intermediate_edits"]=any(any(n.get("attrs",{}).get("id")=="temporary" for n in v["content"]["content"]) for v in traces)
except Exception as exc:details.append(str(exc))
protocol=[json.loads(x) for x in (out/"protocol.jsonl").read_text().splitlines()] if (out/"protocol.jsonl").exists() else []
result={"execution":status,"error":error,"checks":checks,"passed":bool(checks) and all(checks.values()) and not details,"details":details,"api_calls":len(events),"api_errors":sum(x["error"] for x in events),"protocol_calls":len(protocol),"protocol_errors":sum(x["error"] for x in protocol),"execution_seconds":seconds,"tokens":"not observed","orchestration_tool_calls":"not observed","response_bytes":sum(len(json.dumps(x.get("response"))) for x in protocol)}
(out/"RESULT.json").write_text(json.dumps(result,indent=2),encoding="utf8");print(json.dumps(result,indent=2))
