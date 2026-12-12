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
  apply(T){A.forEach(f=>f(T))},
  restore(){touched.forEach((v,e)=>{if(v)e.setAttribute('style',v);else e.removeAttribute('style')});html.forEach((v,e)=>{e.innerHTML=v});document.querySelectorAll('.__fx').forEach(e=>e.style.display='none')},
  hideFx(f){document.querySelectorAll('.__fx').forEach(e=>e.style.display=f?'none':'')}
 };return api})();`;
const CONF={
2:`
 const c=document.getElementById('c2'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [hd,s1,s2,s3,ft]=ts;
 H.tile(hd,.1);H.fade(hd.querySelector('.lab'),.5);H.words(hd.querySelector('h3'),.8,.12);H.fade(hd.querySelector('.pg'),1.2);
 const step=(t,t0,i)=>{H.tile(t,t0);H.fade(t.querySelector('.n'),t0+.4);H.words(t.querySelector('h4'),t0+.6,.1);H.words(t.querySelector('small'),t0+1.0,.06);H.draw(t.querySelector('svg.ic'),t0+.9,1.1)};
 step(s1,1.3);step(s2,3.2);step(s3,5.1);
 const f=s1.querySelector('.field');const fs=[...f.children].filter(x=>x.tagName==='svg');
 H.rise(s1.querySelector('.vis'),2.3,.9,16);
 const cur=f.querySelector('.cur');const te=H.typed(f,2.8,.1);
 H.custom(T=>{cur.style.opacity=T<te+.8?(Math.sin(T*9)>0?1:.15):1});
 const pin=s2.querySelector('.pin');H.fade(s2.querySelector('.vis'),4.1,1.0);
 H.custom(T=>{const p=H.tw(T,4.4,.9,H.oC);pin.style.opacity=H.clamp(p*3);pin.style.translate='0 '+(-(1-p)*70)+'px';const sq=H.tw(T,5.0,.5);pin.style.scale=(.8+.2*H.bk(H.clamp((T-4.4)/.9)))});
 const vis2=s2.querySelector('.vis');H.ring(vis2,138+32,68+32,'#fbbf24',5.2,64,3);H.ring(vis2,138+32,68+32,'#fbbf24',5.45,64,3);
 const nt=s3.querySelector('.note');H.rise(nt,6.0,.9,16);H.words(nt,6.3,.07,.8);
 H.tile(ft,6.9);H.words(ft.querySelector('.foot'),7.3,.09);
`,
3:`
 const c=document.getElementById('c3'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [K,cm,pv,rw]=ts;
 H.tile(K,.1);H.fade(K.querySelector('.feat'),.3,1.3);H.fade(K.querySelector('.lab'),.5);H.words(K.querySelector('h3'),.8,.13);H.words(K.querySelector('p'),1.7,.07);H.fade(K.querySelector('.pg'),1.1);
 H.clip(K.querySelector('.qrb'),2.3,1.3);H.words(K.querySelector('.link'),3.0,.1);H.pop(K.querySelector('.lock'),3.5,.9);
 [...K.querySelectorAll('.av i')].forEach((a,i)=>H.pop(a,3.8+i*.18,.7));
 H.tile(cm,3.0);H.fade(cm.querySelector('.lab'),3.5);H.words(cm.querySelector('h3'),3.7,.1);H.rise(cm.querySelector('.bub'),4.4,1.0,22);H.words(cm.querySelector('.bub'),4.7,.06,.8);
 H.tile(pv,3.6);H.fade(pv.querySelector('.lab'),4.1);H.words(pv.querySelector('h3'),4.3,.1);H.words(pv.querySelector('p'),4.9,.07);
 const pill=[...pv.children].filter(x=>x.style&&x.style.borderRadius==='99px'||(x.getAttribute('style')||'').includes('border-radius:99px'))[0];H.pop(pill,5.3,.9,.8);
 H.tile(rw,5.4);H.pop(rw.querySelector('.ico'),5.9,.9);H.draw(rw.querySelector('.ico svg'),6.1,1.0);H.words(rw.querySelector('h5'),6.2,.1);
`,
4:`
 const c=document.getElementById('c4'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [mu,rl]=ts;
 const st=document.createElement('style');st.textContent='.bar::after{transform-origin:left;transform:scaleX(var(--bp,1))}';document.head.appendChild(st);
 H.tile(mu,.1);H.fade(mu.querySelector('.lab'),.5);H.words(mu.querySelector('h3'),.8,.13);H.words(mu.querySelector('p'),1.9,.07);H.fade(mu.querySelector('.pg'),1.2);
 const pl=mu.querySelector('.pl');H.rise(pl,2.8,1.1,36);H.pop(pl.querySelector('.cv'),3.1,1.0,.8);
 H.words(pl.querySelector('.sp'),3.5,.1);H.words(pl.querySelector('.tt'),3.7,.1);H.words(pl.querySelector('.ar'),4.1,.1);
 const bar=pl.querySelector('.bar');H.fade(bar,3.9,.6);H.custom(T=>{bar.style.setProperty('--bp',H.tw(T,4.3,2.4))});
 H.pop(pl.querySelector('.play'),4.4,.9,.7);H.ring(pl.querySelector('.play'),39,39,'#ffffff',5.1,78,1.1);
 H.tile(rl,4.6);H.fade(rl.querySelector('.lab'),5.0);H.words(rl.querySelector('h3'),5.2,.12);
 [...rl.querySelectorAll('i.o')].forEach((o,i)=>H.pop(o,5.9+i*.2,.8,.5));
 [...rl.querySelectorAll('.pins span')].forEach((s,i)=>H.rise(s,6.6+i*.14,.7,14));
`,
5:`
 const c=document.getElementById('c5'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [D,C,E]=ts;
 H.tile(D,.1);H.fade(D.querySelector('.lab'),.5);H.words(D.querySelector('h3'),.8,.12);H.fade(D.querySelector('.pg'),1.1);
 H.slideUp(D.querySelector('.ph'),1.6,1.6,160);H.rise(D.querySelector('.dl'),3.2,.9,22);
 H.tile(C,1.0);H.fade(C.querySelector('.orb'),1.8,1.6);H.pop(C.querySelector('.core'),2.2,1.2,.4);H.fade(C.querySelector('.lab'),2.8);H.words(C.querySelector('h3'),3.0,.12);H.pop(C.querySelector('.btn'),3.6,1.0,.9);
 H.tile(E,3.4);H.fade(E.querySelector('.lab'),3.9);H.words(E.querySelector('h3'),4.1,.12);H.words(E.querySelector('p'),4.8,.07);
 [...E.querySelectorAll('.nl > div')].forEach((r,i)=>H.rise(r,5.2+i*.3,.9,22));
 [...E.querySelectorAll('.nav > div')].forEach((r,i)=>H.rise(r,6.3+i*.25,.9,22));
`,
6:`
 const c=document.getElementById('c6'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [h,b]=ts;
 H.tile(h,.1);const wv=h.querySelector('.waves');H.custom(T=>{const p=H.tw(T,.3,2.2);wv.style.opacity=.5*p;wv.style.scale=1.1-.1*p});
 H.pop(h.querySelector('.logo img'),.7,1.0,.5);H.words(h.querySelector('.logo span'),1.0,.1);H.fade(h.querySelector('.pg'),1.4);
 const big=h.querySelector('.big');H.words(big,1.9,.16,1.1);
 H.words(h.querySelector('.url'),3.7,.12);
 H.tile(b,4.3);H.pop(b.querySelector('.pill'),4.8,1.0,.85);
 const tx=[...b.querySelector('.pad').children].find(x=>x.tagName==='DIV'&&!x.className);H.words(tx,5.3,.15);
 H.clip(b.querySelector('.qrb'),5.6,1.4);
`};
(async()=>{const br=await chromium.launch();
for(const c of slides){
 const p=await br.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
 await p.goto('file://'+path.resolve('carousel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
 await p.evaluate(HELP);
 await p.evaluate(CONF[c]+`; const gr=document.querySelector('#c${c} .grid');H.custom(T=>{gr.style.scale=1+0.025*(1-H.tw(T,0,8.6))}); window.TO=gr; const gs=gr.getAttribute('style')||''; window.GS=gs;`);
 const out=`/home/claude/vc2/s${c}_v2.mp4`;
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-profile:v','high','-level','4.0','-crf','17','-preset','medium','-g','30','-pix_fmt','yuv420p','-movflags','+faststart',out+'.tmp.mp4']);
 const done=new Promise(r=>ff.on('close',r));const loc=p.locator('#c'+c);
 const N=Math.round(TOTAL*FPS);
 for(let f=0;f<N;f++){
  const t=f/FPS;
  await p.evaluate(([t,END,c,DELAY])=>{ H.apply(((t===0&&c==='NONE')||t>=END)?99:Math.max(0,t-DELAY)) },[t,END,String(c),DELAY]);
  const buf=await loc.screenshot({type:'jpeg',quality:94});ff.stdin.write(buf);
  if(f%60===30) require('fs').writeFileSync('/home/claude/vc2/d'+c+'_'+f+'.jpg',buf);
 }
 ff.stdin.end();await done;require('fs').renameSync(out+'.tmp.mp4',out);console.log('done',c,flush=true);await p.close();
}
await br.close()})();
