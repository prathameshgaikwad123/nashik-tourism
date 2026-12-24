const f=new URLSearchParams(location.search).get('f'),S=document.getElementById('stage'),C={mar:'#F2A71B',pur:'#2D1B69',saf:'#E8621A',cre:'#FCFAF7',vin:'#0F6948',ink:'#1A0F40'};
const IMG='../nashiktourism/kumbh-mela-2027/map/img/',J=u=>fetch(u).then(r=>r.json());
const el=(html,cls,css,p=S)=>{const e=document.createElement('div');e.className='a '+cls;e.style.cssText=css;e.innerHTML=html;p.append(e);return e};
const pic=(src,css,p=S)=>{const i=new Image;i.src=src;i.className='a';i.style.cssText=css;p.append(i);return i};
// marigold toran, like the one on the map page's own menu sheet
const toran=(y,p=S,n=5,alt='#F2A71B')=>{const c=document.createElement('canvas');c.className='a';c.width=1080;c.height=220;c.style.cssText=`left:0;top:${y}px`;const g=c.getContext('2d'),w=1080/n,ball=(x,y,r,i)=>{g.fillStyle=i%2?alt:'#E8621A';g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='#0002';g.beginPath();g.arc(x+r*.18,y+r*.22,r*.55,0,7);g.fill()};
 for(let k=0;k<n;k++)for(let i=0;i<=16;i++){const t=i/16;ball(k*w+t*w,18+Math.sin(t*Math.PI)*46,13,i)}for(let k=0;k<=n;k++){for(const s of[-1,1]){g.fillStyle='#0F6948';g.beginPath();g.ellipse(k*w+s*15,34,9,26,-s*.45,0,7);g.fill()}for(let i=0;i<5;i++)ball(k*w,44+i*21,11.5-i*.6,i)}p.append(c)};
(async()=>{const PINS=await J('data/pins.json'),WAY=(await J('data/way.json'))[0].slice(1).split('L').map(a=>a.split(' ').map(Number));
if(f=='1'){S.style.background=C.mar;
 el('नाशिक','dv',`left:0;right:0;top:262px;text-align:center;font-size:304px;color:${C.pur}`);
 pic('photos/kalaram-cut.png','left:-214px;top:540px;width:1250px');
 el('एका','dv','left:64px;top:700px;font-size:118px;color:#fff');el('ठिकाणी.','dv','left:566px;top:700px;font-size:118px;color:#fff')}
if(f=='2'){S.style.background=C.cre;
 el('Nashik','w',`left:58px;top:268px;font-size:272px;color:${C.pur}`);el('Tourism','w',`left:58px;top:506px;font-size:246px;color:${C.saf}`);el('.com','w',`left:58px;top:724px;font-size:246px;color:${C.pur}`);
 pic('photos/pandavleni-hill-cut.png','left:-420px;top:1390px;width:1580px');
 const p=el('<div></div>','phone','left:420px;top:1010px;width:600px;height:1300px').firstChild;const u=el(HOME,'','left:0;top:0;width:412px;transform-origin:0 0;transform:scale('+564/412+')',p);
 el('Independent<br>guide to<br>Nashik','s',`left:64px;top:1030px;font-size:52px;color:${C.pur}`)}
if(f=='3'){const s=1.2,cx=2430,cy=1085,X=x=>540+(x-cx)*s,Y=y=>1210+(y-cy)*s,m=el('','','inset:0');
 for(let r=0;r<4;r++)for(let c=0;c<4;c++)pic(IMG+'h'+r+c+'.webp',`left:${X(-1200+c*1250)}px;top:${Y(-300+r*750)}px;width:${1250*s+1}px;height:${750*s+1}px`,m);
 const n=Math.round(WAY.length*.76),d='M'+WAY.slice(0,n).map(a=>X(a[0]).toFixed(1)+' '+Y(a[1]).toFixed(1)).join('L');
 el(`<svg width="1080" height="1920" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="${d}" stroke="#2D1B69" stroke-width="40"/><path d="${d}" stroke="#F2A71B" stroke-width="26"/><path d="${d}" stroke="#E8621A" stroke-width="22" stroke-dasharray=".1 34"/></svg>`,'','inset:0');
 const g=WAY[n-1];el('','',`left:${X(g[0])-125}px;top:${Y(g[1])-262}px;width:250px;height:296px;background:url(${IMG}walker.webp) 0 62.5%/2400% 900%`);
 const pn=(i,x,y,o='')=>{const e=el(PINS[i].svg+`<span>${PINS[i].t}</span>`,'pin '+o,`left:${X(x)}px;top:${Y(y)}px;--pc:${PINS[i].pc.match(/#\w+/)[0]}`);return e};
 pn('ram',2150,790);pn('kal',2640,790);pn('sta',2600,1590,'on');
 el('','',`left:0;right:0;top:0;height:560px;background:${C.pur}`);toran(548);S.append(...document.querySelectorAll('.pin'));
 el('स्टेशन ते रामकुंड?','dv','left:62px;top:276px;font-size:112px;color:#fff');el('Follow the line.','w',`left:62px;top:416px;font-size:96px;color:${C.mar}`);
 el('Map data © OpenStreetMap contributors','','left:26px;bottom:20px;font:500 21px Poppins;color:#1A1A2E;background:#fffc;padding:4px 12px;border-radius:6px')}
if(f=='4'){S.style.background=C.saf;
 el('How many days?','w','left:62px;top:284px;font-size:108px;color:#fff');
 const q=(n,x,on)=>{el(n,'w',`left:${x}px;top:432px;width:312px;height:372px;border-radius:44px;background:${on?C.pur:'#fff2'};color:${on?C.mar:'#fff'};font-size:340px;line-height:372px;text-align:center`)};q('1',62);q('2',384,1);q('3',706);
 el('Day 1. The sacred city','s','left:62px;top:868px;font-size:64px;color:#fff');
 [['5:30 AM','Ramkund at dawn'],['8:00 AM','Kalaram Temple'],['10:00 AM','Pandavleni Caves']].forEach(([a,b],i)=>{el('','',`left:62px;right:62px;top:${980+i*92}px;height:4px;background:#fff5`);el(a,'s',`left:62px;top:${1002+i*92}px;font-size:48px;color:${C.ink}`);el(b,'s',`left:342px;top:${1002+i*92}px;font-size:48px;color:#fff`)});
 pic('photos/pandavleni-cut.png','left:-60px;top:1322px;width:1200px')}
if(f=='5'){S.style.background=C.cre;
 pic('../nashiktourism/logo-nav-320.webp','left:350px;top:282px;width:379px');
 el('Nashik<br>Tourism<br>.com','w',`left:0;right:0;text-align:center;top:640px;font-size:212px;color:${C.pur}`);el('Plan your Nashik trip','s',`left:0;right:0;text-align:center;top:1236px;font-size:68px;color:${C.saf}`);
 el('','',`left:0;right:0;top:1500px;bottom:0;background:${C.mar}`);pic('photos/kalaram-cut.png','left:240px;top:1372px;width:600px');toran(1494,S,5,'#FCFAF7')}
window.READY=1})();
