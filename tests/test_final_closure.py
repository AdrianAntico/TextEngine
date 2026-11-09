from copy import deepcopy
import pytest
import textengine as te
from textengine.agent import Workspace,example

@pytest.mark.parametrize("value",["\u0661","1\u0662","\uff11","1\n"])
def test_decimal_transport_is_ascii(value):
    with pytest.raises(ValueError,match="decimal"):
        te.Metric("Signal",value)

@pytest.mark.parametrize("kwargs",[
 {"content":te.Paragraph("ignored"),"action":"remove"},
 {"content":te.Paragraph("ignored"),"action":"move","before":"b"},
 {"content":te.Paragraph("next"),"before":"b"},
])
def test_node_actions_never_ignore_supplied_arguments(kwargs):
    d=te.Text(te.Paragraph("a",id="a"),te.Paragraph("b",id="b"));before=deepcopy(d)
    with pytest.raises(ValueError):te.Update(d,"a",**kwargs)
    assert d==before

@pytest.mark.parametrize("mark",[{"type":"link","attrs":{}},{"type":"spanStyle","attrs":{}}])
def test_incomplete_semantic_marks_refuse(mark):
    with pytest.raises(ValueError,match="Incomplete text mark"):
        te.Text(te.Paragraph([{"type":"text","text":"x","marks":[mark]}]))

@pytest.mark.parametrize("mutate",[
 lambda d:d.update(theme=None),
 lambda d:d["content"]["content"][0].update(type=[]),
 lambda d:d["content"]["content"][0].update(marks=1),
])
def test_malformed_native_readbacks_have_package_errors(mutate):
    d=te.Text("x");mutate(d)
    with pytest.raises(ValueError,match="TEXTENGINE:"):te.Open(d)

def test_explicit_native_readback_for_guarded_save_as(tmp_path):
    w=Workspace(tmp_path);state=w.create("initial.json",example("scientific"))
    assert "document" not in w.inspect("initial.json")
    native=w.inspect("initial.json",include_document=True)
    w.write("copy.json",native["document"])
    assert te.Open(tmp_path/"initial.json")==te.Open(tmp_path/"copy.json")
    native["document"]["title"]="caller mutation"
    assert te.Open(tmp_path/"initial.json")["title"]!="caller mutation"
    with pytest.raises(ValueError):w.inspect("initial.json",include_document="yes")

def test_font_transport_matches_native_ascii_syntax():
    for font in ["'Times New Roman'","Source-Sans","Arial,sans-serif"]:
        assert te.Text("x",TypographyParams=te.TypographyParams(font_family=font))["typography"]["font_family"]==font
    with pytest.raises(ValueError):te.Text("x",TypographyParams=te.TypographyParams(font_family="Font"+chr(92)+"Name"))
