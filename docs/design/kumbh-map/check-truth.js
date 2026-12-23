// Compares the drawings with the real positions: on the city painting neighbours must lie on their true side, on the two true-scale maps every place must
// stand where it is. Needs the page served on port 8123 (see README.md).  node check-truth.js
const {chromium}=require('playwright'),bad=[];
(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.route('**/127.0.0.1:8123/',async r=>{const q=await r.fetch();await r.fulfill({response:q,body:(await q.text()).replace('function through(f,','window.T={P,GP,DG,PX,toD,toP};function through(f,')})});await p.goto('http://127.0.0.1:8123/');await p.waitForTimeout(500);
const T=await p.evaluate(()=>{const o={g:T.GP,v:{},d:{},x:{}};for(const i in T.GP)o.v[i]=[T.P[i][5],T.P[i][6]];for(const i in T.DG)o.d[i]=[T.P[i][5],T.P[i][6],...T.toD(...T.DG[i])];for(const i in T.PX)o.x[i]=[T.P[i][5],T.P[i][6],...T.toP(...T.PX[i])];return o});
const real=(a,b)=>Math.atan2((b[1]-a[1])*104.55,(b[0]-a[0])*110.7)*57.296,drawn=(a,b)=>Math.atan2(b[0]-a[0],a[1]-b[1])*57.296,off=(a,b)=>Math.abs(((a-b)%360+540)%360-180);
// pairs a visitor compares. Ramkund is drawn as a large pool, so its middle counts. Sadhugram is left out as seen from Kalaram and Sita Gufa: the border
// leaves no room for the 2 km between them, so its card gives the distance
for(const l of['ram kap kal sit bus sta sad som sul gan pan phl art air','kal sit air sta','sit air','tri kus bra anj','pan phl art sta','air kal sit sta sad','bus sta pan']){const[a,...r]=l.split(' ');for(const i of r){const q=off(real(T.g[a],T.g[i]),drawn(T.v[a],T.v[i]));if(q>42)bad.push(`city: ${i} is drawn ${q.toFixed(0)} degrees off, seen from ${a}`)}}
for(const[i,[x,y,X,Y]]of Object.entries(T.d)){const m=Math.hypot(x-X,y-Y)/18;if(m>(i=='dbh'||i=='dpl'?9:4.2))bad.push(`district: ${i} is drawn ${m.toFixed(1)} km off`)}
for(const[i,[x,y,X,Y]]of Object.entries(T.x)){const m=Math.hypot(x-X,y-Y)/2.4;if(m>45)bad.push(`Panchavati: ${i} is drawn ${m.toFixed(0)} m off`)}
console.log(bad.length?bad:'positions fine');await b.close()})()
