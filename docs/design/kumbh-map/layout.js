// ---------- lines on the ground (picture coordinates)
const river=window.river=bez([[610,610],[760,640],[880,560],[1000,500],[1170,520],[1300,590],[1450,600],[1525,690],[1575,860],[1740,1015],[1990,1085],[2260,1110],[2480,1180],[2700,1300],[2960,1370]]);
const RD=window.RD={mumbai:bez([[985,1800],[1060,1660],[1140,1490],[1290,1330],[1440,1190],[1540,1060]]),
 pune:bez([[2560,1810],[2380,1660],[2130,1560],[1930,1400],[1740,1240],[1540,1060]]),
 dhule:bez([[2880,560],[2660,610],[2500,640],[2330,690],[2140,850],[1960,880]]),
 sambhaji:bez([[2900,1010],[2700,1000],[2480,1000],[2300,960],[2140,850]]),
 peth:bez([[1390,190],[1440,330],[1540,470],[1690,580],[1880,650],[1960,880]]),
 dindori:bez([[1900,170],[1890,300],[1860,450],[1880,650]]),
 gangapur:bez([[778,690],[900,712],[1060,680],[1230,710],[1390,800],[1470,930],[1540,1060]]),
 trimbak:bez([[560,1070],[760,1030],[980,1010],[1220,1000],[1400,1020],[1540,1060]]),
 ghoti:bez([[420,1810],[470,1600],[450,1400],[500,1230],[560,1070]]),
 jawhar:bez([[70,1330],[240,1310],[430,1220],[560,1070]]),
 saputara:bez([[830,190],[780,330],[770,480],[800,640],[720,860],[560,1070]])};
const rail=bez([[1560,1830],[1900,1690],[2250,1545],[2600,1400],[2920,1265]]);
const near=(X,Y,l)=>{let m=1e9;for(let i=0;i<l.length;i+=2)m=Math.min(m,Math.hypot(l[i][0]-X,(l[i][1]-Y)/S));return m};
// ---------- ground painting
const K=2,cv=document.createElement('canvas');cv.width=W*K;cv.height=H*K;const g=cv.getContext('2d');g.scale(K,K);
const PAPER='#f1eee6';g.fillStyle=PAPER;g.fillRect(0,0,W,H);
const path=l=>{g.beginPath();l.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]))};
const blob=(pts)=>{const l=new THREE.CatmullRomCurve3(pts.map(q=>V(q[0],0,q[1])),true,'catmullrom',.6).getPoints(pts.length*24);path(l.map(v=>[v.x,v.z]));g.closePath()};
function dabs(c,n,x0,y0,x1,y1,a=.12,r=26){g.save();g.clip();for(let i=0;i<n;i++){g.globalAlpha=a*R();g.fillStyle=pick(c);g.beginPath();g.ellipse(rr(x0,x1),rr(y0,y1),rr(r*.4,r*1.6),rr(r*.12,r*.45),rr(-.5,.1),0,7);g.fill()}g.restore();g.globalAlpha=1}
const GG=['#afc65f','#b9ce6a','#a7c058','#b1c863'];
function grass(pts,c=pick(GG)){blob(pts);g.fillStyle=c;g.fill();const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);const A=[Math.min(...xs)-40,Math.min(...ys)-40,Math.max(...xs)+40,Math.max(...ys)+40];dabs(['#7fa036','#c9da72','#8fae3f','#d6e282'],Math.round((A[2]-A[0])*(A[3]-A[1])/260),...A,.3,20)}
const GRASS=[[[90,560],[230,330],[480,260],[720,360],[770,560],[700,760],[470,830],[210,800]],
 [[140,900],[330,830],[620,840],[730,960],[690,1130],[520,1270],[260,1300],[110,1190],[100,1020]],
 [[850,380],[1050,330],[1270,390],[1370,500],[1320,640],[1100,650],[880,660],[820,540]],
 [[930,760],[1130,740],[1330,800],[1390,930],[1200,970],[960,960],[870,860]],
 [[700,1200],[960,1130],[1120,1210],[1100,1400],[900,1480],[690,1420]],
 [[1130,1480],[1290,1330],[1520,1390],[1620,1530],[1500,1650],[1260,1670]],
 [[1590,480],[1800,420],[2100,430],[2330,500],[2440,640],[2330,800],[2130,870],[1900,850],[1720,760],[1600,620]],
 [[2320,760],[2560,670],[2790,730],[2840,870],[2700,970],[2440,980],[2290,900]],
 [[2380,290],[2580,220],[2810,260],[2860,400],[2700,500],[2470,480]],
 [[1330,1090],[1530,1100],[1760,1180],[1950,1330],[1870,1450],[1640,1440],[1430,1330]],
 [[1800,1130],[2060,1140],[2330,1180],[2450,1290],[2270,1430],[2030,1420],[1880,1280]],
 [[1980,1560],[2200,1470],[2420,1440],[2510,1560],[2380,1640],[2150,1660]]];
GRASS.forEach(p=>grass(p));
// fields
function field(X,Y,a,b,rot,c1,c2,n=9){g.save();g.translate(X,Y);g.scale(1,S);g.rotate(rot*Math.PI/180);g.fillStyle=c1;g.fillRect(-a/2,-b/2,a,b);g.fillStyle=c2;for(let i=0;i<n;i++)g.fillRect(-a/2,-b/2+(i+.25)*b/n,a,b/n*.45);g.restore()}
[[1010,1600,120,110,-24,'#e9cf72','#d9b955'],[880,1610,110,110,-24,'#b5cd5c','#8eae42'],[2620,1120,120,90,8,'#e9cf72','#d9b955'],[2760,1140,110,90,8,'#b5cd5c','#8eae42'],[1150,250,110,100,12,'#e9cf72','#d9b955'],[1030,235,100,100,12,'#b5cd5c','#8eae42'],[240,1420,130,110,14,'#b5cd5c','#8eae42'],[250,1545,130,90,14,'#e9cf72','#d9b955'],[2170,300,120,100,-8,'#b5cd5c','#8eae42'],[2060,330,80,100,-8,'#dfa35a','#cc8d45'],[2700,1560,130,110,-22,'#b5cd5c','#8eae42'],[2830,1510,110,110,-22,'#e9cf72','#d9b955']].forEach(f=>field(...f));
// roads: pale with a thin pencil edge
const main=k=>!['ghoti','jawhar','saputara'].includes(k);
g.lineCap='round';g.lineJoin='round';
const lanes=[[[2140,850],[2060,930],[1990,1000]],[[2330,690],[2290,600],[2200,540]],[[560,1070],[540,960],[600,890]],[[1440,1190],[1620,1290],[1740,1240]],[[2130,1560],[2160,1400],[2100,1240],[1990,1120]],[[2560,900],[2600,820],[2700,790]],[[2500,640],[2470,540],[2560,470]],[[1140,1490],[1190,1640],[1300,1700]]].map(l=>bez(l));
for(const l of lanes){path(l);g.strokeStyle='#cfcac0';g.lineWidth=17;g.stroke()}
for(const k in RD){path(RD[k]);g.strokeStyle='#c4beb3';g.lineWidth=main(k)?28:21;g.stroke()}
for(const l of lanes){path(l);g.strokeStyle='#f3f0e9';g.lineWidth=14.5;g.stroke()}
for(const k in RD){path(RD[k]);g.strokeStyle='#f6f3ec';g.lineWidth=main(k)?25:18.5;g.stroke()}
// fade the road ends into the paper
for(const k in RD){const p=RD[k][0],q=g.createRadialGradient(p[0],p[1],0,p[0],p[1],95);q.addColorStop(0,'rgba(241,238,230,1)');q.addColorStop(.35,'rgba(241,238,230,.95)');q.addColorStop(1,'rgba(241,238,230,0)');if(k=='gangapur'||k=='trimbak')continue;g.fillStyle=q;g.fillRect(p[0]-100,p[1]-100,200,200)}
// railway
path(rail);g.strokeStyle='#c9b79d';g.lineWidth=19;g.stroke();g.setLineDash([3,5]);path(rail);g.strokeStyle='#8d7763';g.lineWidth=13;g.stroke();g.setLineDash([]);for(const o of[-3,3]){path(rail.map(p=>[p[0],p[1]+o]));g.strokeStyle='#6b6470';g.lineWidth=1.3;g.stroke()}
for(const p of[[1560,1830],[2920,1265]]){const q=g.createRadialGradient(p[0],p[1],0,p[0],p[1],120);q.addColorStop(0,PAPER);q.addColorStop(.2,PAPER);q.addColorStop(1,'rgba(241,238,230,0)');g.fillStyle=q;g.fillRect(p[0]-120,p[1]-120,240,240)}
// water
function water(draw,w){draw();g.strokeStyle='#e8dcbb';g.lineWidth=w+15;g.stroke();draw();g.strokeStyle='#4f9bc9';g.lineWidth=w+2;g.stroke();draw();g.strokeStyle='#69b3da';g.lineWidth=w-8;g.stroke()}
water(()=>path(river),50);
const lake=[[870,470],[960,410],[1100,395],[1200,440],[1210,500],[1110,545],[960,550],[880,520]];blob(lake);g.strokeStyle='#e8dcbb';g.lineWidth=14;g.stroke();blob(lake);g.fillStyle='#4f9bc9';g.fill();blob(lake.map(p=>[1040+(p[0]-1040)*.93,472+(p[1]-472)*.88]));g.fillStyle='#69b3da';g.fill();
g.save();path(river.slice(66,110));g.strokeStyle='#69b3da';g.lineWidth=42;g.stroke();g.restore();
const ripple=(x,y,w,a=.75)=>{g.globalAlpha=a;g.strokeStyle=R()<.7?'#cfe9f3':'#3f8abb';g.lineWidth=1.7;g.beginPath();g.moveTo(x-w,y);g.quadraticCurveTo(x-w/2,y-3.5,x,y);g.quadraticCurveTo(x+w/2,y+3.5,x+w,y);g.stroke();g.globalAlpha=1};
for(let i=0;i<260;i++){const p=river[Math.floor(R()*river.length)];ripple(p[0]+rr(-14,14),p[1]+rr(-15,15),rr(5,13))}
for(let i=0;i<90;i++){const a=rr(0,6.28),d=Math.sqrt(R());ripple(1040+Math.cos(a)*d*140,472+Math.sin(a)*d*58,rr(6,14))}
{const p=river.at(-1),q=g.createLinearGradient(2780,0,2950,0);q.addColorStop(0,'rgba(241,238,230,0)');q.addColorStop(1,'rgba(241,238,230,1)');g.fillStyle=q;g.fillRect(2780,1240,220,190)}
// runway
g.save();g.translate(2630,360);g.scale(1,S);g.rotate(-.24);g.fillStyle='#8f8f9c';g.fillRect(-190,-24,380,48);g.fillStyle='#f3f0e9';for(let i=-8;i<8;i++)g.fillRect(i*22+3,-1.5,12,3);for(const e of[-1,1])for(let i=-2;i<3;i++)g.fillRect(e*172-8,i*8-2,16,3.5);g.restore();
// paved precincts
const pave=(p,c='#e4d9c6')=>{blob(p);g.fillStyle=c;g.fill();dabs(['#cdbfa8','#f2eadb'],260,Math.min(...p.map(q=>q[0])),Math.min(...p.map(q=>q[1])),Math.max(...p.map(q=>q[0])),Math.max(...p.map(q=>q[1])),.25,16)};
pave([[1560,650],[1700,540],[1930,600],[2040,760],[1990,930],[1820,970],[1680,930],[1570,800]]);pave([[330,900],[500,850],[640,920],[640,1050],[520,1130],[440,1250],[230,1270],[130,1180],[170,1070],[310,1030]]);pave([[2370,800],[2560,740],[2760,790],[2770,890],[2600,950],[2400,910]],'#e9dcbf');
// lettering painted on the ground
function txt(s,X,Y,rot,sz=26,c='#5f5953'){g.save();g.translate(X,Y);g.rotate(rot*Math.PI/180);g.transform(1,0,-.18,1,0,0);g.font=`600 ${sz}px "Patrick Hand SC"`;g.textAlign='center';g.letterSpacing='2.5px';g.fillStyle=c;g.fillText(s,0,0);g.restore()}
window.lettering=()=>{txt('to Mumbai',960,1735,-62);txt('to Pune',2585,1770,30);txt('to Dhule',2850,535,-9);txt('to Chh. Sambhajinagar',2850,985,1);txt('to Peth',1345,225,60);txt('to Dindori',1955,215,2);txt('to Ghoti and Mumbai',500,1740,0);txt('to Jawhar',150,1290,-3);txt('to Saputara',905,225,0);txt('Central Railway',1830,1755,-22,23);txt('Godavari',1385,563,8,25,'#256a99');txt('Godavari',2370,1172,15,25,'#256a99')};
// ---------- 3D: hills first
const HB=hill(400,540,330,350,205,{seed:2.1,n:170});const HA=hill(890,1330,190,200,150,{seed:4.4,n:120});const HP=hill(1370,1560,180,165,105,{seed:1.2,n:110,steps:[[0,0],[.3,.3],[.34,.62],[.5,.7],[.54,1],[1,1.08]]});
for(const[X,Y,Hh,rx,ry,n]of[[400,540,HB,320,340,190],[890,1330,HA,185,190,70],[1370,1560,HP,170,155,34]])for(let i=0;i<n;i++){const a=rr(0,6.28),d=.2+.78*Math.sqrt(R()),dx=Math.cos(a)*rx*d,dy=Math.sin(a)*ry*d,z=Hh(dx,dy)[2];if(z<1)continue;const e=Math.abs(Hh(dx+6,dy)[2]-Hh(dx-6,dy)[2])+Math.abs(Hh(dx,dy+6)[2]-Hh(dx,dy-6)[2]);if(e>9)continue;up(z,()=>round(X+dx,Y+dy*S,rr(.38,.62)))}
{const p=(dx,dy,f)=>{const z=HB(dx,dy)[2];up(z,()=>f(400+dx,540+dy*S))};p(40,20,(x,y)=>shrine(at(x,y,0,.62),{c:'#6d6670',h:58,flag:1,rc:'#8a7f86'}));p(-40,35,(x,y)=>flag(at(x,y),0,0,0,44));}
{const z=HA(6,6)[2];up(z,()=>shrine(at(896,1334,0,.62),{c:'#f0a35c',flag:1}))}
// steps up Brahmagiri
for(let i=0;i<64;i++){const t=i/63,dx=150-t*85+Math.sin(t*11)*20,dy=285-t*235,z=HB(dx,dy)[2],M=at(400+dx,540+dy*S,Math.cos(t*11)*24);box(M,0,0,z,13,7,3,'#efe4cd')}
// Trimbakeshwar: black basalt temple in a walled court
{const M=at(478,925,-12,1.16);box(M,0,14,0,250,262,5,'#cdc0ae');temple(T(M,0,-6,5),{c:'#7f7582',c2:'#968b97',plinth:'#b0a5a5',h:168,mini:6,flag:1});
 const wl='#a3968c';for(const s of[-1,1]){box(M,s*124,14,5,10,262,24,wl);for(let i=0;i<13;i++)box(M,s*124,-108+i*20,29,11,11,6,wl)}box(M,0,-117,5,250,10,24,wl);for(const s of[-1,1]){box(M,s*76,145,5,96,10,24,wl);for(let i=0;i<5;i++)box(M,s*(40+i*18),145,29,10,11,6,wl)}
 box(M,-22,145,5,14,18,40,'#8d8187');box(M,22,145,5,14,18,40,'#8d8187');box(M,0,145,38,62,20,12,'#8d8187');pyrRoof(M,0,145,50,60,20,20,'#8d8187',4);
 for(const[a,b]of[[-90,80],[92,80],[-92,-60],[94,-70]])shrine(T(M,a,b,5,0,.62,.62,.62),{c:'#6d6670',h:46,rc:'#8a7f86'})}
// stepped tank
function tank(X,Y,rot,a,b,n,s=1,o={}){const M=at(X,Y,rot,s),st=o.st||5.5,sw=o.sw||9,A=o.apron||26,Z=n*st+2;const C1=o.c||['#e6d8bf','#d3c2a6'];
 const ring=(ia,ib,oa,ob,z,c)=>{const w=(oa-ia)/2,d=(ob-ib)/2;box(M,0,-(ib+d)/2,0,oa,d,z,c);box(M,0,(ib+d)/2,0,oa,d,z,c);box(M,-(ia+w)/2,0,0,w,ib,z,c);box(M,(ia+w)/2,0,0,w,ib,z,c)};
 ring(a,b,a+2*A,b+2*A,Z,o.top||'#e9dfcc');for(let i=0;i<n;i++)ring(a-2*sw*(i+1),b-2*sw*(i+1),a-2*sw*i,b-2*sw*i,Z-(i+1)*st,C1[i%2]);
 for(let i=1;i<4;i++)ring(a+2*A+(i-1)*14,b+2*A+(i-1)*14,a+2*A+i*14,b+2*A+i*14,Z*(1-i/4),i%2?'#d6c7ae':'#e6dac5');
 const wa=a-2*sw*n,wb=b-2*sw*n;box(M,0,0,0,wa,wb,3,'#69b3da',.004);for(let i=0;i<wa*wb/330;i++)box(M,rr(-wa/2+8,wa/2-8),rr(-wb/2+4,wb/2-4),3,rr(8,20),1.2,.4,R()<.7?'#d3ebf4':'#4f9bc9');return{M,Z,wa,wb}}
const onT=(t,x,y,z,o)=>{const v=V(x,z,y).applyMatrix4(t.M);man(v.x,v.z*S,{...o,z:v.y})};
// Kushavarta
{const t=tank(288,1160,-8,176,168,4,1,{apron:22,st:5,c:['#d9cbb6','#bfb09c']}),M=t.M;
 for(const[x,y,a,b]of[[0,-100,218,18],[-101,-28,18,130],[101,-28,18,130]]){const n=Math.round(Math.max(a,b)/15);for(let i=0;i<=n;i++){const q=(i/n-.5)*(Math.max(a,b)-6);cyl(M,a>b?q:x+(x<0?7:-7),a>b?y+7:q,t.Z,2.3,2,20,'#8b7f84',8);cyl(M,a>b?q:x-(x<0?7:-7),a>b?y-7:q,t.Z,2.3,2,20,'#8b7f84',8)}box(M,x,y,t.Z+20,a+4,b+4,5,'#a3968c');box(M,x,y,t.Z+25,a-2,b-2,3,'#beb2a6')}
 for(const s of[-1,1])pyrRoof(M,s*101,-100,t.Z+27,30,30,22,'#8b7f84',5);
 for(let i=0;i<15;i++)onT(t,rr(-t.wa/2+6,t.wa/2-6),rr(-t.wb/2+5,t.wb/2-5),0,{bath:1});for(let i=0;i<15;i++){const k=Math.floor(rr(0,4));onT(t,rr(-50,50),t.wb/2+9*k+4,3+5.5*k+4,{r:180+rr(-30,30)})}}
// Ramkund, the hero
const RK=tank(1795,800,-9,330,232,5,1.0,{apron:26,st:4.6,sw:8.5});{const M=RK.M,Z=RK.Z;
 for(let i=0;i<44;i++)onT(RK,rr(-RK.wa/2+6,RK.wa/2-6),rr(-RK.wb/2+4,RK.wb/2-4),0,{bath:1});
 for(let i=0;i<50;i++){const k=Math.floor(rr(0,5)),s=R()<.5?1:-1,side=R()<.62;side?onT(RK,rr(-135,135),s*(RK.wb/2+8.5*k+4),2+4.6*k+4.6,{r:s>0?180:0,bath:0}):onT(RK,s*(RK.wa/2+8.5*k+4),rr(-85,85),2+4.6*k+4.6,{r:s*90})}
 for(let i=0;i<46;i++){const s=R()<.6?-1:1;R()<.5?onT(RK,rr(-180,180),s*rr(120,140),Z):onT(RK,s*rr(170,188),rr(-120,120),Z)}
 // small shrines on the far edge
 const sh=[[-158,-132,.86,'#857b85'],[-80,-138,.95,'#f2ede3'],[2,-142,1.12,'#f0a35c'],[86,-138,.95,'#857b85'],[162,-132,.86,'#f2ede3']];for(const[x,y,s,c]of sh)shrine(T(M,x,y,Z,0,s,s,s),{c,h:64,flag:1,rc:c=='#857b85'?'#8a7f86':'#c9603c'});
 // lamp towers
 for(const x of[-182,182]){cyl(M,x,132,Z,9,7,6,'#a3968c',8);for(let i=0;i<8;i++){cyl(M,x,132,Z+6+i*8,5.6-i*.42,5.2-i*.42,8,'#8b7f84',8);for(let q=0;q<4;q++)box(M,x+Math.cos(q*1.571)*7,132+Math.sin(q*1.571)*7,Z+11+i*8,4,4,1.6,GOLD)}}
 for(const[x,y,c]of[[-180,60,SAF],[-182,-10,'#f0b636'],[180,-50,SAF],[182,20,'#d8443c'],[-90,134,SAF],[70,136,'#f0b636']]){const v=V(x,Z,y).applyMatrix4(M);up(v.y,()=>umb(v.x,v.z*S,c,.95))}
 // marigold garlands between posts on the near edge
 for(let i=-5;i<5;i++){cyl(M,i*33,118,Z,1.2,1.2,24,GOLD,6);for(let q=0;q<9;q++){const t=q/8;ball(M,i*33+t*33,118,Z+23-Math.sin(t*Math.PI)*8,2.1,q%2?'#f08a1f':'#f5bf35',1,.02,1)}}}
// river ghats: steps following both banks through the old city
function ghat(a,b,side,n=4){for(let i=a;i<b;i++){const p=river[i],q=river[i+1];if(!q)break;const ax=q[0]-p[0],ay=(q[1]-p[1])/S,L=Math.hypot(ax,ay),nx=-ay/L*side,ny=ax/L*side,M=at((p[0]+q[0])/2,(p[1]+q[1])/2,Math.atan2(ay,ax)*180/Math.PI);for(let k=0;k<n;k++)box(M,0,side*(33+k*9),0,L+4,9.4,3+k*4.6,k%2?'#dccdb4':'#ece0cb',.02)}}
ghat(180,262,-1,3);ghat(150,250,1,3);
const bank=(j,d)=>{const p=river[j],q=river[j+1],ax=q[0]-p[0],ay=(q[1]-p[1])/S,L=Math.hypot(ax,ay);return[p[0]-ay/L*d,p[1]+ax/L*d*S]};
for(let i=0;i<74;i++){const j=Math.floor(rr(156,256)),s=j<184||R()<.5?1:-1,k=Math.floor(rr(0,3)),q=bank(j,s*(34+k*9));man(q[0],q[1],{z:3+k*4.6})}for(let i=0;i<26;i++){const q=bank(Math.floor(rr(156,256)),rr(-20,20));man(q[0],q[1],{bath:1})}
// bridges
function bridge(i,len,rot,w=30){const p=river[i],M=at(p[0],p[1],rot);box(M,0,0,17,len,w,5,'#ded3c1');for(const s of[-1,1]){box(M,0,s*w/2,22,len,2,6,'#c4b6a2');for(let k=-3;k<4;k++)box(M,k*len/7,s*w/2,22,3,3,9,'#a3968c')}for(let k=-2;k<3;k++)box(M,k*len/6,0,0,8,w-2,17,'#b7a894');for(let k=0;k<9;k++)man(p[0]+rr(-.4,.4)*len*Math.cos(rot/57.3),p[1]+rr(-.4,.4)*len*Math.sin(rot/57.3)*S+rr(-4,4),{z:22})}
bridge(214,140,-58);bridge(262,130,-78);
// Kalaram: dark stone temple inside a white arcaded court
{const M=at(2170,690,8,1.02);box(M,0,10,0,268,262,5,'#ddd0bc');temple(T(M,0,-8,5),{c:'#7b7179',c2:'#948a90',h:158,mini:5,sc:'#837980'});
 const wl='#f3eadb';for(const s of[-1,1]){box(M,s*126,10,5,20,262,3,wl);for(let i=0;i<14;i++)cyl(M,s*117,-112+i*19,8,2.2,2,20,wl,7);box(M,s*132,10,5,4,262,25,'#e6d9c4');box(M,s*126,10,28,24,264,4,'#c9603c')}
 box(M,0,-118,5,268,4,25,'#e6d9c4');box(M,0,-111,28,268,24,4,'#c9603c');for(let i=0;i<13;i++)cyl(M,-108+i*18,-102,8,2.2,2,20,wl,7);
 for(const s of[-1,1]){box(M,s*82,138,5,104,5,20,'#e6d9c4');box(M,s*82,138,25,106,8,3,'#c9603c')}box(M,-24,138,5,12,18,40,'#a3968c');box(M,24,138,5,12,18,40,'#a3968c');box(M,0,138,38,64,20,8,'#a3968c');box(M,0,138,46,40,16,14,wl);hip(M,0,138,60,40,16,10,'#c9603c',3);flag(M,0,138,70,22,SAF,.8)}
// Sita Gufa under its banyans
banyan(2315,560,1.05);banyan(2415,585,.95);{const M=at(2368,630,6,.95);box(M,0,0,0,70,44,26,'#f3e2bd');box(M,0,22,0,18,3,19,'#4a3b46');for(const s of[-1,1])box(M,s*22,22,8,9,2,11,'#6b4f42');box(M,0,0,26,76,50,3,'#e0b45a');pyrRoof(M,0,0,29,44,30,20,'#e8b25a',4);flag(M,28,0,29,26)}
// Naroshankar: stone temple in a walled court with corner domes and the bell gate
{const M=at(2060,985,-6,.8);box(M,0,6,0,190,170,6,'#cdc0ae');temple(T(M,0,-12,6,0,.86,.86,.86),{c:'#a3958c',c2:'#b8aa9f',h:118,mini:4});const w='#a89a8e';for(const s of[-1,1])box(M,s*92,6,6,8,170,18,w);box(M,0,-76,6,190,8,18,w);for(const s of[-1,1])box(M,s*58,90,6,74,8,18,w);for(const a of[-92,92])for(const b of[-76,90]){box(M,a,b,6,20,20,26,w);ball(M,a,b,32,10,'#c9b9a8',.9);cyl(M,a,b,40,1.2,0,8,GOLD,6)}box(M,-17,90,6,8,12,40,w);box(M,17,90,6,8,12,40,w);box(M,0,90,44,44,14,5,w);ball(M,0,90,34,7,GOLD,1.1);cyl(M,0,90,25,8,5,6,GOLD,12)}
// Kapaleshwar on its stair
{const M=at(1660,535,14,.92);box(M,0,0,0,120,100,10,'#bfb0a0');box(M,0,0,10,104,84,10,'#cdbfae');box(M,0,0,20,88,70,8,'#d9ccbb');for(let i=0;i<8;i++)box(M,0,66-i*3.4,0,34,6,3+i*3.4,'#e6dac5');shrine(T(M,0,-6,28,0,1.15,1.15,1.15),{c:'#e9dcc6',h:80,flag:1})}
// Sadhugram, Tapovan
for(let j=0;j<5;j++)for(let i=0;i<8;i++){const X=2410+i*47+(j%2)*18,Y=790+j*33;if(j==2&&i>1&&i<6||((X-2580)/200)**2+((Y-855)/92)**2>1.02||near(X,Y,RD.sambhaji)<34)continue;tent(X,Y,rr(-6,6),pick(['#f7f1e4','#f7f1e4','#f0a35c','#f5c95e','#ee7424']),.92,(i+j)%2==0)}
marquee(2585,862,0,.92);{const M=at(2370,905,-20,1.05);for(const s of[-1,1]){box(M,s*46,0,0,15,15,66,SAF);pyrRoof(M,s*46,0,66,20,20,16,GOLD,4);box(M,s*46,8,20,9,1,26,'#f5c95e')}box(M,0,0,58,108,11,16,'#d8443c');box(M,0,0,74,112,13,3,GOLD);for(let i=0;i<13;i++)ball(M,-42+i*7,7,55-Math.sin(i/12*3.14)*9,2.4,i%2?'#f08a1f':'#f5bf35',1,.02,1);flag(M,0,0,77,28)}
// akhada procession from the camp to Ramkund
{const l=[...RD.sambhaji.slice(58)].concat(RD.dhule.slice(96));const n=l.length;for(let i=0;i<54;i++){const q=along(l,.04+i/54*.92);for(const o of[-7,7])man(q[0]+rr(-3,3),q[1]+o+rr(-2,2),{r:-90,robe:1,c:pick([SAF,SAF,'#f0b636','#f2f0ea']),flag:i%6==0&&o>0,staff:i%5==2,chattri:i%13==5&&o<0?pick(['#d8443c','#f0b636']):0,hair:pick(['#2a2430','#d9d4cb','#5a4a44']),s:1.08})}}
// Sula vineyards
for(let r=0;r<9;r++)for(let i=0;i<17;i++){const M=at(1075,860,-14),v=V(-130+i*14.5,0,-86+r*20).applyMatrix4(M);const q=at(v.x,v.z*S,0,1);lump(q,0,0,6,6.3,pick(['#4f8a3c','#5c9644','#478038']),1);if(i%3==0)box(q,3,5,3,2.6,2.6,3.6,'#6b4a86')}
{const M=at(1275,848,8,1);box(M,0,0,0,92,48,30,'#f0d9b4');wins(M,0,0,0,92,48,30,1,18);hip(M,0,0,30,92,48,20,'#c9603c');box(M,58,8,0,28,34,44,'#e6b98c');hip(M,58,8,44,28,34,16,'#b9553a',4);box(M,-10,34,0,60,22,2,'#d9b483');for(let i=0;i<4;i++)cyl(M,-34+i*16,42,2,1.4,1.4,16,'#7c5a3c',5);box(M,-10,35,18,62,24,2,'#8fb04a')}
// Gangapur dam and falls
{const M=at(1207,520,64,1);for(let i=-4;i<5;i++){box(M,i*19,0,0,19.4,20,34,i%2?'#d9d2c6':'#cbc3b6');box(M,i*19,11,2,11,5,26,'#8fa9bb')}box(M,0,0,34,178,24,4,'#efe8db');for(const s of[-1,1])box(M,0,s*11,38,178,1.6,4,'#b7ab9b');box(M,-70,0,38,20,18,18,'#f3eadb');hip(M,-70,0,56,20,18,9,'#c9603c',3)}boat(1010,470,14,SAF,.8);boat(1110,498,-12,'#3a6fa8',.7);
{const M=at(1335,606,20,1);for(let i=0;i<26;i++){const a=rr(-60,60),b=rr(-34,8);if(Math.abs(a)<20&&b>-14)continue;put(new THREE.DodecahedronGeometry(rr(9,19),0),T(M,a,b,rr(2,14),rr(0,6),1,.8,1),pick(['#8d7a6d','#7c6b61','#a08c7c']),.05)}for(let i=0;i<9;i++)box(M,-18+i*4.5,2,0,4.6,5,rr(27,31),i%2?'#f3fafc':'#bfe0ee');for(let i=0;i<13;i++)ball(M,rr(-24,24),rr(6,16),2,rr(4,7),'#fbfdfd',.6)}
// Pandavleni facade cut into the cliff, and the white stupa at its foot
{const z0=26;for(let k=0;k<9;k++){const a=(k-4)*.17+1.5708,X=1370+Math.cos(a)*180*.735,Yp=Math.sin(a)*165*.735,M=at(X,1560+Yp*S,-(a*57.3-90),1,z0+((k*7)%3)*1.5);box(M,0,-3,0,27,16,30,'#a58569');box(M,0,5.5,2,21,1.6,19,'#2f2a36');for(const s of[-7,0,7])cyl(M,s,7,2,1.8,1.5,19,'#c2a283',7);box(M,0,6,21,25,4,3.5,'#c2a283');box(M,0,6.5,25,17,2,4,'#6b5648')}
 const M=at(1580,1625,0,.95);cyl(M,0,0,0,46,46,5,'#e6dac5',28);cyl(M,0,0,5,38,38,7,'#f7f2e8',28);put(new THREE.SphereGeometry(33,30,14,0,6.2832,0,1.5708),T(M,0,0,12),'#fbf7ee',.006);box(M,0,0,43,13,13,8,GOLD);for(let i=0;i<4;i++)cyl(M,0,0,51+i*4,6-i*1.2,5-i*1.2,2.4,GOLD,12)}
// railway station and train
{const M=at(2180,1500,-22.6*1.42,1);box(M,0,0,0,250,46,34,'#f3e2bd');wins(M,0,0,0,250,46,34,2,16,'#6b4f42');gable(M,0,0,34,250,46,18,'#c9603c',5,'#f3e2bd');box(M,0,10,0,62,54,50,'#efd4a0');for(const a of[-18,0,18]){box(M,a,37.5,0,12,1.6,26,'#5d6f86');cyl(M,a,37,24,0,0,0,WIN,3)}hip(M,0,10,50,62,54,22,'#b9553a',5);box(M,0,38.5,33,58,2,9,'#f5c12e');for(const s of[-1,1]){box(M,s*102,6,0,34,52,40,'#efd4a0');hip(M,s*102,6,40,34,52,16,'#b9553a',4)}
 box(M,0,-52,0,330,22,7,'#d9d2c6');for(let i=0;i<13;i++)cyl(M,-150+i*25,-52,7,1.5,1.5,25,'#6b7a86',6);box(M,0,-52,32,322,30,2.5,'#8fa9bb')}
for(let c=0;c<9;c++){const a=along(rail,.31+c*.052),M=at(a[0],a[1],a[2]);const k=c==8;box(M,0,0,4,k?60:66,18,22,k?'#d8443c':'#3f77ad');box(M,0,0,26,k?56:64,15,2.5,k?'#a9352f':'#cfd6de');box(M,0,0,14,k?40:62,18.8,7,'#e9eef2');if(!k)for(let i=-3;i<4;i++)box(M,i*9,0,14,2,19.4,7,'#3f77ad')}
// Mela bus stand
{const M=at(1440,1090,-4,1);for(const y of[-26,24]){box(M,0,y,0,170,30,3,'#d9d2c6');for(let i=0;i<7;i++)cyl(M,-72+i*24,y,3,1.8,1.8,28,'#6b7a86',6);box(M,0,y,31,178,36,3,'#f5c95e');for(let i=0;i<5;i++)box(M,-70+i*36,y,34,12,36.4,.6,SAF)}box(M,-108,0,0,38,60,40,'#f3eadb');wins(M,-108,0,0,38,60,40,2,14);box(M,-108,0,40,42,64,3,'#c9603c')}
bus(1420,1090,-4,'#d8443c');bus(1500,1086,-4,SAF);bus(1450,1130,-4,'#3f8a6a',.95);
// airport
{const M=at(2560,455,-14,1);box(M,0,0,0,150,44,24,'#e9eef2');box(M,0,22.6,4,140,1.4,15,'#6f9dbd');for(let i=0;i<12;i++)box(M,-66+i*12,23.4,4,1.6,1.6,15,'#f8f3e8');gable(M,0,0,24,150,44,9,'#8fb4cc',6,'#e9eef2');cyl(M,-98,0,0,8,7,58,'#f3eadb',10);cyl(M,-98,0,58,14,16,12,'#6f9dbd',10);cyl(M,-98,0,70,17,15,4,'#c9603c',10)}
{const M=at(2680,340,-14+90,1.15,3);cyl(T(M,0,0,14).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),0,0,-46,9,9,86,'#fbf8f2',14);ball(T(M,0,46,14),0,0,0,9,'#fbf8f2',1);for(const s of[-1,1]){const q=new THREE.Shape([[s*6,12],[s*62,-14],[s*62,-24],[s*6,-10]].map(p=>new THREE.Vector2(p[0],p[1])));put(new THREE.ExtrudeGeometry(q,{depth:2.4,bevelEnabled:false}).rotateX(Math.PI/2),T(M,0,0,13),'#dfe4ea');cyl(T(M,s*24,8,8).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),0,0,-8,4,4,16,SAF,10);box(M,s*13,-44,16,20,9,2,'#dfe4ea')}box(M,0,-44,18,2.4,15,24,SAF);box(M,0,2,16.5,18.6,60,2.4,'#5d6f86')}
// market
for(const[X,Y,r]of[[1640,1190,10],[1700,1215,10],[1760,1160,10],[1580,1165,10],[1665,1250,10],[1610,1230,10]]){const M=at(X,Y,r,1);box(M,0,0,0,34,20,11,'#b98a5a');for(const a of[-17,17])for(const b of[-11,11])cyl(M,a,b,0,1,1,28,'#7c5a3c',5);gable(M,0,0,27,38,28,9,pick(['#d8443c',SAF,'#f0b636','#3f8a6a']),3,'#f8efdc');for(let i=0;i<9;i++)ball(M,-13+(i%5)*6.5,i>4?5:-3,12,3,pick([SAF,'#f0b636','#6fa04a','#8a4a7a']),1,.02,1)}
// ---------- houses, placed by hand in neighbourhoods
const HOUSES=[[668,1105,-20,1],[600,1130,-20,1],[655,1165,-20,1],[585,1195,-20,1],[520,1165,-16,1],[235,985,12,1],[165,965,10,1],[250,925,14,1],[180,905,12,1],[165,1030,8,1],
[1500,1190,30],[1450,1240,26],[1530,1260,30],[1500,1320,30],[1590,1320,30],[1660,1350,32],[1730,1330,32],[1700,1400,32],[1790,1385,32],[1380,1170,-30],[1580,1390,30],[1850,1370,34],
[1880,1180,8],[1950,1170,8],[1930,1240,10],[2010,1220,8],[2060,1170,6],[1990,1300,20],[2060,1290,20],[2160,1200,8],[2230,1220,8],[2150,1280,-20],[2220,1300,-20],[2300,1260,14],[2290,1330,-24],[2130,1360,-24],[2060,1370,30],
[1610,470,24],[1700,480,18],[1770,500,16],[1760,430,8],[1950,460,-6],[2020,470,-4],[1960,540,-4],[2030,550,4],[2100,480,2],[2180,500,6],[1960,390,-4],[2260,480,10],
[2480,720,-10],[2650,690,-10],[2410,1060,4],[2490,1060,2],[2570,1050,0],[2450,1545,-30],[2400,1620,-30],[2560,1500,-30],[1330,900,18],[1220,1060,-2],[1290,1060,0],[1150,1070,-3]];
HOUSES.forEach(h=>{if(near(h[0],h[1],river)>62)house(h[0],h[1],h[2]+rr(-3,3),rr(.92,1.08),h[3])});
// ---------- planting
[[180,840,12,70,24,.3],[700,740,8,40,30,.4],[800,900,6,30,26,.5],[1330,440,9,40,40,.7],[930,620,7,50,14,.4],[1150,610,7,60,16,.4],[960,340,9,80,16,.5],[1230,370,8,50,18,.7],[930,790,6,30,14,.5],[1180,950,9,90,10,.5],[1370,860,5,16,30,.8],[730,1280,8,26,60,.5],[1040,1430,10,50,30,.5],[1050,1180,7,40,16,.5],[1200,1500,8,30,40,.5],[1510,1500,9,40,40,.5],[1430,660,8,60,14,.6],[1530,560,5,20,30,.7],[2070,400,9,90,14,.6],[2430,530,7,26,20,.5],[2280,820,8,30,36,.6],[2310,480,0,0,0,0],[2760,730,10,60,16,.7],[2800,900,9,30,40,.6],[2560,960,8,120,10,.7],[2420,410,8,20,50,.6],[2800,430,10,50,20,.6],[2700,250,8,90,10,.6],[2010,820,5,20,14,.7],[1820,1250,5,18,22,.6],[1400,1240,6,26,18,.4],[1760,1450,8,70,12,.6],[1920,1450,5,40,10,.6],[2360,1390,8,50,16,.6],[2100,1640,8,60,12,.7],[2480,1500,7,24,20,.7],[1700,650,0,0,0,0]].forEach(q=>grove(...q));
[[60,1240,.5],[640,1330,.6],[600,1450,.7],[640,1560,.5],[340,1700,.8],[560,1660,.7],[760,1560,.6],[820,1720,.7],[1180,1760,.8],[1320,1740,.5],[1740,1590,.6],[1660,1700,.7],[2010,1770,.7],[2160,1740,.5],[2330,1730,.7],[2700,1690,.6],[2600,1300,.7],[2830,1210,.6],[2900,760,.8],[2880,680,.5],[1560,300,.7],[1650,340,.5],[1240,180,.6],[1750,270,.8],[2280,220,.7],[1010,150,.4],[640,230,.6],[720,250,.6],[120,440,.7],[90,720,.5],[80,860,.6]].forEach(([x,y,k])=>grove(x,y,4+Math.floor(R()*5),46,18,k));
[[2230,1130],[2330,1140],[1700,1090],[1850,1130],[1160,660],[1520,1000],[1390,700],[2520,1240],[2620,1330],[840,700]].forEach(p=>palm(p[0],p[1],rr(.9,1.15)));
[[1600,1450],[1000,1000],[2690,960],[2060,1420],[700,1110],[2250,1450],[1350,330]].forEach(p=>hedge(...p));
// ---------- people and traffic
for(const k in RD){const n={mumbai:26,pune:22,peth:22,dindori:14,dhule:12,gangapur:14,trimbak:26,sambhaji:5,ghoti:12,jawhar:7,saputara:12}[k];crowd(RD[k],n,.22,1,9)}
crowd(RD.trimbak,16,0,.2,10);for(const[X,Y,a,b,n]of[[1690,935,40,12,10],[1880,935,50,12,14],[2000,690,14,40,8],[2170,870,70,12,18],[520,1080,60,14,18],[430,1220,20,30,9],[2600,930,140,10,14],[1660,1220,70,40,26],[1440,1150,80,8,12],[2150,1570,70,20,16],[1390,1650,60,14,9],[1580,1660,40,8,6],[1260,900,40,8,6],[2560,490,60,8,7]])for(let i=0;i<n;i++)man(X+rr(-a,a),Y+rr(-b,b));
for(const[k,t,c,f]of[['mumbai',.2,'#d8443c',1],['mumbai',.45,'#f2f0ea'],['mumbai',.62,'#f0b636'],['pune',.24,'#3f8a6a',1],['pune',.48,'#d8443c'],['trimbak',.35,SAF,1],['trimbak',.55,'#f2f0ea'],['trimbak',.75,'#3a6fa8'],['dhule',.25,'#f2f0ea'],['sambhaji',.2,'#3a6fa8',1],['peth',.3,'#f0b636'],['dindori',.35,'#d8443c',1],['ghoti',.35,'#3f8a6a',1],['ghoti',.7,'#f2f0ea'],['jawhar',.4,'#d8443c'],['saputara',.35,'#f2f0ea'],['saputara',.62,SAF],['gangapur',.3,'#3a6fa8'],['gangapur',.55,'#f0b636']]){const q=along(RD[k],t);(f?bus:car)(q[0],q[1]+3,q[2],c,f?.82:.9)}
boat(1880,1022,14,SAF,.85);boat(2130,1075,5,'#f0b636',.8);boat(2420,1150,18,'#d8443c',.85);boat(1500,628,26,'#3a6fa8',.6);
// ---------- render
async function render(k,TW,TH){await document.fonts.load('600 20px "Patrick Hand SC"');lettering();
 const sc=new THREE.Scene(),bg=new THREE.BufferGeometry();bg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));bg.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));bg.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
 const m=new THREE.Mesh(bg,new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide}));m.castShadow=m.receiveShadow=true;sc.add(m);
 const tx=new THREE.CanvasTexture(cv);tx.generateMipmaps=false;tx.minFilter=THREE.LinearFilter;const gr=new THREE.Mesh(new THREE.PlaneGeometry(W,H/S).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({map:tx}));gr.position.set(W/2,-.2,H/S/2);sc.add(gr);
 const sh=new THREE.Mesh(new THREE.PlaneGeometry(W,H/S).rotateX(-Math.PI/2),new THREE.ShadowMaterial({color:'#4b4a63',opacity:.24}));sh.position.set(W/2,.1,H/S/2);sh.receiveShadow=true;sc.add(sh);
 sc.add(new THREE.HemisphereLight('#ffffff','#cfc8d8',Math.PI*.74));const d=new THREE.DirectionalLight('#fff3dc',Math.PI*.42);d.position.set(W/2-900,1500,H/S/2+520);d.target.position.set(W/2,0,H/S/2);sc.add(d,d.target);d.castShadow=true;d.shadow.mapSize.set(8192,8192);Object.assign(d.shadow.camera,{left:-1900,right:1900,top:1700,bottom:-1700,near:100,far:4500});d.shadow.bias=-.0006;d.shadow.normalBias=1.2;d.shadow.radius=2;
 const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.outputColorSpace=THREE.LinearSRGBColorSpace;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.setSize(TW,TH);r.setClearColor(PAPER);
 const cam=new THREE.OrthographicCamera(-W/2,W/2,H/2,-H/2,1,8000),c=V(W/2,0,H/S/2);cam.position.copy(c).add(V(0,S,CO).multiplyScalar(3500));cam.lookAt(c);
 const out=[];for(let y=0;y<H*k;y+=TH)for(let x=0;x<W*k;x+=TW){cam.setViewOffset(W*k,H*k,x,y,TW,TH);r.render(sc,cam);r.shadowMap.autoUpdate=false;out.push([x,y,r.domElement.toDataURL('image/png')])}
 return{out,tris:pos.length/9}}
