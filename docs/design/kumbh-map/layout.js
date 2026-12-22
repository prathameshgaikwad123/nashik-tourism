// ---------- lines on the ground (picture coordinates)
const river=window.river=[...bez([[335,1210],[410,1050],[530,930],[660,850],[790,800],[960,800],[1110,808]]),...GODAVARI.filter(p=>p[0]>1130||p[1]>850)];
const RI=(x,y)=>{let b=0,m=1e9;river.forEach((p,i)=>{const d=Math.hypot(p[0]-x,p[1]-y);if(d<m){m=d;b=i}});return b};
const inside=(P,x,y)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>y)!=(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c}return c},inCity=(x,y)=>inside(CITY,x,y),inTri=(x,y)=>inside(TRIMBAK,x,y);
const HUB=[2090,1330];
const RD=window.RD={mumbai:bez([[1290,2250],[1500,1950],[1690,1720],[1880,1520],[2010,1400],HUB]),
 pune:bez([[3230,2090],[3000,1930],[2800,1800],[2570,1640],[2380,1470],[2230,1370],HUB]),
 dhule:bez([[3270,440],[3120,570],[2960,700],[2890,860],[2850,1000],[2700,1010],[2425,1010]]),
 sambhaji:bez([[3270,1000],[3080,1040],[2900,1035],[2700,1010]]),
 peth:bez([[1945,130],[1985,380],[2080,560],[2200,690],[2360,780],[2440,900],[2425,1010]]),
 dindori:bez([[2370,130],[2320,380],[2300,560],[2320,680],[2360,780]]),
 gangapur:bez([[1195,918],[1330,935],[1480,1010],[1660,1090],[1840,1125],[1960,1190],HUB]),
 trimbak:bez([[640,1290],[760,1268],[920,1305],[1090,1345],[1250,1350],[1600,1300],[1850,1310],HUB]),
 ghoti:bez([[500,2225],[540,2030],[610,1830],[640,1660],[620,1500],[640,1290]]),
 jawhar:bez([[-470,1720],[-250,1700],[-60,1640],[190,1610],[400,1640],[610,1610]]),
 saputara:bez([[680,240],[640,430],[560,640],[520,780],[530,960],[620,1130],[640,1290]])};
const rail=bez([[2594,2250],[2594,2130],[2612,1900],[2690,1700],[2860,1500],[2967,1322],[3120,1170],[3290,1030]]);
const near=(X,Y,l)=>{let m=1e9;for(let i=0;i<l.length;i+=2)m=Math.min(m,Math.hypot(l[i][0]-X,(l[i][1]-Y)/S));return m};
// ---------- ground painting
const K=2,cv=document.createElement('canvas');cv.width=W*K;cv.height=H*K;const g=cv.getContext('2d');g.scale(K,K);g.translate(-OX,0);
const PAPER='#f1eee6';g.fillStyle=PAPER;g.fillRect(OX,0,W,H);
const path=l=>{g.beginPath();l.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]))};
const blob=(pts)=>{const l=new THREE.CatmullRomCurve3(pts.map(q=>V(q[0],0,q[1])),true,'catmullrom',.6).getPoints(pts.length*24);path(l.map(v=>[v.x,v.z]));g.closePath()};
function dabs(c,n,x0,y0,x1,y1,a=.12,r=26){g.save();g.clip();for(let i=0;i<n;i++){g.globalAlpha=a*R();g.fillStyle=pick(c);g.beginPath();g.ellipse(rr(x0,x1),rr(y0,y1),rr(r*.4,r*1.6),rr(r*.12,r*.45),rr(-.5,.1),0,7);g.fill()}g.restore();g.globalAlpha=1}
const GG=['#afc65f','#b9ce6a','#a7c058','#b1c863'];
function grass(pts,c=pick(GG)){blob(pts);g.fillStyle=c;g.fill();const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);const A=[Math.min(...xs)-40,Math.min(...ys)-40,Math.max(...xs)+40,Math.max(...ys)+40];dabs(['#7fa036','#c9da72','#8fae3f','#d6e282'],Math.round((A[2]-A[0])*(A[3]-A[1])/260),...A,.3,20)}
const OF=(l,x,y)=>l.map(p=>[p[0]+x,p[1]+y,...p.slice(2)]);
const GRASS=[[[745,640],[900,575],[1080,620],[1125,730],[1060,880],[930,910],[790,880],[740,760]],
 [[800,960],[930,935],[1085,1000],[1105,1110],[1070,1215],[950,1245],[850,1190],[790,1080]],
 [[2740,130],[2950,60],[3190,100],[3230,240],[3080,340],[2830,320]]];
path(TRIMBAK);g.closePath();g.fillStyle='#b4c965';g.fill();dabs(['#87a63c','#cfdd7c','#9fbb4e','#c2d470'],16000,-800,200,900,2230,.28,24);
GRASS.forEach(p=>grass(p));
// the city itself: the municipal limit, point for point
path(CITY);g.closePath();g.fillStyle='#bfd272';g.fill();dabs(['#8fae3f','#d6e282','#a9c357','#cbdc7c'],15000,1120,310,3240,2160,.26,24);
for(const p of[[[1760,1180],[2000,1160],[2300,1260],[2440,1370],[2400,1560],[2200,1600],[1950,1540],[1780,1400]],[[2480,1500],[2700,1440],[2900,1560],[2930,1720],[2760,1800],[2560,1740]],[[1880,760],[2150,640],[2480,680],[2800,740],[2900,900],[2790,1060],[2400,1090],[2020,1000]],[[1300,1180],[1600,1130],[1760,1210],[1700,1330],[1450,1360],[1280,1290]]]){blob(p);g.globalAlpha=.5;g.fillStyle='#dcd9b0';g.fill();g.globalAlpha=1;dabs(['#c9cf92','#ece6cf'],500,Math.min(...p.map(q=>q[0])),Math.min(...p.map(q=>q[1])),Math.max(...p.map(q=>q[0])),Math.max(...p.map(q=>q[1])),.3,18)}
// fields
function field(X,Y,a,b,rot,c1,c2,n=9){g.save();g.translate(X,Y);g.scale(1,S);g.rotate(rot*Math.PI/180);g.fillStyle=c1;g.fillRect(-a/2,-b/2,a,b);g.fillStyle=c2;for(let i=0;i<n;i++)g.fillRect(-a/2,-b/2+(i+.25)*b/n,a,b/n*.45);g.restore()}
const Y='#e9cf72,#d9b955',Gf='#b5cd5c,#8eae42',Or='#dfa35a,#cc8d45';[[-330,430,140,110,-8,Y],[-480,520,130,100,-8,Gf],[-20,640,140,110,-10,Gf],[130,690,120,100,-10,Or],[260,640,120,100,-10,Y],[60,900,130,100,-8,Y],[70,1760,120,100,-8,Gf],[80,1990,110,90,-8,Y],[440,380,130,110,-10,Gf],[230,380,120,100,-10,Y],[-560,1300,140,110,10,Gf],[-400,1370,130,100,10,Y],[-350,1960,140,110,12,Or],[-520,2020,140,110,12,Gf],[360,2060,130,100,-14,Gf],[1000,300,140,110,12,Y],[1130,340,120,110,12,Gf],[1400,430,140,110,8,Gf],[1550,480,130,110,8,Y],[1480,600,130,100,8,Or],[760,2090,140,110,-20,Y],[900,2040,130,110,-20,Gf],[1130,1700,130,110,-14,Gf],[1090,1830,130,100,-14,Y],[2560,420,150,110,-6,Gf],[2720,470,130,100,-6,Y],[3040,790,120,100,-10,Gf],[3110,900,110,90,-10,Or],[3070,1480,130,110,-20,Y],[3170,1590,110,100,-20,Gf],[2830,2070,140,110,-16,Gf],[2960,2130,120,90,-16,Y],[2000,2080,140,100,10,Gf],[1800,480,120,100,8,Gf],[1240,1500,120,90,10,Y],[1490,1700,110,90,10,Or],[2230,1880,150,110,-8,Gf],[2390,1900,130,100,-8,Y],[2130,1960,110,80,-8,Or],[2700,640,110,80,-6,Y]].filter(f=>{const c=[],d=[];for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){const u=f[0]+a*(f[2]/2+16),v=f[1]+b*(f[3]/2*S+20);c.push(inCity(u,v));d.push(inTri(u,v))};return near(f[0],f[1],rail)>90&&c.every(v=>v==c[0])&&d.every(v=>v==d[0])}).forEach(f=>field(...f.slice(0,5),...f[5].split(',')));
// roads: pale with a thin pencil edge
const main=k=>!['ghoti','jawhar','saputara'].includes(k);
g.lineCap='round';g.lineJoin='round';
const lanes=[[[2425,1010],[2330,1060],[2270,1170]],[[640,1290],[600,1450],[610,1610]],[[2090,1330],[2200,1300],[2272,1190]],[[2230,1370],[2290,1500],[2200,1600],[2000,1620]],[[2570,1640],[2620,1660],[2660,1650]],[[2850,1000],[2700,1090],[2610,1190]],[[1690,1720],[1760,1880],[1960,1930]],[[2570,1640],[2480,1780],[2440,1960]],[[1600,1300],[1570,1460],[1690,1720]]].map(l=>bez(l));
for(const l of lanes){path(l);g.strokeStyle='#cfcac0';g.lineWidth=17;g.stroke()}
for(const k in RD){path(RD[k]);g.strokeStyle='#c4beb3';g.lineWidth=main(k)?28:21;g.stroke()}
for(const l of lanes){path(l);g.strokeStyle='#f3f0e9';g.lineWidth=14.5;g.stroke()}
for(const k in RD){path(RD[k]);g.strokeStyle='#f6f3ec';g.lineWidth=main(k)?25:18.5;g.stroke()}
// fade the road ends into the paper
for(const k in RD){const p=RD[k][0],q=g.createRadialGradient(p[0],p[1],0,p[0],p[1],95);q.addColorStop(0,'rgba(241,238,230,1)');q.addColorStop(.35,'rgba(241,238,230,.95)');q.addColorStop(1,'rgba(241,238,230,0)');if(k=='trimbak')continue;g.fillStyle=q;g.fillRect(p[0]-100,p[1]-100,200,200)}
// railway
path(rail);g.strokeStyle='#c9b79d';g.lineWidth=19;g.stroke();g.setLineDash([3,5]);path(rail);g.strokeStyle='#8d7763';g.lineWidth=13;g.stroke();g.setLineDash([]);for(const o of[-3,3]){path(rail.map(p=>[p[0],p[1]+o]));g.strokeStyle='#6b6470';g.lineWidth=1.3;g.stroke()}
for(const p of[[2594,2250],[3290,1030]]){const q=g.createRadialGradient(p[0],p[1],0,p[0],p[1],120);q.addColorStop(0,PAPER);q.addColorStop(.2,PAPER);q.addColorStop(1,'rgba(241,238,230,0)');g.fillStyle=q;g.fillRect(p[0]-120,p[1]-120,240,240)}
// water
function water(draw,w){draw();g.strokeStyle='#e8dcbb';g.lineWidth=w+15;g.stroke();draw();g.strokeStyle='#4f9bc9';g.lineWidth=w+2;g.stroke();draw();g.strokeStyle='#69b3da';g.lineWidth=w-8;g.stroke()}
water(()=>path(DARNA),26);for(const p of[DARNA[0],DARNA.at(-1)]){const q=g.createRadialGradient(p[0],p[1],0,p[0],p[1],70);q.addColorStop(0,PAPER);q.addColorStop(1,'rgba(241,238,230,0)');g.fillStyle=q;g.fillRect(p[0]-70,p[1]-70,140,140)}
water(()=>path(river),46);
const lake=OF([[870,470],[960,410],[1100,395],[1200,440],[1210,500],[1110,545],[960,550],[880,520]],-118,275);blob(lake);g.strokeStyle='#e8dcbb';g.lineWidth=14;g.stroke();blob(lake);g.fillStyle='#4f9bc9';g.fill();blob(lake.map(p=>[922+(p[0]-922)*.93,747+(p[1]-747)*.88]));g.fillStyle='#69b3da';g.fill();
g.save();path(river.slice(40,130));g.strokeStyle='#69b3da';g.lineWidth=38;g.stroke();g.restore();
const ripple=(x,y,w,a=.75)=>{g.globalAlpha=a;g.strokeStyle=R()<.7?'#cfe9f3':'#3f8abb';g.lineWidth=1.7;g.beginPath();g.moveTo(x-w,y);g.quadraticCurveTo(x-w/2,y-3.5,x,y);g.quadraticCurveTo(x+w/2,y+3.5,x+w,y);g.stroke();g.globalAlpha=1};
for(let i=0;i<260;i++){const p=river[Math.floor(R()*river.length)];ripple(p[0]+rr(-14,14),p[1]+rr(-15,15),rr(5,13))}
for(let i=0;i<90;i++){const a=rr(0,6.28),d=Math.sqrt(R());ripple(922+Math.cos(a)*d*140,747+Math.sin(a)*d*58,rr(6,14))}
{const q=g.createLinearGradient(3090,0,3290,0);q.addColorStop(0,'rgba(241,238,230,0)');q.addColorStop(1,'rgba(241,238,230,1)');g.fillStyle=q;g.fillRect(3090,1170,210,150)}
// runway
g.save();g.translate(3010,175);g.scale(1,S);g.rotate(-.24);g.fillStyle='#8f8f9c';g.fillRect(-190,-24,380,48);g.fillStyle='#f3f0e9';for(let i=-8;i<8;i++)g.fillRect(i*22+3,-1.5,12,3);for(const e of[-1,1])for(let i=-2;i<3;i++)g.fillRect(e*172-8,i*8-2,16,3.5);g.restore();
// paved precincts
const pave=(p,c='#e4d9c6')=>{blob(p);g.fillStyle=c;g.fill();dabs(['#cdbfa8','#f2eadb'],260,Math.min(...p.map(q=>q[0])),Math.min(...p.map(q=>q[1])),Math.max(...p.map(q=>q[0])),Math.max(...p.map(q=>q[1])),.25,16)};
pave([[1985,930],[2050,800],[2250,760],[2420,840],[2440,980],[2330,1050],[2140,1055],[2020,1010]]);pave([[420,1290],[530,1235],[650,1280],[655,1420],[635,1500],[650,1610],[560,1655],[400,1645],[365,1560],[430,1480],[405,1380]]);pave([[2540,1090],[2660,1045],[2790,1070],[2795,1200],[2690,1235],[2560,1220]],'#e9dcbf');
// the limit drawn as a line, on exactly the same points
for(const P of[CITY,TRIMBAK]){path(P);g.closePath();g.lineJoin='round';g.strokeStyle='rgba(112,84,190,.28)';g.lineWidth=21;g.stroke();g.strokeStyle='#4a2f9e';g.lineWidth=6;g.setLineDash([21,13]);g.stroke();g.setLineDash([])}
// north
g.save();g.translate(-640,1800);g.fillStyle='#4a2f9e';g.beginPath();g.moveTo(0,-95);g.lineTo(26,22);g.lineTo(0,6);g.closePath();g.fill();g.fillStyle='#b9a9e2';g.beginPath();g.moveTo(0,-95);g.lineTo(-26,22);g.lineTo(0,6);g.closePath();g.fill();g.restore();
// lettering painted on the ground
function txt(s,X,Y,rot,sz=26,c='#5f5953'){g.save();g.translate(X,Y);g.rotate(rot*Math.PI/180);g.transform(1,0,-.18,1,0,0);g.font=`600 ${sz}px "Patrick Hand SC"`;g.textAlign='center';g.letterSpacing='2.5px';g.fillStyle=c;g.fillText(s,0,0);g.restore()}
window.lettering=()=>{txt('North',-640,1675,0,34,'#4a2f9e');txt('Nashik city',2600,585,0,50,'#4a2f9e');txt('to Peth',1890,215,84);txt('to Dindori',2455,215,0);txt('Trimbakeshwar taluka',-90,775,0,50,'#4a2f9e');txt('to Ghoti',620,2110,0);txt('to Jawhar',-370,1675,-4);txt('Central Railway',2560,2130,-88,23);txt('Godavari',1330,768,4,26,'#256a99');txt('Godavari',2500,1375,14,26,'#256a99');txt('Darna',3120,1735,-6,24,'#256a99')};
// ---------- 3D: hills first
const HB=hill(275,1400,205,217,127,{seed:2.1,n:170});const HA=hill(705,1470,118,124,95,{seed:4.4,n:120});const HP=hill(1830,1860,180,165,105,{seed:1.2,n:110,steps:[[0,0],[.3,.3],[.34,.62],[.5,.7],[.54,1],[1,1.08]]});
for(const[X,Y,Hh,rx,ry,n]of[[275,1400,HB,198,210,84],[705,1470,HA,114,118,34],[1830,1860,HP,170,155,34]])for(let i=0;i<n;i++){const a=rr(0,6.28),d=.2+.78*Math.sqrt(R()),dx=Math.cos(a)*rx*d,dy=Math.sin(a)*ry*d,z=Hh(dx,dy)[2];if(z<1)continue;const e=Math.abs(Hh(dx+6,dy)[2]-Hh(dx-6,dy)[2])+Math.abs(Hh(dx,dy+6)[2]-Hh(dx,dy-6)[2]);if(e>9)continue;up(z,()=>round(X+dx,Y+dy*S,rr(.38,.62)))}
{const p=(dx,dy,f)=>{const z=HB(dx,dy)[2];up(z,()=>f(275+dx,1400+dy*S))};p(25,12,(x,y)=>shrine(at(x,y,0,.5),{c:'#6d6670',h:58,flag:1,rc:'#8a7f86'}));p(-25,22,(x,y)=>flag(at(x,y),0,0,0,44));}
{const z=HA(4,4)[2];up(z,()=>shrine(at(709,1473,0,.48),{c:'#f0a35c',flag:1}))}
// steps up Brahmagiri
for(let i=0;i<64;i++){const t=i/63,dx=(150-t*85+Math.sin(t*11)*20)*.62,dy=(285-t*235)*.62,z=HB(dx,dy)[2],M=at(275+dx,1400+dy*S,Math.cos(t*11)*24);box(M,0,0,z,10,5,2.4,'#efe4cd')}
// Trimbakeshwar: black basalt temple in a walled court
{const M=at(530,1330,-12,.84);box(M,0,14,0,250,262,5,'#cdc0ae');temple(T(M,0,-6,5),{c:'#7f7582',c2:'#968b97',plinth:'#b0a5a5',h:168,mini:6,flag:1});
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
{const t=tank(500,1572,-8,176,168,4,.8,{apron:22,st:5,c:['#d9cbb6','#bfb09c']}),M=t.M;
 for(const[x,y,a,b]of[[0,-100,218,18],[-101,-28,18,130],[101,-28,18,130]]){const n=Math.round(Math.max(a,b)/15);for(let i=0;i<=n;i++){const q=(i/n-.5)*(Math.max(a,b)-6);cyl(M,a>b?q:x+(x<0?7:-7),a>b?y+7:q,t.Z,2.3,2,20,'#8b7f84',8);cyl(M,a>b?q:x-(x<0?7:-7),a>b?y-7:q,t.Z,2.3,2,20,'#8b7f84',8)}box(M,x,y,t.Z+20,a+4,b+4,5,'#a3968c');box(M,x,y,t.Z+25,a-2,b-2,3,'#beb2a6')}
 for(const s of[-1,1])pyrRoof(M,s*101,-100,t.Z+27,30,30,22,'#8b7f84',5);
 for(let i=0;i<15;i++)onT(t,rr(-t.wa/2+6,t.wa/2-6),rr(-t.wb/2+5,t.wb/2-5),0,{bath:1});for(let i=0;i<15;i++){const k=Math.floor(rr(0,4));onT(t,rr(-50,50),t.wb/2+9*k+4,3+5.5*k+4,{r:180+rr(-30,30)})}}
// Ramkund, the hero
const RK=tank(2205,935,-7,330,232,5,.92,{apron:26,st:4.6,sw:8.5});{const M=RK.M,Z=RK.Z;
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
const g0=RI(2000,1078),g1=RI(2570,1330);ghat(g0,g1,-1,3);ghat(g0,g1,1,3);
const bank=(j,d)=>{const p=river[j],q=river[j+1],ax=q[0]-p[0],ay=(q[1]-p[1])/S,L=Math.hypot(ax,ay);return[p[0]-ay/L*d,p[1]+ax/L*d*S]};
for(let i=0;i<74;i++){const j=Math.floor(rr(g0,g1)),s=R()<.5?1:-1,k=Math.floor(rr(0,3)),q=bank(j,s*(34+k*9));man(q[0],q[1],{z:3+k*4.6})}for(let i=0;i<26;i++){const q=bank(Math.floor(rr(g0,g1)),rr(-20,20));man(q[0],q[1],{bath:1})}
// bridges
function bridge(i,len,rot,w=30){const p=river[i],M=at(p[0],p[1],rot);box(M,0,0,17,len,w,5,'#ded3c1');for(const s of[-1,1]){box(M,0,s*w/2,22,len,2,6,'#c4b6a2');for(let k=-3;k<4;k++)box(M,k*len/7,s*w/2,22,3,3,9,'#a3968c')}for(let k=-2;k<3;k++)box(M,k*len/6,0,0,8,w-2,17,'#b7a894');for(let k=0;k<9;k++)man(p[0]+rr(-.4,.4)*len*Math.cos(rot/57.3),p[1]+rr(-.4,.4)*len*Math.sin(rot/57.3)*S+rr(-4,4),{z:22})}
bridge(RI(2260,1172),140,-80);bridge(RI(2470,1300),130,-60);
// Kalaram: dark stone temple inside a white arcaded court
{const M=at(2580,880,8,.92);box(M,0,10,0,268,262,5,'#ddd0bc');temple(T(M,0,-8,5),{c:'#7b7179',c2:'#948a90',h:158,mini:5,sc:'#837980'});
 const wl='#f3eadb';for(const s of[-1,1]){box(M,s*126,10,5,20,262,3,wl);for(let i=0;i<14;i++)cyl(M,s*117,-112+i*19,8,2.2,2,20,wl,7);box(M,s*132,10,5,4,262,25,'#e6d9c4');box(M,s*126,10,28,24,264,4,'#c9603c')}
 box(M,0,-118,5,268,4,25,'#e6d9c4');box(M,0,-111,28,268,24,4,'#c9603c');for(let i=0;i<13;i++)cyl(M,-108+i*18,-102,8,2.2,2,20,wl,7);
 for(const s of[-1,1]){box(M,s*82,138,5,104,5,20,'#e6d9c4');box(M,s*82,138,25,106,8,3,'#c9603c')}box(M,-24,138,5,12,18,40,'#a3968c');box(M,24,138,5,12,18,40,'#a3968c');box(M,0,138,38,64,20,8,'#a3968c');box(M,0,138,46,40,16,14,wl);hip(M,0,138,60,40,16,10,'#c9603c',3);flag(M,0,138,70,22,SAF,.8)}
// Sita Gufa under its banyans
banyan(2738,800,.95);banyan(2835,825,.9);{const M=at(2788,868,6,.95);box(M,0,0,0,70,44,26,'#f3e2bd');box(M,0,22,0,18,3,19,'#4a3b46');for(const s of[-1,1])box(M,s*22,22,8,9,2,11,'#6b4f42');box(M,0,0,26,76,50,3,'#e0b45a');pyrRoof(M,0,0,29,44,30,20,'#e8b25a',4);flag(M,28,0,29,26)}
// Naroshankar: stone temple in a walled court with corner domes and the bell gate
{const M=at(2475,1105,-6,.74);box(M,0,6,0,190,170,6,'#cdc0ae');temple(T(M,0,-12,6,0,.86,.86,.86),{c:'#a3958c',c2:'#b8aa9f',h:118,mini:4});const w='#a89a8e';for(const s of[-1,1])box(M,s*92,6,6,8,170,18,w);box(M,0,-76,6,190,8,18,w);for(const s of[-1,1])box(M,s*58,90,6,74,8,18,w);for(const a of[-92,92])for(const b of[-76,90]){box(M,a,b,6,20,20,26,w);ball(M,a,b,32,10,'#c9b9a8',.9);cyl(M,a,b,40,1.2,0,8,GOLD,6)}box(M,-17,90,6,8,12,40,w);box(M,17,90,6,8,12,40,w);box(M,0,90,44,44,14,5,w);ball(M,0,90,34,7,GOLD,1.1);cyl(M,0,90,25,8,5,6,GOLD,12)}
// Kapaleshwar on its stair
{const M=at(1985,800,10,.9);box(M,0,0,0,120,100,10,'#bfb0a0');box(M,0,0,10,104,84,10,'#cdbfae');box(M,0,0,20,88,70,8,'#d9ccbb');for(let i=0;i<8;i++)box(M,0,66-i*3.4,0,34,6,3+i*3.4,'#e6dac5');shrine(T(M,0,-6,28,0,1.15,1.15,1.15),{c:'#e9dcc6',h:80,flag:1})}
// Sadhugram, Tapovan
for(let j=0;j<6;j++)for(let i=0;i<5;i++){const X=2588+i*43+(j%2)*16,Y=1075+j*27;if(j==2&&i>0&&i<4||X>2775)continue;tent(X,Y,rr(-6,6),pick(['#f7f1e4','#f7f1e4','#f0a35c','#f5c95e','#ee7424']),.84,(i+j)%2==0)}
marquee(2678,1130,0,.8);{const M=at(2572,1225,-14,.85);for(const s of[-1,1]){box(M,s*46,0,0,15,15,66,SAF);pyrRoof(M,s*46,0,66,20,20,16,GOLD,4);box(M,s*46,8,20,9,1,26,'#f5c95e')}box(M,0,0,58,108,11,16,'#d8443c');box(M,0,0,74,112,13,3,GOLD);for(let i=0;i<13;i++)ball(M,-42+i*7,7,55-Math.sin(i/12*3.14)*9,2.4,i%2?'#f08a1f':'#f5bf35',1,.02,1);flag(M,0,0,77,28)}
// akhada procession from the camp to Ramkund
{const l=bez([[2590,1215],[2560,1150],[2580,1040],[2500,1005],[2425,995]]);const n=l.length;for(let i=0;i<32;i++){const q=along(l,.04+i/32*.92);for(const o of[-7,7])man(q[0]+rr(-3,3),q[1]+o+rr(-2,2),{r:-90,robe:1,c:pick([SAF,SAF,'#f0b636','#f2f0ea']),flag:i%6==0&&o>0,staff:i%5==2,chattri:i%13==5&&o<0?pick(['#d8443c','#f0b636']):0,hair:pick(['#2a2430','#d9d4cb','#5a4a44']),s:1.08})}}
// Sula vineyards
for(let r=0;r<9;r++)for(let i=0;i<15;i++){const M=at(945,1040,-12),v=V(-130+i*14.5,0,-86+r*20).applyMatrix4(M);const q=at(v.x,v.z*S,0,1);lump(q,0,0,6,6.3,pick(['#4f8a3c','#5c9644','#478038']),1);if(i%3==0)box(q,3,5,3,2.6,2.6,3.6,'#6b4a86')}
{const M=at(975,1185,8,.9);box(M,0,0,0,92,48,30,'#f0d9b4');wins(M,0,0,0,92,48,30,1,18);hip(M,0,0,30,92,48,20,'#c9603c');box(M,58,8,0,28,34,44,'#e6b98c');hip(M,58,8,44,28,34,16,'#b9553a',4);box(M,-10,34,0,60,22,2,'#d9b483');for(let i=0;i<4;i++)cyl(M,-34+i*16,42,2,1.4,1.4,16,'#7c5a3c',5);box(M,-10,35,18,62,24,2,'#8fb04a')}
// Gangapur dam and falls
{const M=at(1089,795,64,1);for(let i=-4;i<5;i++){box(M,i*19,0,0,19.4,20,34,i%2?'#d9d2c6':'#cbc3b6');box(M,i*19,11,2,11,5,26,'#8fa9bb')}box(M,0,0,34,178,24,4,'#efe8db');for(const s of[-1,1])box(M,0,s*11,38,178,1.6,4,'#b7ab9b');box(M,-70,0,38,20,18,18,'#f3eadb');hip(M,-70,0,56,20,18,9,'#c9603c',3)}boat(892,745,14,SAF,.8);boat(992,773,-12,'#3a6fa8',.7);
{const M=at(1502,892,50,.95);for(let i=0;i<26;i++){const a=rr(-60,60),b=rr(-34,8);if(Math.abs(a)<20&&b>-14)continue;put(new THREE.DodecahedronGeometry(rr(9,19),0),T(M,a,b,rr(2,14),rr(0,6),1,.8,1),pick(['#8d7a6d','#7c6b61','#a08c7c']),.05)}for(let i=0;i<9;i++)box(M,-18+i*4.5,2,0,4.6,5,rr(27,31),i%2?'#f3fafc':'#bfe0ee');for(let i=0;i<13;i++)ball(M,rr(-24,24),rr(6,16),2,rr(4,7),'#fbfdfd',.6)}
// Pandavleni facade cut into the cliff, and the white stupa at its foot
{const z0=26;for(let k=0;k<9;k++){const a=(k-4)*.17+1.5708,X=1830+Math.cos(a)*180*.735,Yp=Math.sin(a)*165*.735,M=at(X,1860+Yp*S,-(a*57.3-90),1,z0+((k*7)%3)*1.5);box(M,0,-3,0,27,16,30,'#a58569');box(M,0,5.5,2,21,1.6,19,'#2f2a36');for(const s of[-7,0,7])cyl(M,s,7,2,1.8,1.5,19,'#c2a283',7);box(M,0,6,21,25,4,3.5,'#c2a283');box(M,0,6.5,25,17,2,4,'#6b5648')}
 const M=at(2040,1925,0,.95);cyl(M,0,0,0,46,46,5,'#e6dac5',28);cyl(M,0,0,5,38,38,7,'#f7f2e8',28);put(new THREE.SphereGeometry(33,30,14,0,6.2832,0,1.5708),T(M,0,0,12),'#fbf7ee',.006);box(M,0,0,43,13,13,8,GOLD);for(let i=0;i<4;i++)cyl(M,0,0,51+i*4,6-i*1.2,5-i*1.2,2.4,GOLD,12)}
// railway station and train
{const M=at(2745,1700,-58,1);box(M,0,0,0,250,46,34,'#f3e2bd');wins(M,0,0,0,250,46,34,2,16,'#6b4f42');gable(M,0,0,34,250,46,18,'#c9603c',5,'#f3e2bd');box(M,0,10,0,62,54,50,'#efd4a0');for(const a of[-18,0,18]){box(M,a,37.5,0,12,1.6,26,'#5d6f86');cyl(M,a,37,24,0,0,0,WIN,3)}hip(M,0,10,50,62,54,22,'#b9553a',5);box(M,0,38.5,33,58,2,9,'#f5c12e');for(const s of[-1,1]){box(M,s*102,6,0,34,52,40,'#efd4a0');hip(M,s*102,6,40,34,52,16,'#b9553a',4)}
 box(M,0,-52,0,330,22,7,'#d9d2c6');for(let i=0;i<13;i++)cyl(M,-150+i*25,-52,7,1.5,1.5,25,'#6b7a86',6);box(M,0,-52,32,322,30,2.5,'#8fa9bb')}
for(let c=0;c<9;c++){const a=along(rail,.34+c*.036),M=at(a[0],a[1],a[2]);const k=c==8;box(M,0,0,4,k?60:66,18,22,k?'#d8443c':'#3f77ad');box(M,0,0,26,k?56:64,15,2.5,k?'#a9352f':'#cfd6de');box(M,0,0,14,k?40:62,18.8,7,'#e9eef2');if(!k)for(let i=-3;i<4;i++)box(M,i*9,0,14,2,19.4,7,'#3f77ad')}
// Mela bus stand
{const M=at(1930,1235,-4,.95);for(const y of[-26,24]){box(M,0,y,0,170,30,3,'#d9d2c6');for(let i=0;i<7;i++)cyl(M,-72+i*24,y,3,1.8,1.8,28,'#6b7a86',6);box(M,0,y,31,178,36,3,'#f5c95e');for(let i=0;i<5;i++)box(M,-70+i*36,y,34,12,36.4,.6,SAF)}box(M,-108,0,0,38,60,40,'#f3eadb');wins(M,-108,0,0,38,60,40,2,14);box(M,-108,0,40,42,64,3,'#c9603c')}
bus(1912,1235,-4,'#d8443c');bus(1988,1231,-4,SAF);bus(1940,1272,-4,'#3f8a6a',.95);
// airport
{const M=at(2940,270,-14,1);box(M,0,0,0,150,44,24,'#e9eef2');box(M,0,22.6,4,140,1.4,15,'#6f9dbd');for(let i=0;i<12;i++)box(M,-66+i*12,23.4,4,1.6,1.6,15,'#f8f3e8');gable(M,0,0,24,150,44,9,'#8fb4cc',6,'#e9eef2');cyl(M,-98,0,0,8,7,58,'#f3eadb',10);cyl(M,-98,0,58,14,16,12,'#6f9dbd',10);cyl(M,-98,0,70,17,15,4,'#c9603c',10)}
{const M=at(3060,155,-14+90,1.15,3);cyl(T(M,0,0,14).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),0,0,-46,9,9,86,'#fbf8f2',14);ball(T(M,0,46,14),0,0,0,9,'#fbf8f2',1);for(const s of[-1,1]){const q=new THREE.Shape([[s*6,12],[s*62,-14],[s*62,-24],[s*6,-10]].map(p=>new THREE.Vector2(p[0],p[1])));put(new THREE.ExtrudeGeometry(q,{depth:2.4,bevelEnabled:false}).rotateX(Math.PI/2),T(M,0,0,13),'#dfe4ea');cyl(T(M,s*24,8,8).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),0,0,-8,4,4,16,SAF,10);box(M,s*13,-44,16,20,9,2,'#dfe4ea')}box(M,0,-44,18,2.4,15,24,SAF);box(M,0,2,16.5,18.6,60,2.4,'#5d6f86')}
// market
for(const[X,Y,r]of[[2150,1235,10],[2210,1255,10],[2270,1275,10],[2165,1290,10],[2330,1300,10],[2240,1320,10]]){const M=at(X,Y,r,1);box(M,0,0,0,34,20,11,'#b98a5a');for(const a of[-17,17])for(const b of[-11,11])cyl(M,a,b,0,1,1,28,'#7c5a3c',5);gable(M,0,0,27,38,28,9,pick(['#d8443c',SAF,'#f0b636','#3f8a6a']),3,'#f8efdc');for(let i=0;i<9;i++)ball(M,-13+(i%5)*6.5,i>4?5:-3,12,3,pick([SAF,'#f0b636','#6fa04a','#8a4a7a']),1,.02,1)}
// ---------- houses, placed by hand in neighbourhoods
const HOUSES=[[330,1592,-10,1],[270,1600,10,1],[690,1590,-14,1],[700,1350,10,1],[430,1250,8,1],[385,1290,-8,1],[690,1645,14,1],[760,1575,-10,1]];
// what the filler must keep clear of: x, y, half width, half height
const KEEP=[[2205,900,235,165],[2580,860,165,150],[2788,840,115,75],[2475,1090,105,85],[1985,775,90,95],[2680,1130,125,115],[1930,1225,150,60],[2230,1275,140,60],[1830,1800,215,190],[2040,1910,70,50],[2745,1680,150,130],[1502,880,80,55],[2600,600,190,95],[2560,2130,40,140]];
const FL=[...Object.values(RD),...lanes];const free=(x,y,m)=>inCity(x,y)&&[[1,0],[-1,0],[0,1],[0,-1]].every(d=>inCity(x+d[0]*m,y+d[1]*m*.7))&&!KEEP.some(k=>Math.abs(x-k[0])<k[2]+m*.5&&Math.abs(y-k[1])<k[3]+m*.5)&&near(x,y,river)>m+42&&near(x,y,rail)>m+16&&FL.every(l=>near(x,y,l)>m+8);
const FIELDS=[[1420,420],[1570,470],[1500,590],[1800,480],[2140,460],[2560,420],[2720,470],[2000,2080],[1360,1560],[1240,1480],[1480,1640],[2230,1880],[2390,1900],[2300,2010]];
const town=[[2130,1430,330,190],[2640,1560,240,170],[1560,1230,260,130],[2300,700,420,150],[1330,1240,130,90],[2350,1650,170,120],[1700,1450,170,110],[2880,1640,90,130]],PUT=[];
for(let i=0;i<9000&&PUT.length<118;i++){const n=pick(town),X=n[0]+rr(-n[2],n[2]),Y=n[1]+rr(-n[3],n[3]);if(!free(X,Y,42)||PUT.some(p=>Math.hypot(p[0]-X,(p[1]-Y)/S)<82)||FIELDS.some(f=>Math.hypot(f[0]-X,f[1]-Y)<110))continue;PUT.push([X,Y,rr(-30,30)])}
HOUSES.push(...PUT);
HOUSES.forEach(h=>{house(h[0],h[1],h[2]+rr(-3,3),rr(.92,1.08),h[3])});
// ---------- the hill country of the Trimbakeshwar taluka: villages, low hills and woods
const TK=[[275,1360,225,190],[540,1270,150,150],[500,1560,175,110],[705,1420,150,125],[-90,765,290,60]],TH=[[-520,860,105,90,56],[-590,640,95,85,50],[250,980,125,105,66],[130,1880,85,78,46],[-240,560,90,80,46]];
for(const[x,y,a,b,h]of TH){const H_=hill(x,y,a,b,h,{seed:x*.01+3,n:90});for(let i=0;i<20;i++){const u=rr(0,6.28),d=.25+.75*Math.sqrt(R()),dx=Math.cos(u)*a*d,dy=Math.sin(u)*b*d,z=H_(dx,dy)[2];if(z>1&&Math.abs(H_(dx+6,dy)[2]-H_(dx-6,dy)[2])<8)up(z,()=>round(x+dx,y+dy*S,rr(.34,.5)))}TK.push([x,y-20,a,b*S+34])}
const freeT=(x,y,m)=>[[0,0],[1,0],[-1,0],[0,1],[0,-1]].every(d=>inTri(x+d[0]*m,y+d[1]*m*.7))&&!TK.some(k=>Math.abs(x-k[0])<k[2]+m*.4&&Math.abs(y-k[1])<k[3]+m*.4)&&near(x,y,river)>m+42&&[...Object.values(RD),...lanes].every(l=>near(x,y,l)>m+8);
const TF=[[-330,430],[-480,520],[-20,640],[130,690],[260,640],[60,900],[70,1760],[80,1990]],clear=(x,y,L,d)=>L.every(q=>Math.hypot(q[0]-x,(q[1]-y)/S)>d);
for(let i=0,n=0;i<4000&&n<26;i++){const v=pick([[430,800,110,130],[-90,960,120,60],[60,560,120,40],[-520,760,60,50],[180,1200,100,60],[820,1370,40,80]]),X=v[0]+rr(-v[2],v[2]),Y=v[1]+rr(-v[3],v[3]);if(freeT(X,Y,36)&&clear(X,Y,HOUSES,76)&&clear(X,Y,TF,115)){house(X,Y,rr(-25,25),rr(.85,1),1);HOUSES.push([X,Y]);n++}}
{const Q=[];for(let i=0;i<9000&&Q.length<120;i++){const X=rr(-780,880),Y=rr(225,2210);if(freeT(X,Y,28)&&clear(X,Y,HOUSES,72)&&clear(X,Y,TF,115)&&clear(X,Y,Q,92)){Q.push([X,Y]);grove(X,Y,3+Math.floor(R()*5),30,14,rr(.4,.8))}}}
// ---------- planting
OF([[930,620,7,50,14,.4],[1150,610,5,30,16,.4],[960,340,9,70,16,.5]],-118,275).concat([[830,1240,7,30,16,.5],[1060,1240,7,20,16,.6],[2790,140,8,20,40,.6],[3180,260,10,40,20,.6],[3080,75,8,80,10,.6]]).forEach(q=>grove(...q));
([[640,2190,.5],[1010,2130,.7],[1180,2060,.6],[1330,2040,.5],[340,2170,.6],[360,1830,.6],[760,1930,.6],[880,1780,.7],[930,1560,.6],[330,520,.6],[180,260,.6],[500,250,.6],[780,430,.6],[-700,1010,.6],[-560,1120,.7],[-330,1230,.6],[-690,1450,.6],[-480,1550,.6],[-250,1500,.6],[-250,1830,.7],[-700,2020,.6],[-180,2130,.6],[-420,2170,.6],[-740,230,.6],[-60,250,.0],[960,470,.6],[1200,520,.6],[1290,250,.7],[1560,200,.6],[1750,260,.6],[2110,230,.6],[2640,250,.7],[3240,700,.7],[3130,640,.6],[3000,880,.5],[3180,1110,.6],[3000,1200,.5],[3130,1420,.6],[3240,1500,.6],[3200,1820,.6],[3090,1800,.5],[3130,2170,.7],[2740,2170,.6],[2420,2190,.6],[2160,2210,.6],[1640,2170,.7],[1250,1930,.6],[1000,1480,.5],[1150,1580,.6]]).forEach(([x,y,k])=>grove(x,y,4+Math.floor(R()*5),46,18,k));
{const T=[];for(let i=0;i<6000&&T.length<96;i++){const X=rr(1140,3230),Y=rr(330,2140);if(!free(X,Y,34)||HOUSES.some(h=>Math.hypot(h[0]-X,(h[1]-Y)/S)<76)||T.some(q=>Math.hypot(q[0]-X,(q[1]-Y)/S)<105)||FIELDS.some(f=>Math.hypot(f[0]-X,(f[1]-Y)/S)<120))continue;T.push([X,Y]);grove(X,Y,3+Math.floor(R()*4),26,12,rr(.4,.8))}}
[[1930,1130],[2080,1165],[2390,1330],[2560,1390],[2330,1110],[2690,1360],[1640,1050],[1240,860],[3060,1390]].forEach(p=>palm(p[0],p[1],rr(.9,1.15)));
// ---------- people and traffic
for(const k in RD){const n={mumbai:26,pune:22,peth:22,dindori:14,dhule:12,gangapur:14,trimbak:26,sambhaji:5,ghoti:12,jawhar:7,saputara:12}[k];crowd(RD[k],n,.22,1,9)}
crowd(RD.trimbak,16,0,.12,10);for(const[X,Y,a,b,n]of[[2080,1040,40,8,8],[2270,1055,70,8,14],[2430,960,10,40,8],[2590,985,60,8,14],[545,1462,70,8,18],[640,1540,12,40,10],[2680,1235,90,6,10],[2230,1275,90,40,26],[1930,1295,80,8,12],[2660,1720,30,30,14],[1850,1955,60,14,9],[2040,1960,40,8,6],[975,1232,40,6,6],[2940,305,60,8,7]])for(let i=0;i<n;i++)man(X+rr(-a,a),Y+rr(-b,b));
for(const[k,t,c,f]of[['mumbai',.2,'#d8443c',1],['mumbai',.45,'#f2f0ea'],['mumbai',.62,'#f0b636'],['pune',.24,'#3f8a6a',1],['pune',.48,'#d8443c'],['trimbak',.35,SAF,1],['trimbak',.55,'#f2f0ea'],['trimbak',.75,'#3a6fa8'],['dhule',.25,'#f2f0ea'],['sambhaji',.2,'#3a6fa8',1],['peth',.3,'#f0b636'],['dindori',.35,'#d8443c',1],['ghoti',.35,'#3f8a6a',1],['ghoti',.7,'#f2f0ea'],['jawhar',.4,'#d8443c'],['saputara',.35,'#f2f0ea'],['saputara',.62,SAF],['gangapur',.3,'#3a6fa8'],['gangapur',.55,'#f0b636']]){const q=along(RD[k],t);(f?bus:car)(q[0],q[1]+3,q[2],c,f?.82:.9)}
for(const[x,y,a,c]of[[2100,1088,0,SAF],[2360,1200,30,'#f0b636'],[2610,1343,4,'#d8443c'],[1740,986,0,'#3a6fa8']]){const p=river[RI(x,y)];boat(p[0],p[1],a,c,.8)}
// ---------- render
async function render(k,TW,TH){await document.fonts.load('600 20px "Patrick Hand SC"');lettering();
 const sc=new THREE.Scene(),bg=new THREE.BufferGeometry();bg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));bg.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));bg.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
 const m=new THREE.Mesh(bg,new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide}));m.castShadow=m.receiveShadow=true;sc.add(m);
 const tx=new THREE.CanvasTexture(cv);tx.generateMipmaps=false;tx.minFilter=THREE.LinearFilter;const gr=new THREE.Mesh(new THREE.PlaneGeometry(W,H/S).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({map:tx}));gr.position.set(W/2+OX,-.2,H/S/2);sc.add(gr);
 const sh=new THREE.Mesh(new THREE.PlaneGeometry(W,H/S).rotateX(-Math.PI/2),new THREE.ShadowMaterial({color:'#4b4a63',opacity:.24}));sh.position.set(W/2+OX,.1,H/S/2);sh.receiveShadow=true;sc.add(sh);
 sc.add(new THREE.HemisphereLight('#ffffff','#cfc8d8',Math.PI*.74));const d=new THREE.DirectionalLight('#fff3dc',Math.PI*.42);d.position.set(W/2+OX-900,1500,H/S/2+520);d.target.position.set(W/2+OX,0,H/S/2);sc.add(d,d.target);d.castShadow=true;d.shadow.mapSize.set(8192,8192);Object.assign(d.shadow.camera,{left:-2550,right:2550,top:2050,bottom:-2050,near:100,far:5200});d.shadow.bias=-.0006;d.shadow.normalBias=1.2;d.shadow.radius=2;
 const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.outputColorSpace=THREE.LinearSRGBColorSpace;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.setSize(TW,TH);r.setClearColor(PAPER);
 const cam=new THREE.OrthographicCamera(-W/2,W/2,H/2,-H/2,1,8000),c=V(W/2+OX,0,H/S/2);cam.position.copy(c).add(V(0,S,CO).multiplyScalar(3500));cam.lookAt(c);
 const out=[];for(let y=0;y<H*k;y+=TH)for(let x=0;x<W*k;x+=TW){cam.setViewOffset(W*k,H*k,x,y,TW,TH);r.render(sc,cam);r.shadowMap.autoUpdate=false;out.push([x,y,r.domElement.toDataURL('image/png')])}
 return{out,tris:pos.length/9}}
