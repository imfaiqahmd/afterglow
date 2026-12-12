const {chromium}=require('/opt/npm-tools/node_modules/playwright');const path=require('path');const {spawn}=require('child_process');
const FPS=30,TOTAL=5.6;const only=process.argv[2]?[+process.argv[2]]:[1,2,3,4,5,6];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+path.resolve('carousel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
// build timeline per card
await p.evaluate(()=>{
 const ease=x=>1-Math.pow(1-x,3);
 window.TL={};
 for(let c=1;c<=6;c++){
  const card=document.getElementById('c'+c);const items=[];
  const tiles=[...card.querySelectorAll('.grid > .t')];
  tiles.forEach((t,i)=>{
   const t0=0.12+0.2*i;items.push({el:t,t0,d:0.65,y:46,s:0.955});
   let kids=[...t.querySelectorAll(':scope > *:not(.map):not(.ov):not(.feat):not(.orb):not(.waves):not(.grain)')];
   const exp=[];kids.forEach(k=>{if(k.classList.contains('pad')){exp.push(...k.querySelectorAll(':scope > *'))}else exp.push(k)});
   // split multi-child containers
   const fin=[];exp.forEach(k=>{
     if(k.classList.contains('pins')||k.classList.contains('nl')||k.classList.contains('av')){fin.push(...k.children)}
     else if(k.matches('div[style*="justify-content:space-between"]')&&k.querySelector(':scope > i.o')){fin.push(...k.children)}
     else fin.push(k)});
   fin.forEach((k,j)=>{items.push({el:k,t0:t0+0.3+0.1*j,d:0.55,y:26,s:0.97})});
  });
  window.TL[c]=items;
 }
 window.setT=(c,t)=>{ // t<0 => final state
  for(const it of window.TL[c]){const e=it.el;
   if(t<0){e.style.opacity='';e.style.translate='';e.style.scale='';continue}
   let x=Math.min(1,Math.max(0,(t-it.t0)/it.d));x=ease(x);
   e.style.opacity=x;e.style.translate='0 '+(1-x)*it.y+'px';e.style.scale=(it.s+(1-it.s)*x);}
 };
 window.maxT=c=>Math.max(...window.TL[c].map(i=>i.t0+i.d));
});
for(const c of only){
 const mt=await p.evaluate(c=>window.maxT(c),c);console.log('slide',c,'build ends',mt.toFixed(2));
 const out=`/home/claude/vc2/slide_${c}.mp4`;
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',out+'.tmp.mp4']);
 const done=new Promise(r=>ff.on('close',r));
 const N=Math.round(TOTAL*FPS);const loc=p.locator('#c'+c);
 for(let f=0;f<N;f++){
  const t=f===0?-1:(f-1)/FPS*(mt/ (TOTAL-1.7));// scale so build ends by TOTAL-1.7s
  await p.evaluate(([c,t])=>window.setT(c,t),[c,t]);
  const buf=await loc.screenshot({type:'jpeg',quality:93});
  ff.stdin.write(buf);
 }
 ff.stdin.end();await done;require('fs').renameSync(out+'.tmp.mp4',out);console.log('done',c);
}
await b.close()})();
