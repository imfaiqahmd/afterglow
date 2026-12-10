const {chromium}=require('/opt/npm-tools/node_modules/playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+path.resolve('nfc_carousel.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(let i=1;i<=5;i++){await p.locator('#n'+i).screenshot({path:`../social/n${i}.png`});}
await b.close()})();
