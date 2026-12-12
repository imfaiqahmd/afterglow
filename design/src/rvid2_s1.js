const {chromium}=require('/opt/npm-tools/node_modules/playwright');const path=require('path');const {spawn}=require('child_process');
const FPS=30,TOTAL=9.6,SP=1/1.0;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+path.resolve('carousel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
await p.evaluate(()=>{
 const card=document.getElementById('c1');const grid=card.querySelector('.grid');const tiles=[...grid.querySelectorAll(':scope > .t')];
 const hero=tiles[0],cnt=tiles[1],sw=tiles[2];
 const clamp=(x)=>Math.min(1,Math.max(0,x));
 const oC=x=>1-Math.pow(1-x,3), oQ=x=>1-Math.pow(1-x,5), ioC=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
 const oB=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
 const tw=(t,t0,d,e=oC)=>e(clamp((t-t0)/d));
 const OX=36,OY=36;
 // map layers
 const map=hero.querySelector('.map');const ov=hero.querySelector('.ov');
 const map2=document.createElement('div');map2.className='map2';map2.style.cssText='position:absolute;inset:0;background:'+getComputedStyle(map).background;hero.insertBefore(map2,ov);
 const fx=document.createElement('div');fx.style.cssText='position:absolute;inset:0;pointer-events:none;overflow:hidden';hero.insertBefore(fx,ov.nextSibling);
 // headline split
 const big=hero.querySelector('.big');big.innerHTML='<span class=l1 style="display:inline-block;padding:.22em .12em .3em;margin:-.22em -.12em -.3em">Light a</span><br><span class=l2 style="display:inline-block;padding:.22em .12em .3em;margin:-.22em -.12em -.3em"><em>memory.</em></span>';
 const l1=big.querySelector('.l1'),l2=big.querySelector('.l2');
 const sub=hero.querySelector('.sub');const logo=hero.querySelector('.logo');const logoImg=logo.querySelector('img');const logoSp=logo.querySelector('span');
 const pg=hero.querySelector('.pg');
 const cntLab=cnt.querySelector('.lab'),cntB=cnt.querySelector('b'),cntS=cnt.querySelector('span'),cntDot=cnt.querySelector(':scope > i');
 const dots=[...sw.querySelectorAll('.dots i')],h4=sw.querySelector('h4'),arrow=sw.querySelector('.arrow');
 const h4html=h4.innerHTML;
 // pins (card coords -> tile coords)
 const G='#2fd08a',O='#ff8a3d',P='#a78bfa',Y='#fbbf24';
 const pins=[
  {x:150,y:242,c:G,rx:110,ry:110,t:1.2},
  {x:467,y:100,c:O,rx:110,ry:110,t:1.5},
  {x:790,y:187,px:718,c:O,rx:190,ry:100,t:1.8},
  {x:350,y:300,px:335,py:292,c:Y,rx:230,ry:170,t:2.1,big:1},
  {x:296,y:411,c:Y,rx:110,ry:110,t:2.4},
  {x:402,y:467,c:Y,rx:110,ry:110,t:2.65},
  {x:185,y:486,c:G,rx:110,ry:110,t:2.9},
  {x:670,y:487,px:606,py:477,c:O,rx:190,ry:105,t:3.15},
  {x:700,y:653,px:636,c:P,rx:170,ry:100,t:3.4},
  {x:980,y:722,px:946,c:P,rx:150,ry:100,t:3.65},
 ];
 pins.forEach(pn=>{pn.cx=(pn.px??pn.x)-OX;pn.cy=(pn.py??pn.y)-OY;
  pn.rings=[0,1].map(k=>{const r=document.createElement('div');r.style.cssText=`position:absolute;left:${pn.cx-60}px;top:${pn.cy-60}px;width:120px;height:120px;border-radius:50%;border:2px solid ${pn.c};opacity:0`;fx.appendChild(r);return r});
  const bl=document.createElement('div');bl.style.cssText=`position:absolute;left:${pn.cx-170}px;top:${pn.cy-170}px;width:340px;height:340px;border-radius:50%;background:radial-gradient(circle,${pn.c}aa 0,${pn.c}33 35%,transparent 68%);opacity:0;mix-blend-mode:screen`;fx.appendChild(bl);pn.bloom=bl;});
 // sweep
 const sweep=document.createElement('div');sweep.style.cssText='position:absolute;top:-20%;bottom:-20%;width:300px;left:0;background:linear-gradient(90deg,transparent,rgba(255,224,138,.22),transparent);transform:skewX(-18deg);opacity:0;mix-blend-mode:screen';fx.appendChild(sweep);
 const press=document.createElement('div');press.style.cssText='position:absolute;border-radius:50%;border:3px solid #fcd34d;opacity:0;width:74px;height:74px';arrow.parentElement.style.position='relative';arrow.parentElement.appendChild(press);press.style.right='0';press.style.bottom='0';
 const wipe=(el,p,soft=14,blur=0)=>{const a=p*(100+soft)-soft;const m=`linear-gradient(90deg,#000 ${a}%,transparent ${a+soft}%)`;el.style.webkitMaskImage=m;el.style.maskImage=m;el.style.filter=blur?`blur(${(1-p)*blur}px)`:''};
 window.final=()=>{
  for(const e of [grid,hero,cnt,sw,map,map2,l1,l2,sub,logoImg,logoSp,pg,cntLab,cntB,cntS,cntDot,h4,arrow,...dots]){e.style.cssText=e.dataset.o??e.style.cssText}
 };
 // store original inline styles
 for(const e of [grid,hero,cnt,sw,map,map2,l1,l2,sub,logoImg,logoSp,pg,cntLab,cntB,cntS,cntDot,h4,arrow,...dots]) e.dataset.o=e.getAttribute('style')||'';
 window.F=0;
 window.setT=(t)=>{
  if(t<0||t>=9.0){
   for(const e of [grid,hero,cnt,sw,map,l1,l2,sub,logoImg,logoSp,pg,cntLab,cntB,cntS,cntDot,h4,arrow,...dots]) e.setAttribute('style',e.dataset.o);
   map2.style.display='none';fx.style.display='none';cntB.textContent='74';h4.innerHTML=h4html;return}
  map2.style.display='';fx.style.display='';sweep.style.display='none';
  const T=t;
  const cam=1+0.028*(1-tw(T,0,8.6,ioC));grid.style.scale=cam;
  const heroP=tw(T,0.1,1.2,ioC);hero.style.opacity=heroP;hero.style.translate=`0 ${(1-heroP)*40}px`;hero.style.scale=.95+.05*heroP;
  const bright=tw(T,5.6,1.9,ioC);
  map.style.filter=`brightness(${.2+.8*bright}) saturate(${.5+.5*bright})`;
  map.style.opacity=tw(T,.3,1.3,ioC);
  let masks=[];
  pins.forEach(pn=>{
   const o=tw(T,pn.t,1.0,ioC);
   if(o>0.001) masks.push(`radial-gradient(ellipse ${pn.rx*o}px ${pn.ry*o}px at ${pn.x-OX}px ${pn.y-OY}px,#000 40%,transparent 100%)`);
   pn.rings.forEach((r,k)=>{const q=clamp((T-pn.t-.1-k*.25)/1.3);r.style.opacity=q>0&&q<1?Math.sin(Math.PI*Math.pow(q,.5))*(1-q)*.45:0;r.style.transform=`scale(${.4+oC(q)*(pn.big?1.5:1.15)})`});
   const bq=clamp((T-pn.t)/1.4);pn.bloom.style.opacity=bq>0&&bq<1?Math.sin(Math.PI*Math.pow(bq,.7))*.3:0;
  });
  map2.style.webkitMaskImage=masks.length?masks.join(','):'linear-gradient(transparent,transparent)';map2.style.maskImage=map2.style.webkitMaskImage;
  map2.style.opacity=1;
  if(bright>=1){map2.style.webkitMaskImage='';map2.style.maskImage=''}
  const lp=tw(T,.6,1.2,ioC);logoImg.style.opacity=clamp(lp*2);logoImg.style.scale=.5+.5*lp;logoImg.style.rotate=`${(1-lp)*-90}deg`;
  wipe(logoSp,tw(T,.9,1.2,ioC),30);
  pg.style.opacity=tw(T,1.4,.8,ioC);
  const h1=tw(T,2.3,1.5,ioC),h2=tw(T,2.8,1.5,ioC);
  wipe(l1,h1,34,10);l1.style.translate=`0 ${(1-h1)*26}px`;
  wipe(l2,h2,34,10);l2.style.translate=`0 ${(1-h2)*26}px`;
  const gl=Math.sin(Math.PI*clamp((T-3.3)/1.8));l2.style.textShadow=gl>0?`0 0 ${22*gl}px rgba(251,191,36,${.28*gl})`:'';
  const sb=tw(T,3.8,1.2,ioC);sub.style.opacity=sb;sub.style.translate=`0 ${(1-sb)*12}px`;sub.style.letterSpacing=`${(1-sb)*.06}em`;
  const cp=tw(T,4.1,1.1,ioC);cnt.style.opacity=cp;cnt.style.translate=`0 ${(1-cp)*40}px`;cnt.style.scale=.97+.03*cp;
  cntLab.style.opacity=tw(T,4.6,.8,ioC);cntS.style.opacity=tw(T,5.6,.9,ioC);cntS.style.translate=`0 ${(1-tw(T,5.6,.9,ioC))*8}px`;
  const n=Math.round(74*tw(T,4.6,1.7,ioC));cntB.textContent=n;cntB.style.opacity=tw(T,4.5,.5,ioC);
  cntDot.style.scale=tw(T,5.0,.9,ioC);cntDot.style.opacity=tw(T,5.0,.6,ioC);
  const sp=tw(T,4.4,1.1,ioC);sw.style.opacity=sp;sw.style.translate=`0 ${(1-sp)*40}px`;sw.style.scale=.97+.03*sp;
  dots.forEach((d,i)=>{const q=tw(T,5.0+i*.1,.7,ioC);d.style.scale=q;d.style.opacity=q});
  dots[0].style.width=`${10+20*tw(T,5.8,.8,ioC)}px`;
  wipe(h4,tw(T,5.3,1.2,ioC),34,6);
  const ap=tw(T,5.7,.9,ioC);arrow.style.scale=.6+.4*ap;arrow.style.opacity=ap;
  const pq=clamp((T-6.5)/1.2);press.style.opacity=pq>0&&pq<1?Math.sin(Math.PI*pq)*.3:0;press.style.transform=`scale(${1+pq*.5})`;
 };
 window.ready=1;
});
const out='/home/claude/vc2/s1_v5.mp4';
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-profile:v','high','-level','4.0','-crf','17','-preset','medium','-g','30','-pix_fmt','yuv420p','-movflags','+faststart',out+'.tmp.mp4']);
const done=new Promise(r=>ff.on('close',r));const loc=p.locator('#c1');
const N=TOTAL*FPS;
for(let f=0;f<N;f++){
 const t=f===0?-1:f/FPS*SP;
 await p.evaluate(t=>window.setT(t),t);
 if(f===N-1||f===0) await p.evaluate(()=>{});
 const buf=await loc.screenshot({type:'jpeg',quality:94});ff.stdin.write(buf);
 if([60,100,160,230,300].includes(f)) require('fs').writeFileSync('/home/claude/vc2/dbg1_'+f+'.jpg',buf);
}
// ensure last frame = final
ff.stdin.end();await done;require('fs').renameSync(out+'.tmp.mp4',out);console.log('done');
await b.close()})();
