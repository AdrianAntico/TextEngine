from pathlib import Path
import inspect,re
import textengine

ROOT=Path(__file__).resolve().parents[1]

def test_current_component_docs_assets_and_signatures():
    readme=(ROOT/"README.md").read_text(encoding="utf-8")
    assert readme.count("<details")==readme.count("</details>")==8
    for target in re.findall(r"\]\(([^)]+)\)",readme):
        if target.startswith(("https:","#")):continue
        path=ROOT/target
        assert path.is_file(),target
        if path.suffix==".png":assert path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    api=(ROOT/"docs/API.md").read_text(encoding="utf-8")
    for name in textengine.__all__:
        assert name+str(inspect.signature(getattr(textengine,name))) in api,name
    assert "Placeholder(" not in readme+api
    assert "navigation=" not in readme+api
    assert 'version 2' in (ROOT/"docs/ARCHITECTURE.md").read_text(encoding="utf-8").lower()
