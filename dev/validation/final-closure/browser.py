"""Actual native refusal, repeated-update and nested-agent browser checks."""
from pathlib import Path
import os,subprocess,sys
import textengine as te
base=sys.argv[1].rstrip("/");out=Path(sys.argv[2]).resolve()
te.Export(te.Text(te.Paragraph("A",id="a"),te.Paragraph("B",id="b"),te.Metric("Signal","1.0000000000000002",unit="m",uncertainty="supplied",source="owner",id="metric"),EditorParams=te.EditorParams(editable=True,toolbar=True,inspector=True)),out/"final-runtime.html")
te.Export(te.Text(te.Heading("Scope",id="heading"),te.Disclosure("Nested",[te.Paragraph("First",id="first"),te.Paragraph("Second",id="second")],open=True,id="section"),EditorParams=te.EditorParams(editable=True,toolbar=True)),out/"nested-move.html")
code=r"""async page=>{
await page.goto('BASE/final-runtime.html');await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
const result=await page.evaluate(async()=>{
const root=document.querySelector('[data-te-mount]'),a=root.textEngine,original=a.Inspect().document,editor=a.editor,view=editor.view,events=[];
root.addEventListener('textengine:change',e=>events.push({...e.detail}));
let refused=0;const no=(fn)=>{try{fn();}catch(e){if(!e.message.startsWith('TEXTENGINE:'))throw e;refused++;return;}throw Error('Invalid request was admitted');};
no(()=>a.Update('a',original.content.content[0],'remove'));
no(()=>a.Update('a',original.content.content[0],'move','b'));
no(()=>a.Update('a',original.content.content[0],'replace','b'));
no(()=>a.Update(null,{ThemeParams:original.theme},'remove'));
for(const type of ['link','spanStyle']){const bad=structuredClone(original);bad.content.content[0].content[0].marks=[{type,attrs:{}}];no(()=>a.Open(bad));}
const bad=structuredClone(original);bad.content.content[2].attrs.value=String.fromCharCode(1633);no(()=>a.Open(bad));
if(JSON.stringify(original)!==JSON.stringify(a.Inspect().document)||a.Inspect().revision!==0||events.length)throw Error('Refusal mutated component/revision/events');
const start=performance.now();for(let i=1;i<=200;i++){const n=structuredClone(original.content.content[0]);n.content[0].text='Update '+i;a.Update('a',n);}const milliseconds=performance.now()-start;
await new Promise(requestAnimationFrame);
const final=a.Inspect().document;
if(JSON.stringify(final.content.content.slice(1))!==JSON.stringify(original.content.content.slice(1))||a.editor!==editor||a.editor.view!==view||!root.innerText.includes('Update 200'))throw Error('Repeated native update failed');
if(events.length!==200||events.some((e,i)=>e.reason!=='content'||e.revision!==i+1))throw Error('Native event sequence wrong');
a.Destroy();if(root.childNodes.length||root.textEngine)throw Error('Destroy did not release mount');
const restored=TextEngineRuntime.mount(root,final);if(JSON.stringify(restored.Inspect().document)!==JSON.stringify(final))throw Error('Fresh mount lost values');
return {refused,refusalsPreservedStateAndRevision:true,updates:200,nativeTransactionMilliseconds:milliseconds,actualDOM:true,sameEditor:true,sameView:true,unrelatedExact:true,nativeEvents:200,destroyRemountExact:true};
});
await page.goto('BASE/nested-move.html');await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
const originalEditor=await page.evaluate(()=>{window.nestedEditor=document.querySelector('[data-te-mount]').textEngine.editor;return true;});
await page.locator('[data-id=second]').click();await page.getByRole('button',{name:'Move up',exact:true}).click();
const move=await page.evaluate(()=>{const a=document.querySelector('[data-te-mount]').textEngine,d=a.Inspect().document;if(a.editor!==window.nestedEditor||d.content.content.map(n=>n.attrs.id).join('|')!=='heading|section'||d.content.content[1].content.map(n=>n.attrs.id).join('|')!=='second|first')throw Error('Nested Move up escaped its container');return {sameEditor:true,rootPreserved:true,nestedOrder:'second|first'};});
await page.locator('[data-id=second]').click();await page.waitForFunction(()=>{const root=document.querySelector('[data-te-mount]');return root.textEngine.editor.state.selection.$from.parent.attrs.id==='second'&&[...root.querySelectorAll('button')].some(b=>b.textContent==='Move up'&&b.disabled);});if(!(await page.getByRole('button',{name:'Move up',exact:true}).isDisabled()))throw Error('First sibling Move up should be disabled');
const nested=[];
for(const condition of ['api','combined']){
 await page.goto('BASE/'+condition+'-verified/final.html');await page.waitForFunction(()=>document.querySelector('[data-te-mount]')?.textEngine);
 await page.locator('[data-id=section] > summary').click();
 for(const width of [1100,390]){
  await page.setViewportSize({width,height:850});
  const check=await page.evaluate(()=>{
   const root=document.querySelector('[data-te-mount]'),a=root.textEngine,native=a.Inspect().document,ids=[];a.editor.state.doc.descendants(n=>{if(n.attrs.id)ids.push(n.attrs.id);});
   if(!root.innerText.includes('9007199254740993.0000000000000002')||!root.innerText.includes('-0')||!root.querySelector('[data-id=narrative] strong')||!root.querySelector('.katex'))throw Error('Nested scientific content missing');
   if(document.documentElement.scrollWidth>innerWidth)throw Error('Nested overflow');
   const citation=root.querySelector('.citation');if(!document.querySelector(citation.getAttribute('href')))throw Error('Scoped citation target absent');
   return {width:innerWidth,nodes:ids.length,scienceVisible:true,noOverflow:true,citationScoped:true,disclosureOpen:native.content.content[1].attrs.open};
  });nested.push({condition,...check});await page.screenshot({path:'OUT/nested-'+condition+'-'+width+'.png',fullPage:true,animations:'disabled'});
 }
}
return {runtime:result,nestedMove:move,nested};
}""".replace('BASE',base).replace('OUT',out.as_posix())
cli=os.environ['TEXTENGINE_PWCLI'];node=os.environ.get('TEXTENGINE_NODE','node')
p=subprocess.run([node,cli,'-s=textclosure','run-code',code],cwd=out,capture_output=True,text=True,encoding='utf8',errors='replace')
(out/'FINAL-BROWSER.log').write_text(p.stdout+p.stderr,encoding='utf8');print(p.stdout)
if p.returncode or '### Error' in p.stdout:raise SystemExit(1)
