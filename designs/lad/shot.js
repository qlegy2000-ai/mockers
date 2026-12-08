const {chromium}=require('playwright');
(async()=>{const [,,qs,sel,out]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:2800,height:4600}});
await p.goto('file://'+process.cwd()+'/d.html?'+qs);await p.waitForTimeout(2500);
await (await p.$(sel)).screenshot({path:out,omitBackground:true});await b.close();})();
