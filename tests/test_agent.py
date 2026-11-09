from pathlib import Path
from copy import deepcopy
import json, inspect, sys
import pytest
import textengine as te
from textengine.agent import Workspace, construct, capabilities, parameters, example, explain_error


def test_core_import_does_not_require_mcp():
    import subprocess
    p=subprocess.run([sys.executable,"-c","import sys,textengine; assert 'mcp' not in sys.modules; import textengine.agent; assert 'mcp' not in sys.modules"],capture_output=True,text=True)
    assert p.returncode==0,p.stderr


def test_every_public_signature_and_examples():
    for name in te.__all__:
        assert parameters(name)["signature"]==str(inspect.signature(getattr(te,name)))
    assert capabilities("exact metrics uncertainty")["matches"][0]["id"]=="scientific"
    assert capabilities("galactic teleportation")["matches"]==[]
    assert explain_error("unrecognized fault")["known"] is False
    assert explain_error("TEXTENGINE: Invalid decimal")["known"] is True


def test_full_targeted_native_file_lifecycle(tmp_path):
    w=Workspace(tmp_path);first=w.create("study.json",example("scientific"));base=te.Open(tmp_path/"study.json")
    edit=example("edit");s=w.update("study.json",first["state_digest"],**edit)
    changed=te.Open(tmp_path/"study.json")
    assert changed["id"]==base["id"]
    for n in base["content"]["content"]:
        if n["attrs"]["id"]!="note":assert n==next(x for x in changed["content"]["content"] if x["attrs"]["id"]==n["attrs"]["id"])
    with pytest.raises(ValueError,match="STALE"):w.update("study.json",first["state_digest"],**edit)
    s=w.update("study.json",s["state_digest"],target="note",content={"constructor":"Paragraph","arguments":{"id":"extra","content":"temporary"}},action="after")
    s=w.update("study.json",s["state_digest"],target="extra",action="move",before="note")
    assert [n["id"] for n in s["nodes"]][1:3]==["extra","note"]
    s=w.update("study.json",s["state_digest"],target="extra",action="remove")
    s=w.update("study.json",s["state_digest"],**example("format"))
    assert te.Open(tmp_path/"study.json")["theme"]["mode"]=="ink"
    exact=w.inspect("study.json",target="metric")["matches"][0]["attrs"]
    assert exact["value"]=="1.0000000000000002" and exact["unit"]=="m" and exact["uncertainty"]=="supplied +/-0.01"
    assert w.inspect("study.json",target="zero")["matches"][0]["attrs"]["value"]=="-0"
    result=w.export("study.json","study.html",s["state_digest"])
    assert result["bytes"]>1000 and "1.0000000000000002" in (tmp_path/"study.html").read_text(encoding="utf8")
    assert w.inspect("study.json",query="Measurement")["matches"][0]["id"]=="metric"
    assert w.inspect("study.json",limit=1)["truncated"] is True


@pytest.mark.parametrize("spec",[
 {"constructor":"eval","arguments":{}},
 {"constructor":"Metric","arguments":{"label":"x","value":1.2}},
 {"constructor":"Text","arguments":{"content":[],"typo":True}},
 {"type":"paragraph","content":[]},
 {"constructor":"Text","arguments":{"content":[{"constructor":"Paragraph","arguments":{"StyleParams":{"color":"red"}}}]}},
])
def test_bad_constructor_requests_refuse(spec):
    with pytest.raises((ValueError,TypeError)):construct(spec)


@pytest.mark.parametrize("name",["../outside.json","/tmp/outside.json","nested/file.json","CON.json","NUL.json","C:\\outside.json","study.txt"])
def test_paths_refuse(tmp_path,name):
    with pytest.raises(ValueError,match="PATH"):Workspace(tmp_path).create(name,example("scientific"))


def test_failed_native_validation_never_changes_file(tmp_path):
    w=Workspace(tmp_path);s=w.create("study.json",example("scientific"));raw=(tmp_path/"study.json").read_bytes()
    with pytest.raises(ValueError):w.update("study.json",s["state_digest"],target="metric",content={"constructor":"Metric","arguments":{"label":"x","value":1.2}})
    assert (tmp_path/"study.json").read_bytes()==raw
    assert not list(tmp_path.glob("*.lock"))
    with pytest.raises(ValueError):w.write("study.json",te.Open(tmp_path/"study.json"))
    bad=deepcopy(te.Open(tmp_path/"study.json"));bad["evil"]=True
    with pytest.raises(ValueError):w.write("bad.json",bad)
    assert not (tmp_path/"bad.json").exists()
    (tmp_path/"broken.json").write_text('{"version":3,"version":3}',encoding="utf8")
    with pytest.raises(ValueError,match="Duplicate"):w.read("broken.json")


def test_file_link_refuses(tmp_path):
    other=tmp_path/"actual.json";te.Save(te.Text("x"),other)
    try:(tmp_path/"linked.json").symlink_to(other)
    except OSError:pytest.skip("Host does not permit symlinks")
    with pytest.raises(ValueError,match="PATH"):Workspace(tmp_path).read("linked.json")


def test_wire_semantics_use_public_native_constructor():
    spec=example("scientific");document=construct(spec)
    assert document["format"]=="TextEngine" and document["version"]==3
    assert {n["id"] for n in te.Inspect(document)["nodes"]}=={"heading","note","metric","zero"}
    with pytest.raises(ValueError):construct({"constructor":"Text","arguments":{"content":[],"ThemeParams":{"constructor":"ThemeParams","arguments":{"mode":"mars"}}}})

def test_shared_assets_and_fragment_exports(tmp_path):
    from html.parser import HTMLParser
    w=Workspace(tmp_path);state=w.create("study.json",example("scientific"))
    for mode,output,include in [("assets","assets.html",None),("fragment","fragment.html",False)]:
        w.export("study.json",output,state["state_digest"],mode,include)
    class Tags(HTMLParser):
        def __init__(self):super().__init__();self.mounts=0;self.scripts=0
        def handle_starttag(self,tag,attrs):
            a=dict(attrs)
            self.mounts += "data-te-mount" in a
            self.scripts += tag=="script" and a.get("data-textengine-assets")=="runtime"
    parser=Tags();parser.feed((tmp_path/"assets.html").read_text(encoding="utf8")+(tmp_path/"fragment.html").read_text(encoding="utf8"))
    assert parser.mounts==1 and parser.scripts==1
    for kwargs in [{"mode":"unknown"},{"mode":"assets","include_assets":False},{"mode":"fragment","include_assets":"yes"}]:
        with pytest.raises(ValueError):w.export("study.json","invalid.html",state["state_digest"],**kwargs)
        assert not (tmp_path/"invalid.html").exists()
