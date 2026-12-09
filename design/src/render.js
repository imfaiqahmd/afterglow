const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const path=require('path');
// usage: node render.js file.html W H scale out.png [selector]
(async()=>{
  const [f,W,H,S,out,sel]=process.argv.slice(2);
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:+W,height:+H},deviceScaleFactor:+S});
  await p.goto('file://'+path.resolve(f));
  await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(400);
  await p.screenshot({path:out,clip:{x:0,y:0,width:+W,height:+H}});
  await b.close();
})();
