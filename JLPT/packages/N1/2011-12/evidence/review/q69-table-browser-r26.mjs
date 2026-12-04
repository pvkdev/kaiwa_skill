import {reviewBundle} from '../../harumi-probe-bundle.mjs';
import fs from 'node:fs/promises';
import path from 'node:path';import http from 'node:http';
import {createRequire} from 'node:module';import {fileURLToPath,pathToFileURL} from 'node:url';
const base=path.dirname(fileURLToPath(import.meta.url)),root=path.resolve(base,'../../../../../'),fe=path.resolve(process.argv[2]);
const req=createRequire(path.join(fe,'package.json'));
const {chromium}=createRequire(path.join(process.argv[3],'package.json'))('playwright');
const virtual=`import React from 'react';import {createRoot} from 'react-dom/client';import {flushSync} from 'react-dom';import {NextIntlClientProvider} from 'next-intl';
import {ExamQuestionPaper} from '@/components/admin/jlpt-exams/ExamQuestionPaper';
import {getExamRows,getSharedQuestionRange} from '@/lib/exam/jlptExamAttempt';
import main from '/messages/vi.json';import msgs from '/messages/jlptExamPractice.vi.json';
const mount=document.getElementById('mount'),app=createRoot(mount);const messages={...main,JlptExamPractice:msgs};
window.runPaper=(x,slug)=>{
 for(const sec of ['mojigoi','bunpou','dokkai','choukai'])if(!x.content[sec])x.content[sec]={mondais:[]};
 const rows=getExamRows(x.content);const errors=[],notes=[],fallbacks=[];let tested=0;
 for(const [i,row] of rows.entries()){const q=row.question;try{
  const props={row,examSlug:slug,metadata:x.annotations,questionRange:getSharedQuestionRange(rows,i),onSelect:()=>{}};
  const render=(review)=>flushSync(()=>app.render(React.createElement(NextIntlClientProvider,{locale:'vi',timeZone:'Asia/Tokyo',messages},React.createElement(ExamQuestionPaper,{...props,review,key:q.id+(review?'S':'Q')}))));
  const check=(val,msg)=>{if(!val)throw Error(msg)};
  render(false);
  check(mount.querySelectorAll('input[type=radio]').length===q.choices.length,'radio count');check(!mount.querySelector('details,button[aria-expanded],div[lang=vi]'),'review content in attempt');
  render(true);const choices=Array.from(mount.querySelectorAll('[role=listitem]'));check(choices.length===q.choices.length,'result choice count');
  const k=q.choices.findIndex(c=>c.id===q.correctChoiceId);check(k>=0&&choices[k].querySelector('.sr-only')?.textContent===msgs.correctChoice,'correct key feedback');
  const button=mount.querySelector('button[aria-expanded]');check(button,'translation toggle');
  flushSync(()=>button.click());check(button.getAttribute('aria-expanded')==='true','translation toggle closed');
  const translated=document.getElementById(button.getAttribute('aria-controls'));const textual=q.prompt.textVi||q.translationVi;
  if(textual)check(translated?.textContent.trim()&&translated.textContent.trim()!==msgs.noTranslation,'empty VI prompt');
  else if(q.prompt.text)fallbacks.push(q.id);
  if(q.id==='e621ca15-d5ca-545e-bba5-c5a3356c2535')check(translated?.querySelectorAll('table').length===1&&translated?.querySelectorAll('table thead th').length===4&&translated?.querySelectorAll('table tbody tr').length===4,'q69 Vietnamese four-column table');
  for(const [j,c] of q.choices.entries()){
   if(c.textVi && c.textVi.trim().normalize('NFKC')!==String(j+1))check(choices[j].querySelector('[lang=vi]')?.textContent.trim(),'empty choice VI '+c.id);
   if(x.annotations.fields.some(f=>f.targetId===q.id&&f.runId==='N3-2015-07-vocabulary-glosses'&&f.fieldPointer==='/choices/'+j+'/textVi'))
    check(choices[j].querySelector('[lang=vi]')?.textContent.trim()===c.textVi.trim(),'incorrect glossary text '+c.id);
  }
  const disclosure=Array.from(mount.querySelectorAll('details')).find(d=>d.querySelector('summary')?.textContent.includes(msgs.explanation));
  check(disclosure,'explanation toggle');
  flushSync(()=>{disclosure.open=true;disclosure.dispatchEvent(new Event('toggle'));});
  check(disclosure.querySelector('div')?.textContent.trim()&&!(disclosure.textContent.includes(msgs.noExplanation)),'missing explanation');
  const noteText=s=>s.normalize('NFKC').replace(/[^\\p{L}\\p{N}]/gu,'');
  for(const field of ['vocabNotes','grammarNotes']){
   const note=q[field];if(typeof note==='string'&&note.trim()){
    check(noteText(disclosure.textContent).includes(noteText(note)),'missing displayed '+field);notes.push(q.id);
   }
  }
  tested++;
 }catch(e){errors.push([q.id,row.section,row.number,String(e)]);}}
 return {expected:rows.length,tested,errors,notes,fallbacks};};`;
const jsx=path.join(fe,'__review_paper__.tsx');const js=await reviewBundle(fe,async()=>{const {build}=await import(pathToFileURL(req.resolve('vite')).href);return await build({root:fe,configFile:false,logLevel:'error',resolve:{alias:{'@':path.join(fe,'src')}},define:{'process.env.NODE_ENV':'"production"','process.env':'{}'},plugins:[{name:'paper',resolveId(i){if(i==='paper')return jsx},load(i){if(i===jsx)return virtual}}],build:{write:false,minify:true,rollupOptions:{input:'paper',output:{inlineDynamicImports:true}}}});
});
const server=http.createServer((rq,rs)=>{if(rq.url==='/'){rs.setHeader('Content-Type','text/html');rs.end('<div id="mount"></div><script type="module" src="/app.js"></script>')}else if(rq.url==='/app.js'){rs.setHeader('Content-Type','text/javascript');rs.end(js)}else{rs.writeHead(404);rs.end()}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const origin='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,args:['--disable-background-networking']});const page=await browser.newPage();await page.route('**/*',r=>r.request().url().startsWith(origin+'/')?r.continue():r.abort());
const extra=process.argv[5],out=[];try{
 await page.goto(origin);await page.waitForFunction(()=>typeof window.runPaper==='function');
 const index=JSON.parse(await fs.readFile(path.join(base,'../../release-prep-index.json'))).periods;
 for(const r of index.filter(r=>!process.argv[4]||process.argv[4].includes(r.level+'-'+r.period))){
  const bytes=await fs.readFile(extra?path.join(extra,'packages',r.level,r.period,'package.json'):path.join(root,r.package));const pkg=JSON.parse(bytes);const {createHash}=await import('node:crypto');const sha=createHash('sha256').update(bytes).digest('hex');
  const key=r.level+'-'+r.period;const check=await page.evaluate(([x,k])=>window.runPaper(x,'vnjpclub-'+k.toLowerCase()),[pkg,key]);
  out.push({key,sha256:sha,...check});if(check.errors.length)console.log(key,check.errors.length,check.errors[0]);if(out.length===2&&out.every(v=>v.tested===0))break;
 }
}finally{await browser.close();server.closeAllConnections();server.close();if(out.length)await fs.writeFile(path.join(base,'q69-table-browser-r26.json'),JSON.stringify(out,null,2)+'\n');console.log(out.length,'periods,',out.reduce((s,r)=>s+r.tested,0),'questions verified');}
