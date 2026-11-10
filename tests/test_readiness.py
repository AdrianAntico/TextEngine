"""Keystrokes issued as soon as the public ready signal is true are kept."""
import json
from pathlib import Path
import pytest
from textengine import AssetParams, Assets, EditorParams, Equation, Paragraph, Render, Text

pytest.importorskip("playwright")

WITNESS = "422.79"

def editable(text="Base", ident="edit"):
    return Text(Paragraph(text, id="p"), EditorParams=EditorParams(editable=True), id=ident)

def page(tmp_path, body):
    path = tmp_path / "ready.html"
    path.write_text("<!doctype html><meta charset=\"utf-8\"><body>"+body+"</body></html>", encoding="utf-8")
    return path.as_uri()

def test_ready_signal_accepts_keystrokes_for_every_host_timing(tmp_path):
    from playwright.sync_api import sync_playwright
    docs = {
        "editable": editable(),
        "second": editable("Second", "second"),
        "readonly": Text(Paragraph("Read", id="p"), id="read"),
    }
    assets = str(Assets(Text(Paragraph("Prose", id="p"), id="prose"), AssetParams=AssetParams(fonts="none")))
    script = r"""
const docs = DOCS;
function point(){const root=document.createElement('div');document.body.append(root);return root;}
async function insertNow(api, text){
  if(!api.ready || !api.acceptsInput) throw new Error('typed before the public ready signal');
  const focused=api.focus();
  if(focused!==true || !api.editor.view.hasFocus()) throw new Error('focus did not stick');
  for(const ch of text){if(!document.execCommand('insertText', false, ch)) throw new Error('Character refused: '+ch);}
  await Promise.resolve();
  const got=api.editor.getText();
  if(!got.includes(text)) throw new Error('Lost keystrokes '+JSON.stringify({text, got}));
  return got;
}
const out={};
{
  const root=point();
  const api=TextEngineRuntime.mount(root, docs.editable);
  const live=await TextEngineRuntime.whenReady(root, {acceptsInput:true});
  if(live!==api) throw new Error('immediate handle mismatch');
  out.immediate=await insertNow(live, 'NOW');
}
{
  const root=point();
  const pending=TextEngineRuntime.whenReady(root, {acceptsInput:true});
  await new Promise(resolve=>setTimeout(resolve, 40));
  TextEngineRuntime.mount(root, docs.editable);
  out.delayed=await insertNow(await pending, 'LATE');
}
{
  const root=point();
  const pending=TextEngineRuntime.whenReady(root, {acceptsInput:true});
  const first=TextEngineRuntime.mount(root, docs.editable);
  first.Destroy();
  const second=TextEngineRuntime.mount(root, docs.second);
  const live=await pending;
  if(live!==second || first.ready || !second.ready) throw new Error('navigation resolved a destroyed editor');
  out.navigation=await insertNow(live, 'NAV');
}
{
  const root=point();
  TextEngineRuntime.mount(root, docs.editable).Destroy();
  const pending=TextEngineRuntime.whenReady(root, {acceptsInput:true});
  const again=TextEngineRuntime.mount(root, docs.editable);
  out.remount=await insertNow(await pending, 'REMOUNT');
  if((await pending)!==again) throw new Error('remount promise changed');
}
{
  const root=point();
  const api=TextEngineRuntime.mount(root, docs.editable);
  const live=await TextEngineRuntime.whenReady(root, {acceptsInput:true});
  await insertNow(live, 'SAVE');
  live.Open(live.Inspect().document);
  const reopened=await TextEngineRuntime.whenReady(root, {acceptsInput:true});
  out.reopen=await insertNow(reopened, 'OPEN');
}
{
  const root=point();
  const pending=TextEngineRuntime.whenReady(root, {acceptsInput:true});
  const api=TextEngineRuntime.mount(root, docs.readonly);
  const mounted=await TextEngineRuntime.whenReady(root);
  if(!mounted.ready || mounted.acceptsInput) throw new Error('read-only editor claimed to accept input');
  const before=mounted.editor.getText();
  mounted.focus();
  document.execCommand('insertText', false, 'X');
  await Promise.resolve();
  if(mounted.editor.getText()!==before) throw new Error('read-only stored a keystroke');
  api.Update(null, {EditorParams:{editable:true, toolbar:false, inspector:false}});
  out.promoted=await insertNow(await pending, 'EDIT');
}
out.events=true;
return out;
""".replace("DOCS", json.dumps(docs))
    url = page(tmp_path, assets+"<script>window.run=async()=>{"+script+"};</script>")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome", headless=True)
        browser_page = browser.new_page()
        browser_page.goto(url)
        browser_page.bring_to_front()
        result = browser_page.evaluate("() => window.run()")
        keyboard = browser_page.evaluate("""() => {
          const root=document.createElement('div');document.body.append(root);
          const api=TextEngineRuntime.mount(root, """+json.dumps(editable("Key", "keys"))+""");
          window.keys=api;return api.focus();
        }""")
        assert keyboard is True
        browser_page.keyboard.type(WITNESS, delay=0)
        browser_page.wait_for_function("(text) => window.keys.editor.getText().includes(text)", arg=WITNESS)
        typed = browser_page.evaluate("() => window.keys.editor.getText()")
        browser.close()
    assert result["immediate"].startswith("NOW")
    assert result["delayed"].startswith("LATE")
    assert "NAV" in result["navigation"] and "Second" in result["navigation"]
    assert result["remount"].startswith("REMOUNT")
    assert "SAVE" in result["reopen"] and "OPEN" in result["reopen"]
    assert result["promoted"].startswith("EDIT")
    assert typed.startswith(WITNESS)

def test_document_fonts_match_full_fonts_for_used_notation(tmp_path):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    component = Text(Equation(r"C_{CO_2}=422.79+\frac{\alpha}{2}", id="eq"), EditorParams=EditorParams(editable=True), id="math")
    full_math = Text(Equation(r"\mathbb{R}", id="eq"), id="ams")
    def render(target, params, name):
        path = tmp_path / name
        path.write_text("<!doctype html><meta charset=\"utf-8\"><body>"+str(Render(target, AssetParams=params))+"</body></html>", encoding="utf-8")
        return path.as_uri()
    urls = {
        "note": render(component, AssetParams(fonts="document", formats="woff2"), "note.html"),
        "full": render(component, AssetParams(), "full.html"),
        "ams": render(full_math, AssetParams(), "ams.html"),
        "ams-missing": render(full_math, AssetParams(fonts="document", formats="woff2"), "ams-document.html"),
    }
    # The missing page intentionally uses the note's family set, not the blackboard document.
    note_params_page = tmp_path / "ams-with-note-fonts.html"
    note_css = str(Assets(component, AssetParams=AssetParams(fonts="document", formats="woff2")))
    fragment = str(Render(full_math, assets=False))
    note_params_page.write_text("<!doctype html><meta charset=\"utf-8\"><body>"+note_css+fragment+"</body></html>", encoding="utf-8")
    urls["missing"] = note_params_page.as_uri()
    shots = {}
    checks = {}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome", headless=True)
        browser_page = browser.new_page(viewport={"width": 800, "height": 400}, device_scale_factor=1)
        for name, url in urls.items():
            browser_page.goto(url)
            browser_page.wait_for_function("() => document.querySelector('[data-te-mount]')?.textEngine?.ready===true")
            browser_page.evaluate("() => document.fonts.ready")
            shots[name] = tmp_path / (name+".png")
            browser_page.locator(".katex").first.screenshot(path=str(shots[name]), animations="disabled")
            checks[name] = browser_page.evaluate("""() => {
              const loaded=family=>[...document.fonts].some(face=>face.family.replaceAll('"','')===family && face.status==='loaded');
              return {main:loaded('KaTeX_Main'), ams:loaded('KaTeX_AMS')};
            }""")
        browser.close()
    def pixels(name):
        return Image.open(shots[name]).convert("RGB").tobytes()
    assert pixels("note") == pixels("full")
    assert pixels("ams") == pixels("ams-missing")
    assert pixels("ams") != pixels("missing")
    assert checks["note"]["main"] is True and checks["note"]["ams"] is False
    assert checks["full"]["main"] is True
    assert checks["missing"]["ams"] is False and checks["ams"]["ams"] is True
