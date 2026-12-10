const {chromium}=require('/opt/npm-tools/node_modules/playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+path.resolve('carousel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(let i=1;i<=6;i++){await p.locator('#c'+i).screenshot({path:`../social/c${i}.png`});}
await b.close()})();
