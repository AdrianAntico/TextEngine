"""Independent native artifact checks of submitted complex-document programs."""
from pathlib import Path
import functools,json,runpy,sys,time
import textengine as te
solution=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=False)
events=[];snapshots=[]
for name in ["Text","Update","Open","Save","Export","Inspect"]:
    fn=getattr(te,name)
    def observe(fn,name):
        @functools.wraps(fn)
        def wrapped(*a,**kw):
            event={"operation":name,"error":False}
            try:
                result=fn(*a,**kw)
                if name=="Update":snapshots.append(result)
                return result
            except Exception as e:event.update(error=True,message=str(e));raise
            finally:events.append(event)
        return wrapped
    setattr(te,name,observe(fn,name))
start=time.perf_counter();sys.argv=[str(solution),str(out)];runpy.run_path(str(solution),run_name="__main__");seconds=time.perf_counter()-start
for name in ["Text","Update","Open","Save","Export","Inspect"]:setattr(te,name,getattr(te,name).__wrapped__)
initial=te.Open(out/"initial.json");final=te.Open(out/"final.json")
def nodes(doc):
    result={}
    def walk(n):
        if "id" in n.get("attrs",{}):result[n["attrs"]["id"]]=n
        for child in n.get("content",[]):walk(child)
    walk(doc["content"]);return result
before=nodes(initial);after=nodes(final);note=after["narrative"]
protocol=[json.loads(x) for x in (out/"protocol.jsonl").read_text(encoding="utf8").splitlines()] if (out/"protocol.jsonl").exists() else []
all_events=events+protocol
if (out/"trace").exists():snapshots += [te.Open(p) for p in (out/"trace").glob("*.json")]
checks={
 "identities":initial["id"]==final["id"]=="study" and set(after)==set(before)|{"zero"} and "temporary" not in after,
 "unrelated_exact":all(before[k]==after[k] for k in ["heading","quote","formula","source-note","reference","code"]),
 "targeted_formatting":note["content"][0]["text"]=="Revised explanation" and any(m["type"]=="bold" for m in note["content"][0]["marks"]) and note["attrs"]["style"]["color"]=="#146C94",
 "exact_science":after["exact"]["attrs"]=={**before["exact"]["attrs"],"value":"9007199254740993.0000000000000002"} and after["zero"]["attrs"]["value"]=="-0",
 "presentation":final["theme"]["mode"]=="ink" and final["typography"]["font_size"]==21,
 "observed_insertion":any("temporary" in nodes(d) for d in snapshots),
 "observed_move":any([n.get("attrs",{}).get("id") for n in nodes(d)["section"]["content"]][:2]==["temporary","narrative"] for d in snapshots if "section" in nodes(d)),
 "actual_citation_refusal":any(x.get("error") and "Unresolved citation" in json.dumps(x) for x in all_events),
 "native_export":final["content"]["content"] and "9007199254740993.0000000000000002" in (out/"final.html").read_text(encoding="utf8"),
}
result={"checks":{k:bool(v) for k,v in checks.items()},"passed":all(checks.values()),"api_calls":len(events),"api_errors":sum(e["error"] for e in events),"MCP_calls":len(protocol),"MCP_errors":sum(e["error"] for e in protocol),"replay_seconds":seconds,"tokens":"not observed","authoring_seconds":"not observed"}
(out/"RESULT.json").write_text(json.dumps(result,indent=2),encoding="utf8");print(json.dumps(result,indent=2))
if not result["passed"]:raise SystemExit(1)
