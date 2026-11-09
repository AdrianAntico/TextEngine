async page => {
 const out=__EVIDENCE__,base=__BASE__,results=[],errors=[],external=[];
 page.on('pageerror',e=>errors.push(e.message));
 page.on('request',r=>{if(/^https?:/.test(r.url())&&!r.url().startsWith(base))external.push(r.url());});
 function assert(x,m){if(!x)throw new Error(m);}
 for(const language of ['python','r']){
  await page.goto(base+(language==='r'?'atmosphere-r.html':'atmosphere.html'));
  await page.waitForFunction(()=>window.textengineReady===true);
  const first=await page.evaluate(()=>{window.engineReference=TextEngine.editor;const d=TextEngine.Inspect().document;return d.content.content.find(n=>n.type==='metric').attrs;});
  assert(first.value==='422.80','Exact value was lost');
  for(const width of [1440,768,390]){
   await page.setViewportSize({width,height:1000});
   await page.locator('#co2').scrollIntoViewIfNeeded();
   assert(await page.locator('#co2').isVisible(),'Metric hidden at '+width);
   const geometry=await page.evaluate(()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,math:document.querySelectorAll('.katex').length,highlight:document.querySelectorAll('.hljs-string').length}));
   assert(geometry.scroll<=geometry.width,'Horizontal page overflow at '+width);
   assert(geometry.math>0&&geometry.highlight>0,'Typesetting/highlighting absent');
   await page.screenshot({path:out+'/'+language+'-'+width+'.png',fullPage:true});
   results.push({language,width,...geometry});
  }
  await page.setViewportSize({width:1440,height:1000});
  await page.locator('a.citation').first().click();
  await page.waitForFunction(()=>location.hash==='#noaa');
  await page.getByRole('button',{name:'Copy text',exact:true}).click();
  await page.waitForFunction(()=>document.querySelector('.te-status').textContent==='Copied text');
  await page.locator('#intro').click();
  await page.waitForFunction(()=>TextEngine.editor.state.doc.resolve(TextEngine.editor.state.selection.from).parent.attrs.id==='intro');
  await page.keyboard.press('End');
  await page.keyboard.type(' Browser-edited context.');
  const typed=await page.locator('#intro').innerText();
  assert(typed.includes('Browser-edited context.'),'Typing incomplete '+language+': '+typed);
  await page.getByRole('button',{name:'Undo',exact:true}).click();
  assert(!await page.locator('#intro').innerText().then(x=>x.includes('Browser-edited context.')),'Undo failed');
  await page.getByRole('button',{name:'Redo',exact:true}).click();
  assert(await page.locator('#intro').innerText().then(x=>x.includes('Browser-edited context.')),'Redo failed '+language+': '+await page.locator('#intro').innerText());
  await page.locator('#co2').click();
  await page.getByRole('textbox',{name:'label',exact:true}).fill('Global atmospheric carbon dioxide / observed');
  await page.getByRole('textbox',{name:'label',exact:true}).press('Tab');
  assert(await page.locator('#co2 figcaption').textContent()==='Global atmospheric carbon dioxide / observed','Inspector update not visible');
  await page.getByRole('button',{name:'Undo',exact:true}).click();
  const changes=await page.evaluate(()=>{
    const before=TextEngine.Inspect().document;
    const index=before.content.content.findIndex(n=>n.attrs.id==='intro');
    const replacement=structuredClone(before.content.content[index]);
    replacement.content[0].text+=' Programmatic targeted context.';
    const result=TextEngine.Update('intro',replacement);
    const inserted={type:'paragraph',attrs:{...replacement.attrs,id:'inserted'},content:[{type:'text',text:'Inserted block'}]};
    TextEngine.Update('intro',inserted,'after');
    TextEngine.Update('inserted',null,'move','units');
    TextEngine.Update('inserted',null,'remove');
    const after=TextEngine.Inspect().document;
    const others=(d)=>d.content.content.filter(n=>n.attrs.id!=='intro');
    let refused=false;const bad=structuredClone(after.content.content.find(n=>n.attrs.id==='co2'));bad.attrs.value=422.8;
    try{TextEngine.Update('co2',bad);}catch(e){refused=true;}
    return {sameEngine:TextEngine.editor===engineReference,otherBlocksEqual:JSON.stringify(others(before))===JSON.stringify(others(after)),refused,unchangedAfterRefusal:JSON.stringify(after)===JSON.stringify(TextEngine.Inspect().document),result};
  });
  assert(changes.sameEngine&&changes.otherBlocksEqual&&changes.refused&&changes.unchangedAfterRefusal,'Transactional continuity failure');
  const summary=page.locator('#methods-section summary');
  await summary.click();
  assert(await page.locator('#methods-section').getAttribute('open')===null,'Disclosure did not close');
  const closed=await page.evaluate(()=>TextEngine.Inspect().document.content.content.find(n=>n.attrs.id==='methods-section').attrs.open);
  assert(closed===false,'Disclosure state not retained');
  await summary.focus();
  await page.keyboard.press('Enter');
  assert(await page.locator('#methods-section').getAttribute('open')!==null,'Keyboard disclosure activation failed');
  await page.getByRole('button',{name:'Theme',exact:true}).click();
  assert(await page.locator('.te-app').getAttribute('data-theme')==='ink','Theme failed');
  await page.evaluate(()=>scrollTo(0,0));
  await page.screenshot({path:out+'/'+language+'-ink.png',fullPage:true});
  const savedPromise=page.waitForEvent('download');
  await page.getByRole('button',{name:'Save',exact:true}).click();
  const saved=await savedPromise;
  const jsonPath=out+'/'+language+'-browser.json';
  await saved.saveAs(jsonPath);
  await page.locator('input[type=file]').setInputFiles(jsonPath);
  await page.waitForFunction(()=>document.querySelector('.te-status').textContent==='Reopened document');
  const reopened=await page.evaluate(()=>({sameEngine:TextEngine.editor===engineReference,undo:TextEngine.editor.can().undo(),metric:TextEngine.Inspect().document.content.content.find(n=>n.type==='metric').attrs,intro:document.querySelector('#intro').innerText}));
  assert(reopened.sameEngine&&!reopened.undo&&reopened.metric.value==='422.80'&&reopened.intro.includes('Programmatic targeted context.'),'Reopen state/history failed');
  const exportPromise=page.waitForEvent('download');
  await page.getByRole('button',{name:'Export HTML',exact:true}).click();
  const exported=await exportPromise;
  await exported.saveAs(out+'/'+language+'-browser.html');
  await page.goto(base+language+'-browser.html');
  await page.waitForFunction(()=>window.textengineReady);
  const fresh=await page.evaluate(()=>({metric:TextEngine.Inspect().document.content.content.find(n=>n.type==='metric').attrs.value,intro:document.querySelector('#intro').innerText,theme:document.querySelector('.te-app').dataset.theme,media:document.querySelector('#reading-guide img').complete&&document.querySelector('#reading-guide img').naturalWidth>0}));
  assert(fresh.metric==='422.80'&&fresh.intro.includes('Programmatic targeted context.')&&fresh.theme==='ink'&&fresh.media,'Fresh standalone reopen failed');
  results.push({language,changes,reopened,fresh});
 }
 assert(errors.length===0,'Uncaught errors: '+errors.join(';'));
 assert(external.length===0,'Unexpected external requests');
 return {results,errors,external};
}
