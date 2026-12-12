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
 const c=document.getElementById('n1'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [hr,hd,sw]=ts;
 H.tile(hr,.1);H.fade(hr.querySelector('.gl'),.3,1.8);H.fade(hr.querySelector('.lab'),.6);H.fade(hr.querySelector('.pg'),1.1);
 const [i1,i2]=hr.querySelectorAll('.cardimg');H.fly(i1,1.2,1.5,-140,90);H.fly(i2,1.7,1.5,140,110);
 H.words(hr.querySelector('.big'),2.9,.16,1.1);
 H.tile(hd,4.0);H.draw(hd.querySelector('.wv svg'),4.4,1.2);H.words(hd.querySelector('.pad > div:last-child'),4.8,.1);
 H.tile(sw,4.4);const ds=[...sw.querySelectorAll('.dots i')];ds.forEach((d,i)=>H.pop(d,5.0+i*.1,.7));H.words(sw.querySelector('h4'),5.3,.12);H.pop(sw.querySelector('.arrow'),5.8,.9,.6);
`,
2:`
 const c=document.getElementById('n2'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [hd,ph,tp,sc]=ts;
 H.tile(hd,.1);H.fade(hd.querySelector('.lab'),.5);H.words(hd.querySelector('h3'),.8,.12);H.fade(hd.querySelector('.pg'),1.1);
 H.clip(ph,1.3,1.8);
 H.tile(tp,3.0);H.fade(tp.querySelector('.lab'),3.4);H.words(tp.querySelector('h3'),3.6,.1);H.words(tp.querySelector('p'),4.1,.06);
 const cir=tp.querySelector(':scope > div:last-child');H.pop(cir,4.4,.9,.6);H.draw(cir.querySelector('svg'),4.7,1.1);H.ring(tp,tp.clientWidth-40-75,tp.clientHeight-40-75,'#fbbf24',5.2,150,1.3);H.ring(tp,tp.clientWidth-40-75,tp.clientHeight-40-75,'#fbbf24',5.5,150,1.3);
 H.tile(sc,3.6);H.fade(sc.querySelector('.lab'),4.0);H.words(sc.querySelector('h3'),4.2,.1);H.words(sc.querySelector('p'),4.7,.06);H.clip(sc.querySelector('.qrb'),5.2,1.2);
`,
3:`
 const c=document.getElementById('n3'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [hd,pt,ls,rw]=ts;
 H.tile(hd,.1);H.fade(hd.querySelector('.lab'),.5);H.words(hd.querySelector('h3'),.8,.12);H.fade(hd.querySelector('.pg'),1.1);
 H.tile(pt,1.2);H.fade(pt.querySelector('.gl'),1.6,1.6);H.fly(pt.querySelector('.cardimg'),1.7,1.6,0,150);H.words(pt.querySelector('.cap'),3.2,.1);
 H.tile(ls,1.8);H.fade(ls.querySelector('.gl'),2.2,1.6);const [la,lb]=ls.querySelectorAll('.cardimg');H.fly(la,2.3,1.5,0,-110);H.fly(lb,3.0,1.5,0,130);H.words(ls.querySelector('.cap'),4.0,.1);
 H.tile(rw,4.7);H.pop(rw.querySelector('.ico'),5.1,.9);H.draw(rw.querySelector('.ico svg'),5.3,1.1);H.words(rw.querySelector('h5'),5.5,.1);
`,
4:`
 const c=document.getElementById('n4'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [hd,fr,bk,bt]=ts;
 H.tile(hd,.1);H.fade(hd.querySelector('.lab'),.5);H.words(hd.querySelector('h3'),.8,.12);H.fade(hd.querySelector('.pg'),1.1);
 H.tile(fr,1.2);H.fade(fr.querySelector('.gl'),1.6,1.6);H.fly(fr.querySelector('.cardimg'),1.7,1.6,0,140);H.words(fr.querySelector('.cap'),3.1,.1);
 H.tile(bk,1.9);H.fade(bk.querySelector('.gl'),2.3,1.6);H.fly(bk.querySelector('.cardimg'),2.4,1.6,0,140);H.words(bk.querySelector('.cap'),3.8,.1);
 H.tile(bt,4.4);H.fade(bt.querySelector('.gl'),4.7,1.4);H.fly(bt.querySelector('.cardimg'),4.9,1.5,-120,0);H.fade(bt.querySelector('.lab'),5.5);H.words(bt.querySelector('h3'),5.7,.2,1.0);
`,
5:`
 const c=document.getElementById('n5'),g=c.querySelector('.grid'),ts=[...g.querySelectorAll(':scope > .t')];
 const [hr,bt]=ts;
 H.tile(hr,.1);const wv=hr.querySelector('.waves');H.custom(T=>{const p=H.tw(T,.3,2.2);wv.style.opacity=.5*p;wv.style.scale=1.1-.1*p});H.fade(hr.querySelector('.gl'),.4,1.8);
 H.pop(hr.querySelector('.logo img'),.7,1.0,.5);H.words(hr.querySelector('.logo span'),1.0,.1);H.fade(hr.querySelector('.pg'),1.4);
 H.fly(hr.querySelector('.cardimg'),1.8,1.8,200,-50);
 H.words(hr.querySelector('.big'),3.0,.16,1.1);
 H.tile(bt,4.4);H.pop(bt.querySelector('.pill'),4.9,1.0,.85);
 const tx=[...bt.querySelector('.pad').children].filter(x=>x.tagName==='DIV'&&!x.className).pop();H.words(tx,5.4,.14);
 H.clip(bt.querySelector('.qrb'),5.8,1.3);
`};
(async()=>{const br=await chromium.launch();
for(const c of slides){
 const p=await br.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
 await p.goto('file://'+path.resolve('nfc_carousel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
 await p.evaluate(HELP);
 await p.evaluate(CONF[c]+`; const gr=document.querySelector('#n${c} .grid');H.custom(T=>{gr.style.scale=1+0.025*(1-H.tw(T,0,8.6))}); window.TO=gr; const gs=gr.getAttribute('style')||''; window.GS=gs;`);
 const out=`/home/claude/vc2/nfc_${c}.mp4`;
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-profile:v','high','-level','4.0','-crf','17','-preset','medium','-g','30','-pix_fmt','yuv420p','-movflags','+faststart',out+'.tmp.mp4']);
 const done=new Promise(r=>ff.on('close',r));const loc=p.locator('#n'+c);
 const N=Math.round(TOTAL*FPS);
 for(let f=0;f<N;f++){
  const t=f/FPS;
  await p.evaluate(([t,END,c,DELAY])=>{ H.apply(((t===0&&c==='1')||t>=END)?99:Math.max(0,t-DELAY)) },[t,END,String(c),DELAY]);
  const buf=await loc.screenshot({type:'jpeg',quality:94});ff.stdin.write(buf);
  if(f%60===30) require('fs').writeFileSync('/home/claude/vc2/nd'+c+'_'+f+'.jpg',buf);
 }
 ff.stdin.end();await done;require('fs').renameSync(out+'.tmp.mp4',out);console.log('done',c,flush=true);await p.close();
}
await br.close()})();
