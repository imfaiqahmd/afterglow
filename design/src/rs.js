const {chromium}=require('/opt/npm-tools/node_modules/playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:600},deviceScaleFactor:3});
for(const n of process.argv.slice(2)){await p.goto('file://'+path.resolve('stk/'+n+'.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:'stk/'+n+'.png',omitBackground:true,clip:{x:0,y:0,width:600,height:600}})}await b.close()})();
