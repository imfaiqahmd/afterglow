const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:640}});
await p.goto('file://'+process.cwd()+'/social_preview.html');await p.waitForTimeout(800);
await p.locator('#c').screenshot({path:'../social/social_preview.png'});await b.close()})();
