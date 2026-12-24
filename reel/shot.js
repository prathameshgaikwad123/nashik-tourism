// node shot.js 1 2 3 ... : style frames as PNG, one page each
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
await Promise.all(process.argv.slice(2).map(async f=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(f,e.message));p.on('requestfailed',r=>console.log(f,r.url()));
await p.goto('http://127.0.0.1:8123/reel/frames.html?f='+f);await p.waitForFunction('window.READY===1');await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>console.log(i.src))))});
await p.locator('#stage').screenshot({path:`frames/${f}.png`})}));await b.close()})()
