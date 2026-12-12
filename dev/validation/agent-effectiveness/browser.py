"""Focused real Chrome checks of replayed agent artifacts through Playwright CLI."""
from pathlib import Path
import json,os,subprocess,sys
base=sys.argv[1].rstrip("/");out=Path(sys.argv[2]).resolve();out.mkdir(exist_ok=True)
cli=os.environ["TEXTENGINE_PWCLI"];node=os.environ.get("TEXTENGINE_NODE","node")
code=r"""async page => {
const records=[];
for(const condition of ['api','docs','skill','mcp','combined']){
 const folder=['api','docs','skill'].includes(condition)?'verified-html-parser':'verified';
 await page.goto('BASE/trials/'+condition+'/'+folder+'/embed.html');
 await page.waitForFunction(()=>[...document.querySelectorAll('[data-te-mount]')].length===2&&[...document.querySelectorAll('[data-te-mount]')].every(e=>e.textEngine));
 for(const width of [1100,390]){
  await page.setViewportSize({width,height:850});
  const result=await page.evaluate(()=>{
   const roots=[...document.querySelectorAll('[data-te-mount]')],apis=roots.map(r=>r.textEngine),doc=apis[0].Inspect().document;
   const nodes=Object.fromEntries(doc.content.content.map(n=>[n.attrs.id,n]));
   if(nodes.signal.attrs.value!=='9007199254740993.0000000000000002'||nodes.zero.attrs.value!=='-0')throw Error('Scientific model mismatch');
   if(!roots[0].innerText.includes(nodes.signal.attrs.value)||!roots[0].innerText.includes('-0')||!roots[0].querySelector('.katex'))throw Error('Scientific display missing');
   if(!roots[0].querySelector('[data-id=note] strong'))throw Error('Bold note missing');
   if(document.documentElement.scrollWidth>innerWidth)throw Error('Horizontal overflow');
   if(document.querySelectorAll('[id]').length!==new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size)throw Error('Duplicate DOM ids');
   if(document.querySelectorAll('script[data-textengine-assets=runtime]').length!==1)throw Error('Shared runtime duplicated');
   return {width:innerWidth,ids:apis.map(a=>a.Inspect().document.id),exactValue:nodes.signal.attrs.value,signedZero:nodes.zero.attrs.value,visibleMath:true,sharedAssets:true,noOverflow:true};
  });records.push({condition,...result});
  await page.screenshot({path:'OUT/'+condition+'-'+width+'.png',fullPage:true,animations:'disabled'});
 }
 const edit=await page.evaluate(()=>{
  const roots=[...document.querySelectorAll('[data-te-mount]')],a=roots[0].textEngine,b=roots[1].textEngine,editor=a.editor,view=editor.view,before=a.Inspect().document,other=b.Inspect().document;
  const note=structuredClone(before.content.content.find(n=>n.attrs.id==='note'));note.content[0].text='Browser host update';
  a.Update('note',note);
  const after=a.Inspect().document;
  if(a.editor!==editor||a.editor.view!==view||!roots[0].innerText.includes('Browser host update'))throw Error('Native target update failed');
  for(const n of before.content.content)if(n.attrs.id!=='note'&&JSON.stringify(n)!==JSON.stringify(after.content.content.find(v=>v.attrs.id===n.attrs.id)))throw Error('Unrelated scientific node changed');
  if(JSON.stringify(other)!==JSON.stringify(b.Inspect().document))throw Error('Companion changed');
  a.Open(a.Save());
  if(JSON.stringify(after)!==JSON.stringify(a.Inspect().document)||a.editor!==editor||a.editor.view!==view)throw Error('Native Save/Open changed state or engine');
  return {sameEditor:true,sameView:true,companionExact:true,unrelatedNodesExact:true,saveOpenExact:true,revision:a.Inspect().revision};
 });records.push({condition,edit});
}
// Authored exports default to read-only; enable editing through the public host API.
await page.evaluate(()=>document.querySelector('[data-te-mount]').textEngine.Update(null,{EditorParams:{editable:true,toolbar:true,inspector:true}}));
// Physical native editing after the programmatic host update, with live stable identity.
const root=page.locator('[data-te-mount]').first();
await root.locator('[data-id=note]').click();await page.keyboard.press('End');await page.keyboard.type(' Physical edit.');
await page.waitForFunction(()=>document.querySelector('[data-te-mount]').textEngine.editor.getText().includes('Physical edit.'));
records.push({physicalTyping:true});
return records;
}""".replace("BASE",base).replace("OUT",out.as_posix())
r=subprocess.run([node,cli,"-s=textagent","run-code",code],cwd=out,capture_output=True,text=True,encoding="utf8",errors="replace")
(out/"BROWSER.log").write_text(r.stdout+r.stderr,encoding="utf8")
print(r.stdout);print(r.stderr,file=sys.stderr)
if r.returncode or "### Error" in r.stdout:raise SystemExit(1)
