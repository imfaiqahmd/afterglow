const {chromium}=require('/opt/npm-tools/node_modules/playwright');const path=require('path');const {spawn}=require('child_process');
const FPS=30,TOTAL=10.1,END=9.5,DELAY=0.5;
const slides=process.argv.slice(2).map(Number);
const HELP=`
window.H=(()=>{
 const clamp=x=>Math.min(1,Math.max(0,x));
 const ioC=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, oC=x=>1-Math.pow(1-x,3);
 const bk=x=>{const c1=1.1,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
 const tw=(T,t0,d,e=ioC)=>e(clamp((T-t0)/d));
 const touched=new Map(), html=new Map(), A=[];
 const touch=e=>{if(!touched.has(e))touched.set(e,e.getAttribute('style')||'');return e};
 const wrapWords=el=>{ if(!html.has(el)) html.set(el,el.innerHTML);
  const ws=[];const tr=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);const nodes=[];while(tr.nextNode())nodes.push(tr.currentNode);
  nodes.forEach(n=>{ if(!n.nodeValue.trim())return; if(n.parentElement.closest('svg'))return;
   const frag=document.createDocumentFragment();const parts=n.nodeValue.split(/(\\s+)/);
   parts.forEach(p=>{ if(!p)return; if(/^\\s+$/.test(p)){frag.appendChild(document.createTextNode(p))} else {const s=document.createElement('wd');s.style.position='relative';s.textContent=p;s.className='__w';frag.appendChild(s);ws.push(s)} });
   const pd=getComputedStyle(n.parentElement).display;
   if(/flex|grid/.test(pd)){const w=document.createElement('wd');w.appendChild(frag);n.parentNode.replaceChild(w,n)} else n.parentNode.replaceChild(frag,n)});
  return ws};
 const wrapChars=el=>{ if(!html.has(el)) html.set(el,el.innerHTML);const cs=[];
  const tr=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);const nodes=[];while(tr.nextNode())nodes.push(tr.currentNode);
  nodes.forEach(n=>{ if(!n.nodeValue.trim()||n.parentElement.closest('svg'))return;const frag=document.createDocumentFragment();
   for(const ch of n.nodeValue){const s=document.createElement('wd');s.textContent=ch;frag.appendChild(s);cs.push(s)}
   const pd=getComputedStyle(n.parentElement).display;
   if(/flex|grid/.test(pd)){const w=document.createElement('wd');w.appendChild(frag);n.parentNode.replaceChild(w,n)} else n.parentNode.replaceChild(frag,n)});return cs};
 const api={clamp,ioC,oC,bk,tw,
  tile(el,t0,d=1.1){touch(el);A.push(T=>{const p=tw(T,t0,d);el.style.opacity=p;el.style.translate='0 '+(1-p)*42+'px';el.style.scale=.97+.03*p})},
  rise(el,t0,d=.9,y=20){touch(el);A.push(T=>{const p=tw(T,t0,d);el.style.opacity=p;el.style.translate='0 '+(1-p)*y+'px'})},
  fade(el,t0,d=.9){touch(el);A.push(T=>{el.style.opacity=tw(T,t0,d)})},
  words(el,t0,per=.07,d=.95){const ws=wrapWords(el);ws.forEach(w=>touch(w));A.push(T=>{ws.forEach((w,i)=>{const p=tw(T,t0+i*per,d);w.style.opacity=p;w.style.top=(1-p)*18+'px';w.style.filter=p<1?'blur('+(1-p)*8+'px)':''})})},
  pop(el,t0,d=.8,from=.5){touch(el);A.push(T=>{const p=tw(T,t0,d,bk);const q=tw(T,t0,d*.6,ioC);el.style.opacity=q;el.style.scale=from+(1-from)*p})},
  draw(svg,t0,d=1.0){const sh=[...svg.querySelectorAll('path,circle,rect,line,polyline')];touch(svg);const info=sh.map(s=>{touch(s);let L=0;try{L=s.getTotalLength()}catch(e){}return{s,L,filled:(s.getAttribute('fill')||'')!==''&&s.getAttribute('fill')!=='none'}});
   A.push(T=>{const p=tw(T,t0,d);svg.style.opacity=clamp(p*3);info.forEach(i=>{if(i.filled||!i.L){return}i.s.style.strokeDasharray=i.L;i.s.style.strokeDashoffset=i.L*(1-p)})})},
  clip(el,t0,d=1.2){touch(el);A.push(T=>{const p=tw(T,t0,d);el.style.opacity=clamp(p*4);el.style.clipPath=p>=1?'':'inset(0 0 '+(1-p)*100+'% 0 round 24px)';el.style.scale=.96+.04*p})},
  slideUp(el,t0,d=1.4,y=140){touch(el);A.push(T=>{const p=tw(T,t0,d);el.style.opacity=clamp(p*3);el.style.translate='0 '+(1-p)*y+'px'})},
  typed(el,t0,per=.09){const cs=wrapChars(el);cs.forEach(c=>touch(c));A.push(T=>{cs.forEach((c,i)=>{c.style.opacity=T>=t0+i*per?1:0})});return t0+cs.length*per},
  ring(parent,cx,cy,col,t0,size=120,mx=1.5,d=1.3){const r=document.createElement('div');r.style.cssText='position:absolute;left:'+(cx-size/2)+'px;top:'+(cy-size/2)+'px;width:'+size+'px;height:'+size+'px;border-radius:50%;border:2px solid '+col+';opacity:0;pointer-events:none';r.className='__fx';parent.appendChild(r);
   A.push(T=>{const q=clamp((T-t0)/d);r.style.opacity=q>0&&q<1?Math.sin(Math.PI*Math.pow(q,.5))*(1-q)*.5:0;r.style.transform='scale('+(.4+oC(q)*mx)+')'})},
  custom(f){A.push(f)},
  fly(el,t0,d=1.5,dx=0,dy=120){touch(el);A.push(T=>{const p=tw(T,t0,d);el.style.opacity=clamp(p*3);el.style.translate=(1-p)*dx+'px '+(1-p)*dy+'px'})},
  apply(T){A.forEach(f=>f(T))},
  restore(){touched.forEach((v,e)=>{if(v)e.setAttribute('style',v);else e.removeAttribute('style')});html.forEach((v,e)=>{e.innerHTML=v});document.querySelectorAll('.__fx').forEach(e=>e.style.display='none')},
  hideFx(f){document.querySelectorAll('.__fx').forEach(e=>e.style.display=f?'none':'')}
 };return api})();`;
const CONF={
1:`
 const c=document.getElementById('g1');H.fade(c.querySelector('.gl'),.1,2.2);H.fade(c.querySelector('.lab'),.5);H.fade(c.querySelector('.pg'),.8);
 H.words(c.querySelector('.big'),1.2,.2,1.2);H.rise(c.querySelector('.sub'),3.1,1.1,16);
 const m=c.querySelector('.mw');const sv=m.querySelector('svg');if(sv)H.draw(sv,4.0,1.8);else [...m.querySelectorAll('i')].forEach((d,k)=>H.pop(d,4.0+k*.35,.8));
`,
2:`
 const c=document.getElementById('g2');H.fade(c.querySelector('.gl'),.1,2.2);H.fade(c.querySelector('.lab'),.5);H.fade(c.querySelector('.pg'),.8);
 H.words(c.querySelector('.big'),1.2,.2,1.2);H.rise(c.querySelector('.sub'),3.1,1.1,16);
 const m=c.querySelector('.mw');const sv=m.querySelector('svg');if(sv)H.draw(sv,4.0,1.8);else [...m.querySelectorAll('i')].forEach((d,k)=>H.pop(d,4.0+k*.35,.8));
`,
3:`
 const c=document.getElementById('g3');H.fade(c.querySelector('.gl'),.1,2.2);H.fade(c.querySelector('.lab'),.5);H.fade(c.querySelector('.pg'),.8);
 H.words(c.querySelector('.big'),1.2,.2,1.2);H.rise(c.querySelector('.sub'),3.1,1.1,16);
 const m=c.querySelector('.mw');const sv=m.querySelector('svg');if(sv)H.draw(sv,4.0,1.8);else [...m.querySelectorAll('i')].forEach((d,k)=>H.pop(d,4.0+k*.35,.8));
`,
4:`
 const c=document.getElementById('g4');H.fade(c.querySelector('.gl'),.1,2.2);H.fade(c.querySelector('.lab'),.5);H.fade(c.querySelector('.pg'),.8);
 H.words(c.querySelector('.big'),1.2,.2,1.2);H.rise(c.querySelector('.sub'),3.1,1.1,16);
 const m=c.querySelector('.mw');const sv=m.querySelector('svg');if(sv)H.draw(sv,4.0,1.8);else [...m.querySelectorAll('i')].forEach((d,k)=>H.pop(d,4.0+k*.35,.8));
`,
5:`
 const c=document.getElementById('g5');H.fade(c.querySelector('.gl'),.1,2.2);H.pop(c.querySelector('.logo img'),.4,1.0,.5);H.words(c.querySelector('.logo span'),.7,.1);H.fade(c.querySelector('.pg'),.8);
 H.words(c.querySelector('.big'),1.4,.2,1.2);H.rise(c.querySelector('.sub'),3.3,1.1,16);H.pop(c.querySelector('.pill'),4.3,1.0,.85);
`};
(async()=>{const br=await chromium.launch();
for(const c of slides){
 const p=await br.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
 await p.goto('file://'+path.resolve('grief_carousel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
 await p.evaluate(HELP);
 await p.evaluate(CONF[c]+`; const gr=document.querySelector('#g${c}'); window.TO=gr; const gs=gr.getAttribute('style')||''; window.GS=gs;`);
 const out=`/home/claude/vc2/gr_${c}.mp4`;
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-profile:v','high','-level','4.0','-crf','17','-preset','medium','-g','30','-pix_fmt','yuv420p','-movflags','+faststart',out+'.tmp.mp4']);
 const done=new Promise(r=>ff.on('close',r));const loc=p.locator('#g'+c);
 const N=Math.round(TOTAL*FPS);
 for(let f=0;f<N;f++){
  const t=f/FPS;
  await p.evaluate(([t,END,c,DELAY])=>{ H.apply(((t===0&&c==='1')||t>=END)?99:Math.max(0,t-DELAY)) },[t,END,String(c),DELAY]);
  const buf=await loc.screenshot({type:'jpeg',quality:94});ff.stdin.write(buf);
  if(f%60===30) require('fs').writeFileSync('/home/claude/vc2/gd'+c+'_'+f+'.jpg',buf);
 }
 ff.stdin.end();await done;require('fs').renameSync(out+'.tmp.mp4',out);console.log('done',c,flush=true);await p.close();
}
await br.close()})();
