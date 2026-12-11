const {chromium}=require('/opt/npm-tools/node_modules/playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+path.resolve('newposts2.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const ids=await p.$$eval('.card',e=>e.map(x=>x.id));
for(const id of ids){await p.locator('#'+id).screenshot({path:`../social/n2_${id}.png`});}
console.log(ids.join(','));await b.close()})();
