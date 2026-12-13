from pathlib import Path
import inspect,re
import textengine

ROOT=Path(__file__).resolve().parents[1]

def _linked_files(text, root):
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if target.startswith(("https:","http:","#")):continue
        path=root/target.split("#")[0]
        assert path.is_file(),target
        if path.suffix==".png":assert path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")

def test_current_component_docs_assets_and_signatures():
    readme=(ROOT/"README.md").read_text(encoding="utf-8")
    pypi=(ROOT/"python"/"README.md").read_text(encoding="utf-8")
    _linked_files(readme, ROOT)
    pictures=["hero","themes","annual","ratio","witness","protocol","findings","scope","ink","provenance","handover","example"]
    for name in pictures:
        assert f"docs/images/readme/{name}.png" in readme
        assert f"https://raw.githubusercontent.com/AdrianAntico/TextEngine/main/docs/images/readme/{name}.png" in pypi
    assert "dev/examples/readme_gallery.py" in readme
    assert "Export(note, \"rw-briefing.html\")" in readme
    assert "Export(note, \"rw-briefing.html\")" in pypi
    assert "2.2.0" in readme and "2.2.0" in pypi
    assert "pip install textengine-py" in readme and "pip install textengine-py" in pypi
    assert "import as `textengine`" in readme and "import as `textengine`" in pypi
    api=(ROOT/"docs/api/API.md").read_text(encoding="utf-8")
    for name in textengine.__all__:
        assert name+str(inspect.signature(getattr(textengine,name))) in api,name
    assert "Placeholder(" not in readme+pypi+api
    assert "navigation=" not in readme+pypi+api
    in_code=False
    for line in readme.splitlines():
        if line.startswith("~~~") or line.startswith("```"):in_code=not in_code;continue
        if not in_code:assert line.count(chr(96))%2==0,line
    integration=(ROOT/"docs/guides/INTEGRATION.md").read_text(encoding="utf-8")
    assert "Assets(" in integration and "docs/guides/INTEGRATION.md" in readme
    assert 'version 3' in (ROOT/"docs/guides/ARCHITECTURE.md").read_text(encoding="utf-8").lower()

def test_agent_docs_signatures_and_links():
    from textengine.agent import parameters
    agent=(ROOT/"docs/api/AGENT-API.md").read_text(encoding="utf8")
    for name in textengine.__all__:
        assert name+parameters(name)["signature"] in agent
    files=[ROOT/"CONTRIBUTING.md",ROOT/"docs/guides/AGENTS.md",ROOT/"docs/api/AGENT-API.md",*ROOT.glob("skills/textengine/**/*.md")]
    for path in files:
        content=path.read_text(encoding="utf8")
        for target in re.findall(r"\]\(([^)]+)\)",content):
            if not target.startswith(("https:","http:","#")):
                assert (path.parent/target.split("#")[0]).is_file(),(path,target)
    assert "Python only" in (ROOT/"docs/guides/AGENTS.md").read_text(encoding="utf8")
