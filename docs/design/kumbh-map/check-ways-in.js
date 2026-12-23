// Tests the ways in from the airport, the station and the bus stand. Needs the page served on port 8123 (see README.md).  node check-ways-in.js
const {chromium}=require('playwright'),bad=[];
(async()=>{const b=await chromium.launch();await Promise.all([[1440,860],[1280,720],[390,844],[360,640]].map(async([w,h])=>{try{
 const p=require('./check-lib')(await b.newPage({viewport:{width:w,height:h},reducedMotion:'reduce'}));p.setDefaultTimeout(5000);p.on('pageerror',e=>bad.push(w+' '+e.message));await p.goto('http://127.0.0.1:8123/');await p.waitForTimeout(400);
 const line=()=>p.evaluate(()=>document.getElementById('r1').getAttribute('d')||''),pts=d=>d.slice(1).split('L').map(q=>q.split(' ').map(Number));
 await p.click('[data-t=get]');await p.waitForTimeout(700);if((await line()).split('M').length!=4)bad.push(w+' three ways in expected');
 // the meeting of the airport road and the highway stays in sight
 const hid=await p.evaluate(()=>{const m=new DOMMatrix(getComputedStyle(document.getElementById('art')).transform),o=document.getElementById('map').getBoundingClientRect(),X=3266*m.a+m.e+o.x,Y=440*m.a+m.f+o.y;return[...document.querySelectorAll('.sg:not(.off),.pin:not(.off)')].filter(e=>{const q=e.getBoundingClientRect();return X>q.left&&X<q.right&&Y>q.top&&Y<q.bottom}).map(e=>e.textContent)});if(hid.length)bad.push(w+' sign over the junction: '+hid);
 for(const[i,x,y]of[['air',3115,82],["sta",2590,1650],['bus',1938,1300]]){await p.click(`#body [data-p=${i}]`);await p.waitForTimeout(500);const l=pts(await line()),e=l.at(-1);
  if(Math.hypot(l[0][0]-x,l[0][1]-y)>20)bad.push(`${w} ${i} starts at ${l[0]}`);if(Math.hypot(e[0]-2296,e[1]-1072)>45)bad.push(`${w} ${i} ends at ${e}`);
  const gap=Math.max(...l.slice(1).map((q,n)=>Math.hypot(q[0]-l[n][0],q[1]-l[n][1])));if(gap>75)bad.push(`${w} ${i} jumps ${gap|0}`);
  if(!await p.locator('.pin.st',{hasText:'Ramkund'}).count())bad.push(`${w} ${i} no Ramkund label`);if((await p.locator('#body [data-r]').count())!=(i=='air'?1:0))bad.push(`${w} ${i} parking button`);
  await p.click('#bk');await p.waitForTimeout(300)}
 await p.click('#body [data-p=air]');await p.click('#body [data-r]');await p.waitForTimeout(300);if(!/Dhule/.test(await p.textContent('#body')))bad.push(w+' wrong parking road');await p.click('#bk');await p.click('#bk');await p.click('[data-t=get]');await p.click('#body [data-p=air]');await p.click('#body [data-in]');await p.waitForTimeout(300);if(await line())bad.push(w+' line left on the Panchavati map');if(!await p.isVisible('#wp'))bad.push(w+' Panchavati map not opened')
}catch(e){bad.push(w+' '+e.message.slice(0,200))}}));console.log(bad.length?bad:'ways in fine');await b.close()})()
