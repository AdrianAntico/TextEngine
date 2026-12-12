import { Editor } from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import Mathematics from '@tiptap/extension-mathematics';
import CodeBlockLowlight from '@tiptap/extension-code-block-lowlight';
import {createLowlight,common} from 'lowlight';
import 'katex/dist/katex.min.css';
import {createEditor,$getRoot,$createParagraphNode,$createTextNode} from 'lexical';
import {$generateNodesFromDOM,$generateHtmlFromNodes} from '@lexical/html';
import {HeadingNode,QuoteNode,registerRichText} from '@lexical/rich-text';
import {ListNode,ListItemNode} from '@lexical/list';
import {LinkNode} from '@lexical/link';
import {CodeNode,CodeHighlightNode} from '@lexical/code';
import {registerHistory,createEmptyHistoryState} from '@lexical/history';
import {BlockNoteEditor} from '@blocknote/core';
import React from 'react';
import {createRoot} from 'react-dom/client';
import {BlockNoteView} from '@blocknote/mantine';
import '@blocknote/mantine/style.css';
const html=await (await fetch('fixture.html')).text();
const kind=new URLSearchParams(location.search).get('editor')||'tiptap';
document.querySelector('h1').textContent=kind+' / hands-on';
const el=document.querySelector('#editor');
if(kind==='tiptap'){
 const e=new Editor({element:el,extensions:[StarterKit.configure({codeBlock:false}),Mathematics,CodeBlockLowlight.configure({lowlight:createLowlight(common)})],content:html});
 window.candidate={get:()=>e.getJSON(),restore:s=>e.commands.setContent(s),export:()=>e.getHTML(),update:()=>e.commands.insertContentAt(e.state.doc.content.size,{type:'paragraph',content:[{type:'text',text:'Programmatic source note'}]})};
}else if(kind==='lexical'){
 el.contentEditable='true';const e=createEditor({namespace:'comparison',nodes:[HeadingNode,QuoteNode,ListNode,ListItemNode,LinkNode,CodeNode,CodeHighlightNode],onError:e=>{throw e;},theme:{}});
 e.setRootElement(el);registerRichText(e);registerHistory(e,createEmptyHistoryState(),300);
 e.update(()=>{for(const n of $generateNodesFromDOM(e,new DOMParser().parseFromString(html,'text/html'))){$getRoot().append(n.getType()==='text'||n.isInline?.()?$createParagraphNode().append(n):n);}},{discrete:true});
 window.candidate={get:()=>e.getEditorState().toJSON(),restore:s=>e.setEditorState(e.parseEditorState(s)),export:()=>e.getEditorState().read(()=>$generateHtmlFromNodes(e,null)),update:()=>e.update(()=>{$getRoot().append($createParagraphNode().append($createTextNode('Programmatic source note')));},{discrete:true})};
}else{
 const e=BlockNoteEditor.create();e.replaceBlocks(e.document,await e.tryParseHTMLToBlocks(html));
 createRoot(el).render(React.createElement(BlockNoteView,{editor:e,theme:'light'}));
 window.candidate={get:()=>e.document,restore:s=>e.replaceBlocks(e.document,s),export:()=>e.blocksToHTMLLossy(e.document),update:()=>e.insertBlocks([{type:'paragraph',content:'Programmatic source note'}],e.document.at(-1),'after')};
}
window.ready=true;
document.querySelector('#save').onclick=()=>{window.saved=JSON.stringify(candidate.get());document.querySelector('#status').textContent='Saved structured state';};
document.querySelector('#open').onclick=()=>{candidate.restore(JSON.parse(window.saved));document.querySelector('#status').textContent='Reopened';};
document.querySelector('#update').onclick=()=>candidate.update();
