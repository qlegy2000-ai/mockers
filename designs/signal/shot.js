const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:4500,height:5400}});
await p.goto('file://'+process.cwd()+'/signal.html');await p.screenshot({path:'signal.png',omitBackground:true,clip:{x:0,y:0,width:4500,height:5400}});
await p.setViewportSize({width:4500,height:5400});await p.evaluate(()=>document.body.style.background='#111');await p.screenshot({path:'prev_black.png',clip:{x:0,y:0,width:4500,height:5400}});
await p.evaluate(()=>document.body.style.background='#7a1f2b');await p.screenshot({path:'prev_burg.png',clip:{x:0,y:0,width:4500,height:5400}});await b.close()})();
