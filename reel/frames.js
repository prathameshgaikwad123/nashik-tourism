const f=new URLSearchParams(location.search).get('f'),S=document.getElementById('stage');
const J=u=>fetch(u).then(r=>r.json());
const glow=(w,l,{r=26,a=.5,box=[0,0,1080,1920]}={})=>{const c=el('canvas','abs',w.root,'left:0;top:0;mix-blend-mode:screen');c.width=1080;c.height=1920;const g=c.getContext('2d');for(const[x,y,t]of l){const p=w.at(x,y);if(p.x<-40||p.x>1120||p.y<box[1]||p.y>1960)continue;const R=r*w.c.s*p.k*(t==2?1.5:1),q=g.createRadialGradient(p.x,p.y,0,p.x,p.y,R);q.addColorStop(0,`rgba(255,214,140,${a})`);q.addColorStop(.25,`rgba(255,160,60,${a*.45})`);q.addColorStop(1,'rgba(255,120,30,0)');g.fillStyle=q;g.fillRect(p.x-R,p.y-R,2*R,2*R)}w.root.insertBefore(c,w.over);return c};
const fog=(p,css)=>el('div','abs',p,'inset:0;background:'+css);
const logo=(p,s)=>{const i=el('img','abs',p,s);i.src='../nashiktourism/logo-nav-320.webp';return i};
const I={search:'<svg width="24" height="24" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M16.500 16.500L21 21"/></svg>',book:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><path d="M12 6q-4-2.500-9-2v14q5-.5 9 2 4-2.500 9-2V4q-5-.5-9 2zM12 6v14"/></svg>',tick:'<svg width="1em" height="1em" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"><path d="M4 13l5 5L20 6"/></svg>'};
const homeUI=()=>`<div style="position:absolute;inset:0;width:412px;height:900px;background:linear-gradient(180deg,#5a4a86 0,#43246e 20%,#2f1048 48%,#2a0f42 100%)"></div>
<div style="position:absolute;left:0;top:0;width:412px;height:280px;overflow:hidden;-webkit-mask:linear-gradient(#000 35%,transparent)"><img src="../nashiktourism/kumbh-mela-2027/map/img/t-p-ghat.webp" style="width:600px;margin-left:-90px;opacity:.0"></div>
<div class="nav"><img src="../nashiktourism/logo-nav-320.webp"><span style="flex:1"></span><span style="margin-right:22px;height:24px">${I.search}</span><svg width="26" height="26" viewBox="0 0 26 26"><path d="M1 5h24M1 13h24M1 21h24"/></svg></div>
<div style="position:absolute;left:16px;right:16px;top:150px"><div class="eyb">Independent · verified · current</div>
<div style="margin-top:14px;border-left:3px solid #E8A030;padding-left:11px;font:800 33px/1.06 Montserrat;letter-spacing:-.03em;color:#fff;white-space:nowrap">The <span class="gr">Nashik–<br>Trimbakeshwar<br>Simhastha Kumbh<br>Mela</span>: what you need<br>to know, right now.</div>
<div style="margin:16px 0 18px 12px;font:400 15.5px/1.45 Lato;color:rgba(255,255,255,.88)">Dates, ghats, getting there and where to stay for the Simhastha Kumbh Mela — and Nashik beyond it. Every fact with its source and the date we last checked it.</div>
<div class="btn g">${I.book} Kumbh Mela 2027 guide &nbsp;→</div><div class="btn o" style="margin-top:9px">Nashik to Trimbakeshwar distance &nbsp;→</div>
<div style="margin-top:12px;height:54px;background:#fff;border-radius:99px;display:flex;align-items:center;padding:0 6px 0 15px;font:400 16px Lato;color:#6b6b83"><span style="flex:1;white-space:nowrap;overflow:hidden">What are you looking for in Nashik?</span><span class="btn g" style="height:42px;border-radius:99px;padding:0 15px">Search</span></div>
<div style="margin-top:10px;display:flex;gap:6px;flex-wrap:wrap"><span class="chip">Kumbh parking</span><span class="chip">Kumbh 2027 dates</span><span class="chip">Kumbh accommodation</span></div></div>`;
(async()=>{const PINS=await J('data/pins.json'),WAY=(await J('data/way.json'))[0],L=await J('../nashiktourism/kumbh-mela-2027/map/img/lights.json');
const pn=(w,i,x,y,o={})=>pin(w,x,y,{name:PINS[i].t,svg:PINS[i].svg,pc:(PINS[i].pc.match(/--pc: (#\w+)/)||[])[1],...o});
const nightSky='linear-gradient(180deg,#120a33 0,#24135a 14%,#4a2470 24%,#93406a 31%,#d8743f 36%,#f0a350 39%)';
const route=(w,pts,z=1)=>{const d='M'+pts.map(a=>w.at(...a)).map(a=>a.x.toFixed(1)+' '+a.y.toFixed(1)).join('L'),r=el('div','abs');r.style.inset=0;r.innerHTML=`<svg width="1080" height="1920" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="${d}" stroke="#3a1a0055" stroke-width="${32*z}" transform="translate(0 7)"/><path d="${d}" stroke="#fff" stroke-width="${26*z}"/><path d="${d}" stroke="#e2560f" stroke-width="${12*z}" stroke-dasharray="${3*z} ${26*z}"/></svg>`;w.over.append(r)};
const scrim=(a,b=.0)=>fog(S,`linear-gradient(180deg,rgba(26,15,64,${a}) 0,rgba(45,27,105,${a*.85}) 18%,rgba(45,27,105,0) 40%),linear-gradient(0deg,rgba(26,15,64,${b}),rgba(26,15,64,0) 26%)`);
if(f=='1'||f=='5'){const e=f=='5';fog(S,nightSky);hills(S,e?520:540,['#7a3f74','#4b2862','#22134c']);
 const w=await new World(S,{night:1}).load();w.cam(e?{x:2230,y:1080,s:.72,tilt:46,fy:1390,P:1500}:{x:2320,y:1000,s:1.16,tilt:42,fy:1300,P:1500}).draw({fogA:1.2,fogB:e?1.72:1.62,fogC:[.2,.11,.33]});glow(w,L,{a:e?.2:.16,r:e?34:30,box:[0,e?900:860]});
 scrim(.35,.7);
 if(!e){txt(S,'नाशिक,<br>एका ठिकाणी.','dv',262,'font-size:158px;left:40px;right:40px;white-space:nowrap;text-shadow:0 6px 44px #120a33aa');txt(S,'All of Nashik. One place.','sub',676,'font-size:56px;color:#ffe6bd;text-shadow:0 2px 24px #120a33')}
 else{const c=el('div','abs',S,'left:350px;top:286px;width:380px;height:300px;border-radius:44px;background:linear-gradient(135deg,rgba(255,255,255,.97),rgba(255,255,255,.9) 55%,rgba(236,230,255,.94));box-shadow:0 24px 60px #120a3366,inset 0 2px 0 #fff');logo(c,'left:46px;top:28px;width:288px');
  txt(S,'NashikTourism.com','h',638,'font-size:95px;left:20px;right:20px;letter-spacing:-.035em;text-shadow:0 4px 40px #120a33cc');txt(S,'Plan your Nashik trip','sub',766,'font-size:56px;color:#ffd58f;text-shadow:0 2px 24px #120a33')}}
if(f=='2'){fog(S,'linear-gradient(180deg,#3a2382,#8b5a8e 14%,#f0a868 27%,#ffdca6 33%)');hills(S,470,['#c08f96','#8f7a88','#7c8a66']);
 const w=await new World(S).load();w.cam({x:2260,y:1130,s:.74,tilt:44,rot:4,fy:1290}).draw({fogB:1.75});scrim(.95,.55);
 txt(S,'NashikTourism.com','h',286,'font-size:95px;left:20px;right:20px;letter-spacing:-.035em;text-shadow:0 4px 30px #1A0F4088');txt(S,'Nashik’s independent travel guide','sub',404,'font-size:48px;color:#ffd58f;text-shadow:0 2px 20px #1A0F40');
 const p=el('div','phone',S,'left:196px;top:536px;width:688px;height:1450px;transform:perspective(2200px) rotateY(-10deg) rotateX(6deg) rotateZ(1.5deg)');const s=el('div','scr',p);const u=el('div','ui',s,'transform:scale('+656/412+')');u.innerHTML=homeUI()}
if(f=='3'){fog(S,'linear-gradient(180deg,#2D1B69 0,#5b3a86 14%,#e9a06a 28%,#ffd9a0 34%)');hills(S,500,['#c08f96','#8f7a88','#7c8a66']);
 const w=await new World(S).load();w.cam({x:2420,y:1290,s:.98,tilt:42,rot:-4,fy:1290}).draw({fogB:1.72});
 const q=WAY.slice(1).split('L').map(a=>a.split(' ').map(Number)),n=Math.round(q.length*.74);route(w,q.slice(0,n));
 const g=w.at(...q[n-1]);el('div','abs',w.over,`left:${g.x-84}px;top:${g.y-178}px;width:168px;height:199px;background:url(../nashiktourism/kumbh-mela-2027/map/img/walker.webp) 0 62.5%/2400% 900%;filter:drop-shadow(0 0 3px #fffdf8) drop-shadow(0 0 2px #fffdf8)`);
 pn(w,'ram',2205,800,{z:1.12});pn(w,'kal',2590,740,{z:.86});pn(w,'sta',2600,1600,{on:1,z:.9});
 scrim(.9,.4);
 txt(S,'Station to Ramkund?','h',290,'font-size:84px;text-shadow:0 4px 34px #2D1B69');txt(S,'Follow the line.','h',390,'font-size:84px;color:#ffd58f;text-shadow:0 4px 34px #2D1B69');
 el('div','abs',S,'left:28px;bottom:22px;font:500 21px Mukta;color:#fffd').textContent='Map data © OpenStreetMap contributors'}
if(f=='4'){fog(S,'linear-gradient(180deg,#2D1B69 0,#5b3a86 18%,#e9a06a 36%,#ffd9a0 44%)');hills(S,560,['#c08f96','#8f7a88','#7c8a66']);
 const w=await new World(S).load();w.cam({x:2150,y:1260,s:.74,tilt:40,rot:-3,fy:1430}).draw({fogB:1.9});scrim(1,.3);
 pn(w,'ram',2150,815,{z:.86});pn(w,'kal',2610,745,{z:.76});pn(w,'pan',1840,1770,{z:.95});
 txt(S,'1, 2 or 3 days?','h',286,'font-size:112px');txt(S,'Your plan is ready.','sub',420,'font-size:56px;color:#ffd58f');
 const c=el('div','card abs',S,'left:72px;width:936px;top:540px;padding:40px 44px 42px');
 const row=(i,t,n)=>`<div style="display:flex;gap:24px;align-items:center;margin-top:24px"><i style="width:6px;height:54px;border-radius:4px;background:#E8621A"></i><div style="font:800 41px/1.2 Montserrat;letter-spacing:-.02em"><span style="color:#A94611">${t}</span>&ensp;${n}</div></div>`;
 c.innerHTML=`<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px"><span class="pill">1 day</span><span class="pill on">2 days</span><span class="pill">3 days</span></div>
 <div style="display:flex;align-items:center;gap:22px;margin-top:38px"><b style="background:#2D1B69;color:#fff;border-radius:9px;padding:12px 18px;font:800 30px/1 Montserrat">Day 1</b><span style="font:800 46px/1 Montserrat;letter-spacing:-.02em">The sacred city</span></div>
 ${row(1,'5:30 AM','Ramkund Ghat')}${row(2,'8:00 AM','Kalaram Temple')}${row(3,'10:00 AM','Pandavleni Caves')}`}
window.READY=1})();
