const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [i,k] of ['op','na','ir','wf','fl','end'].entries()){await p.goto('file://'+process.cwd()+'/c.html?k='+k);await p.waitForTimeout(800);
await (await p.$('.s')).screenshot({path:`slide_${i+2}.png`});}
await b.close();})();
