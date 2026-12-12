"""Bounded installed retained-update workload; no cross-language speed claim."""
from pathlib import Path
import json,sys,time
import textengine as te
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
d=te.Text(*[te.Paragraph("Node "+str(i),id="p"+str(i)) for i in range(1,21)],te.Metric("Exact","1.0000000000000002",unit="m",uncertainty="supplied",source="owner",id="exact"),te.Metric("Zero","-0",id="zero"),id="performance")
before=te.Inspect(d)["document"];start=time.perf_counter()
for i in range(1,201):d=te.Update(d,"p10",te.Paragraph("Update "+str(i)))
seconds=time.perf_counter()-start
assert d["id"]==before["id"]
assert [n for n in d["content"]["content"] if n["attrs"]["id"]!="p10"]==[n for n in before["content"]["content"] if n["attrs"]["id"]!="p10"]
te.Save(d,out/"python-performance.json");assert te.Open(out/"python-performance.json")==d
print(json.dumps({"updates":200,"nodes":22,"seconds":seconds,"unrelated_exact":True,"scope":"retained Python Update loop, no browser paint or general performance claim"}))
