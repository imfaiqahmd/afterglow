const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:800,height:240},deviceScaleFactor:3});
await p.goto('file:///home/claude/afterglow/design/src/notif_banner.html');await p.waitForTimeout(500);await p.screenshot({path:'/tmp/nfc/notif3.png',omitBackground:true});await b.close()})();
