// ---------- lines on the ground (picture coordinates)
// everything stands at its true place, 92 px to the kilometre. FD: a point of the district map on this picture; the two paintings lie on top of each other
const FD=p=>[2239+9623.2*(73.249+(p[0]-250)/1880.46-73.8),1694+10184.4*(19.95-(20.885-(p[1]-190)/1992.6))];
const TRI92=TRIMBAK.map(([x,y])=>[2239+9623.2*(73.248-73.8+(x+780)/4184.264),1694+10184.4*(19.95-20.2134+(y-215)/4422.96)]);
const DAR=[...RIVER.darna2.map(FD).filter(p=>p[1]>1890),...DARNA,...RIVER.darna3.map(FD).filter(p=>p[0]>3330),[3860,1400]];
const river=window.river=[...bez([[-200,1712],[-105,1652],[7,1572],[105,1512],[165,1412],[300,1345],[385,1225],[530,1150],[610,1050],[745,985],[835,880],[960,800],[1110,808]]),...GODAVARI.filter(p=>p[0]>1130||p[1]>850),[3480,1232],[3660,1210],[3860,1190]];
const RI=(x,y)=>{let b=0,m=1e9;river.forEach((p,i)=>{const d=Math.hypot(p[0]-x,p[1]-y);if(d<m){m=d;b=i}});return b};
const inCity=(x,y)=>inside(CITY,x,y),inTri=(x,y)=>inside(TRI92,x,y),town_=(x,y)=>x>-720&&x<-20&&y>1700&&y<2210;
const HUB=[2090,1330];
const RD=window.RD={mumbai:bez([[1040,2860],[1083,2680],[1164,2533],[1275,2230],[1500,1950],[1690,1720],[1880,1520],[2010,1400],HUB]),
 pune:bez([[3880,2720],[3711,2449],[3450,2250],[3230,2090],[3080,1985],[2920,1885],[2780,1842],[2640,1826],[2545,1765],[2490,1640],[2380,1490],[2230,1370],HUB]),
 dhule:bez([[3920,-240],[3620,90],[3311,396],[3120,570],[2960,700],[2890,860],[2850,1000],[2700,1010],[2425,1010]]),
 sambhaji:bez([[3860,960],[3560,975],[3270,1000],[3080,1040],[2900,1035],[2700,1010]]),
 peth:bez([[1770,-340],[1843,-126],[1892,81],[1965,240],[1995,400],[2080,560],[2200,690],[2360,780],[2440,900],[2425,1010]]),
 dindori:bez([[2440,-360],[2375,-150],[2308,92],[2300,380],[2300,560],[2320,680],[2360,780]]),
 gangapur:bez([[1040,1188],[1100,1090],[1125,985],[1200,918],[1330,935],[1480,1010],[1660,1090],[1840,1125],[1960,1190],HUB]),
 trimbak:bez([[-150,1820],[5,1677],[321,1638],[461,1603],[595,1594],[711,1586],[789,1546],[945,1518],[1100,1462],[1230,1405],[1400,1345],[1600,1300],[1850,1310],HUB]),
 ghoti:bez([[-390,2860],[-384,2735],[-373,2543],[-300,2370],[-200,2245],[-155,2180],[-170,2030],[-150,1820]]),
 jawhar:bez([[-1300,1480],[-1180,1390],[-1060,1348],[-930,1345],[-743,1429],[-623,1523],[-433,1640],[-320,1722],[-210,1768],[-150,1820]]),
 saputara:bez([[80,-380],[-20,60],[-110,420],[-130,800],[-80,1180],[-60,1480],[-25,1630],[5,1677]])};
const rail=bez([[2060,3040],[2400,2540],[2594,2250],[2594,2130],[2612,1900],[2690,1700],[2860,1500],[2967,1322],[3120,1170],[3290,1030],[3500,915],[3920,700]]);
// ---------- ground painting
const GG=['#afc65f','#b9ce6a','#a7c058','#b1c863'];
function grass(pts,c=pick(GG)){blob(pts);g.fillStyle=c;g.fill();const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);const A=[Math.min(...xs)-40,Math.min(...ys)-40,Math.max(...xs)+40,Math.max(...ys)+40];dabs(['#7fa036','#c9da72','#8fae3f','#d6e282'],Math.round((A[2]-A[0])*(A[3]-A[1])/260),...A,.3,20)}
const GRASS=[[[745,640],[900,575],[1080,620],[1125,730],[1060,880],[930,910],[790,880],[740,760]],
 [[800,960],[930,935],[1085,1000],[1105,1110],[1070,1215],[950,1245],[850,1190],[790,1080]],
 [[2943,-106],[3153,-176],[3393,-136],[3433,4],[3283,104],[3033,84]]];
g.fillStyle='#bfd272';g.fillRect(OX,OY,W,H);
const TCOL={Trimbakeshwar:'#c6d175',Nashik:'#bfd272',Igatpuri:'#a9c25a',Peth:'#a4be58',Dindori:'#c3d47a',Niphad:'#b0c85f',Sinnar:'#bdcf72'};
for(const k in TALUKA){const p=(k=='Trimbakeshwar'?TRI92:TALUKA[k].map(FD)),xs=p.map(q=>q[0]),ys=p.map(q=>q[1]),b=[Math.max(OX,Math.min(...xs)),Math.max(OY,Math.min(...ys)),Math.min(OX+W,Math.max(...xs)),Math.min(OY+H,Math.max(...ys))];if(b[2]<=b[0]||b[3]<=b[1])continue;path(p);g.closePath();g.fillStyle=TCOL[k]||'#b9ce6a';g.fill();dabs(['#87a63c','#dbe594','#9fbb4e','#cfdd84'],Math.round((b[2]-b[0])*(b[3]-b[1])/420),...b,.24,40)}
for(const k in TALUKA)if(k!='Trimbakeshwar'){path(TALUKA[k].map(FD));g.closePath();g.setLineDash([3,17]);g.strokeStyle='#5d7a35';g.globalAlpha=.6;g.lineWidth=6;g.lineCap='round';g.stroke();g.setLineDash([]);g.globalAlpha=1}
// lakes of the district that fall inside the picture
for(const p of Object.values(LAKE)){const q=p.map(FD);path(q);g.closePath();g.strokeStyle='#e8dcbb';g.lineWidth=22;g.lineJoin='round';g.stroke();g.fillStyle='#4f9bc9';g.fill();g.save();path(q);g.closePath();g.clip();g.strokeStyle='#4f9bc9';g.fillStyle='#69b3da';g.fill();g.lineWidth=12;g.stroke();g.restore()}
grass(GRASS[1]);grass(GRASS[2]);
// the city itself: the municipal limit, point for point
path(CITY);g.closePath();g.fillStyle='#bfd272';g.fill();dabs(['#8fae3f','#d6e282','#a9c357','#cbdc7c'],15000,1120,310,3240,2160,.26,24);
for(const p of[[[1760,1180],[2000,1160],[2300,1260],[2440,1370],[2400,1560],[2200,1600],[1950,1540],[1780,1400]],[[2480,1500],[2700,1440],[2900,1560],[2930,1720],[2760,1800],[2560,1740]],[[1880,760],[2150,640],[2480,680],[2800,740],[2900,900],[2790,1060],[2400,1090],[2020,1000]],[[1300,1180],[1600,1130],[1760,1210],[1700,1330],[1450,1360],[1280,1290]]]){blob(p);g.globalAlpha=.5;g.fillStyle='#dcd9b0';g.fill();g.globalAlpha=1;dabs(['#c9cf92','#ece6cf'],500,Math.min(...p.map(q=>q[0])),Math.min(...p.map(q=>q[1])),Math.max(...p.map(q=>q[0])),Math.max(...p.map(q=>q[1])),.3,18)}
// fields: farms of four plots each, kept clear of roads and water
const SPOTS=[...[[-330,430,-8],[-480,520,-8],[-20,640,-10],[130,690,-10],[260,640,-10],[60,900,-8],[70,1760,-8],[80,1990,-8],[440,380,-10],[230,380,-10],[-560,1300,10],[-400,1370,10],[-350,1960,12],[-520,2020,12],[360,2060,-14],[1000,300,12],[1130,340,12],[1400,430,8],[1550,480,8],[1480,600,8],[760,2090,-20],[900,2040,-20],[1130,1700,-14],[1090,1830,-14],[2560,420,-6],[2720,470,-6],[3040,790,-10],[3110,900,-10],[3070,1480,-20],[3170,1590,-20],[2830,2070,-16],[2960,2130,-16],[2000,2080,10],[1800,480,8],[1240,1500,10],[1490,1700,10],[2230,1880,-8],[2390,1900,-8],[2130,1960,-8],[2700,640,-6],[2030,1745,8]]].filter(p=>p[0]>1150&&p[0]<3300);
const FARMS=[];
// roads: pale with a thin pencil edge
const main=k=>!['ghoti','jawhar','saputara'].includes(k);
g.lineCap='round';g.lineJoin='round';
// what the houses must keep clear of: x, y, half width, half height
const KEEP=[[2205,900,235,165],[2580,860,165,150],[2760,762,115,75],[2475,1090,105,85],[2442,712,72,72],[2680,1130,125,115],[1930,1225,150,60],[2230,1275,140,60],[1830,1800,215,190],[1905,1680,72,50],[2650,1650,140,130],[1502,880,80,55],[2600,585,150,45],[2560,2130,40,140],[2296,1870,75,50],[2742,1262,60,45],[1950,888,62,50],[1862,870,42,44],...CLEAR];
const lanes=[[[2425,1010],[2330,1060],[2270,1170]],[[-590,1956],[-390,1960],[-250,1988],[-166,2040]],[[-250,1988],[-262,2070],[-215,2155]],[[2090,1330],[2200,1300],[2272,1190]],[[2230,1370],[2290,1500],[2200,1600],[2000,1625],[1781,1621]],[[2490,1640],[2540,1652],[2590,1650]],[[2850,1000],[2700,1090],[2610,1190]],[[1690,1720],[1622,1850],[1700,1985],[1840,2004]],[[2490,1640],[2470,1770],[2410,1850],[2345,1885]],[[1985,1624],[1972,1662],[1945,1700]],[[1600,1300],[1678,1430],[1692,1570],[1710,1698]]].map(l=>bez(l));
// the airport's own road: from its gate down to the Mumbai-Agra highway (NH 60), which is the road from Dhule. Not in RD or FL, so that nothing else moves
const AIR=window.AIR=bez([[3115,82],[3116,170],[3140,280],[3200,385],[3266,440]]);
const FL=[...Object.values(RD),...lanes,AIR];
// open country: outside the city, clear of roads, water, rails and everything that has a place of its own
const TH=[[-812,707,165,150,92],[-1010,420,130,120,74],[-600,1010,120,108,66],[-330,560,105,96,56],[-990,1760,120,104,86],[250,640,110,96,58],[420,2240,140,124,80],[-820,2420,150,130,90],[760,2330,120,104,64],[1840,2560,120,104,60],[380,60,120,104,62]];
const OUT=[...TH.map(t=>[t[0],t[1]-t[4]*.4,t[2]+30,t[3]*S+t[4]*.4+24]),[-430,1890,400,300],[922,747,215,130],[945,1090,170,170],[3200,-20,260,150],[463,1770,110,70],[2110,-90,150,130],[-990,1740,130,110],[130,2067,190,150],[1502,880,90,60]];
const lakes_=Object.values(LAKE).map(p=>p.map(FD)).filter(p=>p.some(q=>q[0]>OX&&q[0]<OX+W&&q[1]>OY&&q[1]<OY+H));
const wild=(x,y,m)=>x>OX-40&&x<OX+W+40&&y>OY-20&&y<OY+H+60&&[[0,0],[1,0],[-1,0],[0,1],[0,-1]].every(d=>!inCity(x+d[0]*(m+26),y+d[1]*(m+26)*.7)&&!lakes_.some(p=>inside(p,x+d[0]*(m+14),y+d[1]*(m+14)*.7)))&&lakes_.every(p=>near(x,y,p)>m+18)&&!OUT.some(k=>Math.abs(x-k[0])<k[2]+m*.6&&Math.abs(y-k[1])<k[3]+m*.6)&&near(x,y,river)>m+42&&near(x,y,DAR)>m+30&&near(x,y,rail)>m+16&&FL.every(l=>near(x,y,l)>m+16);const free=(x,y,m)=>inCity(x,y)&&[[1,0],[-1,0],[0,1],[0,-1]].every(d=>inCity(x+d[0]*m,y+d[1]*m*.7))&&!KEEP.some(k=>Math.abs(x-k[0])<k[2]+m*.5&&Math.abs(y-k[1])<k[3]+m*.5)&&near(x,y,river)>m+42&&near(x,y,rail)>m+16&&FL.every(l=>near(x,y,l)>m+8);
const OLDT=[[2130,1345,2600,1640,-7],[1885,560,2520,770,5],[2690,880,2900,1010,-6],[1955,1045,2130,1200,-8],[1880,1370,2130,1560,-7]],ROWS=[];
for(const[x0,y0,x1,y1,a]of OLDT){const cx=(x0+x1)/2,cy=(y0+y1)/2,w=(x1-x0)/2,h=(y1-y0)/2,c=Math.cos(a/57.3),s_=Math.sin(a/57.3);for(let v=-h/S;v<h/S;v+=66){let u=-w+rr(0,20),run=0;while(u<w){const wa=R()<.17,q=wa?rr(62,72):rr(34,50),X=cx+(u+q/2)*c-v*s_,Y=cy+((u+q/2)*s_+v*c)*S;if(free(X,Y,q*.52+2)){ROWS.push([X,Y,a+rr(-1.5,1.5),wa,q]);u+=q*.9;run++;if(run>4+R()*4){u+=20;run=0}}else{u+=12;run=0}}}}
// the lanes themselves
for(const[X,Y,a,w,q]of ROWS){const M=at(X,Y,a);g.fillStyle='#e6dcc6';g.beginPath();[[-q/2-9,-30],[q/2+9,-30],[q/2+9,42],[-q/2-9,42]].forEach((p,i)=>{const v=V(p[0],0,p[1]).applyMatrix4(M);i?g.lineTo(v.x,v.z*S):g.moveTo(v.x,v.z*S)});g.closePath();g.fill()}
for(const l of lanes){path(l);g.strokeStyle='#cfcac0';g.lineWidth=17;g.stroke()}
path(AIR);g.strokeStyle='#c4beb3';g.lineWidth=28;g.stroke();
for(const k in RD){path(RD[k]);g.strokeStyle='#c4beb3';g.lineWidth=main(k)?28:21;g.stroke()}
for(const l of lanes){path(l);g.strokeStyle='#f3f0e9';g.lineWidth=14.5;g.stroke()}
path(AIR);g.strokeStyle='#f6f3ec';g.lineWidth=25;g.stroke();
for(const k in RD){path(RD[k]);g.strokeStyle='#f6f3ec';g.lineWidth=main(k)?25:18.5;g.stroke()}
for(const f of SPOTS){const[X,Y,rot]=f,s=.84,pt=[[-100,-48],[100,-48],[-100,48],[100,48],[0,0],[0,-50],[0,50]].map(p=>[X+p[0]*s*1.15,Y+p[1]*s*1.15]),c=pt.map(p=>inCity(...p)),d=pt.map(p=>inTri(...p));if(!c.every(v=>v==c[0])||!d.every(v=>v==d[0])||pt.some(p=>near(p[0],p[1],river)<62||near(p[0],p[1],DAR)<40||near(p[0],p[1],rail)<40||FL.some(l=>near(p[0],p[1],l)<30)||KEEP.some(k=>Math.abs(p[0]-k[0])<k[2]&&Math.abs(p[1]-k[1])<k[3]))||FARMS.some(q=>Math.hypot(q[0]-X,(q[1]-Y)/S)<200))continue;FARMS.push([X,Y,rot])}
for(let i=0;i<9000&&FARMS.length<190;i++){const X=rr(OX+20,OX+W-20),Y=rr(OY+20,OY+H-20),n=X<700?.45:1;if(R()>n||!wild(X,Y,96)||FARMS.some(q=>Math.hypot(q[0]-X,(q[1]-Y)/S)<290))continue;FARMS.push([X,Y,rr(-18,14)])}
for(const[X,Y,rot]of FARMS)farm(X,Y,rot,4,rr(.78,.96));
// railway
path(rail);g.strokeStyle='#c9b79d';g.lineWidth=19;g.stroke();g.setLineDash([3,5]);path(rail);g.strokeStyle='#8d7763';g.lineWidth=13;g.stroke();g.setLineDash([]);for(const o of[-3,3]){path(rail.map(p=>[p[0],p[1]+o]));g.strokeStyle='#6b6470';g.lineWidth=1.3;g.stroke()}
// water
water(()=>path(DAR),26);
// the Godavari begins as a thread below Brahmagiri and widens as it goes
{const n=70;water(()=>path(river.slice(n)),46);const w=i=>7+39*(i/n)**1.300;for(const[c,e]of[['#e8dcbb',15],['#4f9bc9',2],['#69b3da',-8]])for(let i=0;i<n+1;i++){g.beginPath();g.moveTo(...river[i]);g.lineTo(...river[i+1]);g.strokeStyle=c;g.lineWidth=Math.max(2.500,e<0?w(i)*.83:e>9?w(i)+5+10*i/n:w(i)+2);g.stroke()}}
const lake=OF([[870,470],[960,410],[1100,395],[1200,440],[1210,500],[1110,545],[960,550],[880,520]],-118,275);blob(lake);g.strokeStyle='#e8dcbb';g.lineWidth=14;g.stroke();blob(lake);g.fillStyle='#4f9bc9';g.fill();blob(lake.map(p=>[922+(p[0]-922)*.93,747+(p[1]-747)*.88]));g.fillStyle='#69b3da';g.fill();
g.save();path(river.slice(40,166));g.strokeStyle='#69b3da';g.lineWidth=38;g.stroke();g.restore();
for(let i=0;i<260;i++){const p=river[40+Math.floor(R()*(river.length-40))];ripple(p[0]+rr(-14,14),p[1]+rr(-15,15),rr(5,13))}
for(let i=0;i<90;i++){const a=rr(0,6.28),d=Math.sqrt(R());ripple(922+Math.cos(a)*d*140,747+Math.sin(a)*d*58,rr(6,14))}
// runway
g.save();g.translate(3213,-61);g.scale(1,S);g.rotate(-.24);g.fillStyle='#8f8f9c';g.fillRect(-190,-24,380,48);g.fillStyle='#f3f0e9';for(let i=-8;i<8;i++)g.fillRect(i*22+3,-1.5,12,3);for(const e of[-1,1])for(let i=-2;i<3;i++)g.fillRect(e*172-8,i*8-2,16,3.5);g.restore();
// paved precincts
const pave=(p,c='#e4d9c6')=>{blob(p);g.fillStyle=c;g.fill();dabs(['#cdbfa8','#f2eadb'],260,Math.min(...p.map(q=>q[0])),Math.min(...p.map(q=>q[1])),Math.max(...p.map(q=>q[0])),Math.max(...p.map(q=>q[1])),.25,16)};
pave([[1985,930],[2050,800],[2250,760],[2420,840],[2440,980],[2330,1050],[2140,1055],[2020,1010]]);pave([[-660,1820],[-600,1735],[-460,1720],[-260,1755],[-140,1810],[-135,1940],[-230,1962],[-410,1932],[-600,1928]]);pave([[2540,1090],[2660,1045],[2790,1070],[2795,1200],[2690,1235],[2560,1220]],'#e9dcbf');
// the limit drawn as a line, on exactly the same points
for(const P of[TRI92,CITY]){path(P);g.closePath();g.lineJoin='round';const c_=P==CITY;g.strokeStyle=c_?'rgba(112,84,190,.38)':'rgba(112,84,190,.22)';g.lineWidth=c_?30:18;g.stroke();g.strokeStyle='#4a2f9e';g.lineWidth=c_?8:4.500;g.setLineDash([21,13]);g.stroke();g.setLineDash([])}
// the north arrow and all lettering are drawn by the page (LET in page.html), so they can change language
// ---------- 3D: hills first
const HB=hill(-522,2122,188,198,127,{seed:2.1,n:170});const HA=hill(130,2067,150,150,112,{seed:4.4,n:120});const HP=hill(1830,1860,180,165,105,{seed:1.2,n:110,steps:[[0,0],[.3,.3],[.34,.62],[.5,.7],[.54,1],[1,1.08]]});
for(const[X,Y,Hh,rx,ry,n]of[[-522,2122,HB,181,191,84],[130,2067,HA,144,144,44],[1830,1860,HP,170,155,34]])for(let i=0;i<n;i++){const a=rr(0,6.28),d=.2+.78*Math.sqrt(R()),dx=Math.cos(a)*rx*d,dy=Math.sin(a)*ry*d,z=Hh(dx,dy)[2];if(z<1)continue;const e=Math.abs(Hh(dx+6,dy)[2]-Hh(dx-6,dy)[2])+Math.abs(Hh(dx,dy+6)[2]-Hh(dx,dy-6)[2]);if(e>9)continue;up(z,()=>round(X+dx,Y+dy*S,rr(.38,.62)))}
{const p=(dx,dy,f)=>{const z=HB(dx,dy)[2];up(z,()=>f(-522+dx,2122+dy*S))};p(25,12,(x,y)=>shrine(at(x,y,0,.5),{c:'#6d6670',h:58,flag:1,rc:'#8a7f86'}));p(-25,22,(x,y)=>flag(at(x,y),0,0,0,44));}
{const z=HA(4,4)[2];up(z,()=>shrine(at(134,2070,0,.55),{c:'#f0a35c',flag:1}))}
// steps up Brahmagiri
for(let i=0;i<64;i++){const t=i/63,dx=(150-t*85+Math.sin(t*11)*20)*.62,dy=(285-t*235)*.62,z=HB(dx,dy)[2],M=at(-522+dx,2122+dy*S,Math.cos(t*11)*24);box(M,0,0,z,10,5,2.4,'#efe4cd')}
// Trimbakeshwar: black basalt temple in a walled court
{const M=at(-260,1860,-12,.84);box(M,0,14,0,250,262,5,'#cdc0ae');temple(T(M,0,-6,5),{c:'#7f7582',c2:'#968b97',plinth:'#b0a5a5',h:168,mini:6,flag:1});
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
{const t=tank(-510,1822,-8,176,168,4,.8,{apron:22,st:5,c:['#d9cbb6','#bfb09c']}),M=t.M;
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
for(let i=0;i<74;i++){const j=Math.floor(rr(g0,g1)),s=R()<.5?1:-1,k=Math.floor(rr(0,3)),q=bank(j,s*(34+k*9));if(FIND.some(f=>['barber','pind','saris'].includes(f[0])&&Math.hypot(f[1]-q[0],f[2]-q[1])<34))continue;man(q[0],q[1],{z:3+k*4.6})}for(let i=0;i<26;i++){const q=bank(Math.floor(rr(g0,g1)),rr(-20,20));man(q[0],q[1],{bath:1})}
// bridges
function bridge(i,len,rot,w=30,n=9){const p=river[i],M=at(p[0],p[1],rot);box(M,0,0,17,len,w,5,'#ded3c1');for(const s of[-1,1]){box(M,0,s*w/2,22,len,2,6,'#c4b6a2');for(let k=-3;k<4;k++)box(M,k*len/7,s*w/2,22,3,3,9,'#a3968c')}for(let k=-2;k<3;k++)box(M,k*len/6,0,0,8,w-2,17,'#b7a894');for(let k=0;k<n;k++)man(p[0]+rr(-.4,.4)*len*Math.cos(rot/57.3),p[1]+rr(-.4,.4)*len*Math.sin(rot/57.3)*S+rr(-4,4),{z:22})}
bridge(RI(2260,1172),140,-80);bridge(RI(2470,1300),130,-60);
// where the road to Trimbakeshwar and the railway cross the river
const crossing=l=>l.reduce((b,p,i)=>{const d=near(p[0],p[1],river);return d<b[0]?[d,i]:b},[1e9,0])[1];
{const l=RD.saputara,i=crossing(l),p=l[i],q=l[i+3];bridge(RI(p[0],p[1]),124,Math.atan2((q[1]-p[1])/S,q[0]-p[0])*57.300,28,4)}
{const i=crossing(rail),p=rail[i],a=rail[i-3],q=rail[i+3],M=at(p[0],p[1],Math.atan2((q[1]-a[1])/S,q[0]-a[0])*57.300);box(M,0,0,0,150,30,7,'#8a7f78');for(let k=-12;k<13;k++)box(M,k*6,0,7,2.400,17,1,'#6b5a4a');for(const s_ of[-1,1]){box(M,0,s_*4.500,8,150,1.200,1.200,'#4b4a55');box(M,0,s_*15,7,150,2,3,'#6f8794');box(M,0,s_*15,24,128,2,2.400,'#6f8794');for(let k=-5;k<6;k++)box(M,k*12.800,s_*15,8,2,2,17,'#7f97a4')}}
// where the Pune road crosses the railway south of the station, and the Darna at the city limit
const deck=(x,y,rot,len,w=32,h=17)=>{const M=at(x,y,rot);box(M,0,0,h,len,w,5,'#ded3c1');for(const s of[-1,1]){box(M,0,s*w/2,h+5,len,2,6,'#c4b6a2');box(M,s*(len/2+15),0,0,32,w,h*.55,'#d6c9b4')}for(let k=-2;k<3;k++)box(M,k*len/6,0,0,8,w-2,h,'#b7a894')};
const meet=(l,m)=>l.reduce((b,p,i)=>{const d=near(p[0],p[1],m);return d<b[0]?[d,i]:b},[1e9,0])[1],rotAt=(l,i)=>{const a=l[Math.max(0,i-2)],q=l[Math.min(l.length-1,i+2)];return Math.atan2((q[1]-a[1])/S,q[0]-a[0])*57.3};
{const l=RD.pune;for(const[m,n,h]of[[rail,86,30],[DAR,104,17]]){const i=meet(l,m);deck(l[i][0],l[i][1],rotAt(l,i),n,32,h)}}
// Kalaram: dark stone temple inside a white arcaded court
{const M=at(2580,880,8,.92);box(M,0,10,0,268,262,5,'#ddd0bc');temple(T(M,0,-8,5),{c:'#7b7179',c2:'#948a90',h:158,mini:5,sc:'#837980'});
 const wl='#f3eadb';for(const s of[-1,1]){box(M,s*126,10,5,20,262,3,wl);for(let i=0;i<14;i++)cyl(M,s*117,-112+i*19,8,2.2,2,20,wl,7);box(M,s*132,10,5,4,262,25,'#e6d9c4');box(M,s*126,10,28,24,264,4,'#c9603c')}
 box(M,0,-118,5,268,4,25,'#e6d9c4');box(M,0,-111,28,268,24,4,'#c9603c');for(let i=0;i<13;i++)cyl(M,-108+i*18,-102,8,2.2,2,20,wl,7);
 for(const s of[-1,1]){box(M,s*82,138,5,104,5,20,'#e6d9c4');box(M,s*82,138,25,106,8,3,'#c9603c')}box(M,-24,138,5,12,18,40,'#a3968c');box(M,24,138,5,12,18,40,'#a3968c');box(M,0,138,38,64,20,8,'#a3968c');box(M,0,138,46,40,16,14,wl);hip(M,0,138,60,40,16,10,'#c9603c',3);flag(M,0,138,70,22,SAF,.8)}
// Sita Gufa under its banyans
banyan(2708,722,.95);banyan(2812,742,.9);{const M=at(2760,790,6,.95);box(M,0,0,0,70,44,26,'#f3e2bd');box(M,0,22,0,18,3,19,'#4a3b46');for(const s of[-1,1])box(M,s*22,22,8,9,2,11,'#6b4f42');box(M,0,0,26,76,50,3,'#e0b45a');pyrRoof(M,0,0,29,44,30,20,'#e8b25a',4);flag(M,28,0,29,26)}
// Naroshankar: stone temple in a walled court with corner domes and the bell gate
{const M=at(2475,1105,-6,.74);box(M,0,6,0,190,170,6,'#cdc0ae');temple(T(M,0,-12,6,0,.86,.86,.86),{c:'#a3958c',c2:'#b8aa9f',h:118,mini:4});const w='#a89a8e';for(const s of[-1,1])box(M,s*92,6,6,8,170,18,w);box(M,0,-76,6,190,8,18,w);for(const s of[-1,1])box(M,s*58,90,6,74,8,18,w);for(const a of[-92,92])for(const b of[-76,90]){box(M,a,b,6,20,20,26,w);ball(M,a,b,32,10,'#c9b9a8',.9);cyl(M,a,b,40,1.2,0,8,GOLD,6)}box(M,-17,90,6,8,12,40,w);box(M,17,90,6,8,12,40,w);box(M,0,90,44,44,14,5,w);ball(M,0,90,34,7,GOLD,1.1);cyl(M,0,90,25,8,5,6,GOLD,12)}
// Kapaleshwar on its stair
{const M=at(2442,738,6,.8);box(M,0,0,0,120,100,10,'#bfb0a0');box(M,0,0,10,104,84,10,'#cdbfae');box(M,0,0,20,88,70,8,'#d9ccbb');for(let i=0;i<8;i++)box(M,0,66-i*3.4,0,34,6,3+i*3.4,'#e6dac5');shrine(T(M,0,-6,28,0,1.15,1.15,1.15),{c:'#e9dcc6',h:80,flag:1})}
// Sadhugram, Tapovan
for(let j=0;j<6;j++)for(let i=0;i<5;i++){const X=2588+i*43+(j%2)*16,Y=1075+j*27;if(j==2&&i>0&&i<4||X>2775)continue;tent(X,Y,rr(-6,6),pick(['#f7f1e4','#f7f1e4','#f0a35c','#f5c95e','#ee7424']),.84,(i+j)%2==0)}
marquee(2678,1130,0,.8);{const M=at(2572,1225,-14,.85);for(const s of[-1,1]){box(M,s*46,0,0,15,15,66,SAF);pyrRoof(M,s*46,0,66,20,20,16,GOLD,4);box(M,s*46,8,20,9,1,26,'#f5c95e')}box(M,0,0,58,108,11,16,'#d8443c');box(M,0,0,74,112,13,3,GOLD);for(let i=0;i<13;i++)ball(M,-42+i*7,7,55-Math.sin(i/12*3.14)*9,2.4,i%2?'#f08a1f':'#f5bf35',1,.02,1);flag(M,0,0,77,28)}
// akhada procession from the camp to Ramkund
{const l=bez([[2590,1215],[2560,1150],[2580,1040],[2500,1005],[2425,995]]);const n=l.length;for(let i=0;i<32;i++){const q=along(l,.04+i/32*.92);for(const o of[-7,7])man(q[0]+rr(-3,3),q[1]+o+rr(-2,2),{r:-90,robe:1,c:pick([SAF,SAF,'#f0b636','#f2f0ea']),flag:i%6==0&&o>0,staff:i%5==2,chattri:i%13==5&&o<0?pick(['#d8443c','#f0b636']):0,hair:pick(['#2a2430','#d9d4cb','#5a4a44']),s:1.08})}}
// Sula vineyards
vine(945,1036,214,176,-12);
{const M=at(975,1185,8,.9);box(M,0,0,0,92,48,30,'#f0d9b4');wins(M,0,0,0,92,48,30,1,18);hip(M,0,0,30,92,48,20,'#c9603c');box(M,58,8,0,28,34,44,'#e6b98c');hip(M,58,8,44,28,34,16,'#b9553a',4);box(M,-10,34,0,60,22,2,'#d9b483');for(let i=0;i<4;i++)cyl(M,-34+i*16,42,2,1.4,1.4,16,'#7c5a3c',5);box(M,-10,35,18,62,24,2,'#8fb04a')}
// Gangapur dam and falls
{const M=at(1089,795,64,1);for(let i=-4;i<5;i++){box(M,i*19,0,0,19.4,20,34,i%2?'#d9d2c6':'#cbc3b6');box(M,i*19,11,2,11,5,26,'#8fa9bb')}box(M,0,0,34,178,24,4,'#efe8db');for(const s of[-1,1])box(M,0,s*11,38,178,1.6,4,'#b7ab9b');box(M,-70,0,38,20,18,18,'#f3eadb');hip(M,-70,0,56,20,18,9,'#c9603c',3)}boat(892,745,14,SAF,.8);boat(992,773,-12,'#3a6fa8',.7);
{const M=at(1502,892,50,.95);for(let i=0;i<26;i++){const a=rr(-60,60),b=rr(-34,8);if(Math.abs(a)<20&&b>-14)continue;put(new THREE.DodecahedronGeometry(rr(9,19),0),T(M,a,b,rr(2,14),rr(0,6),1,.8,1),pick(['#8d7a6d','#7c6b61','#a08c7c']),.05)}for(let i=0;i<9;i++)box(M,-18+i*4.5,2,0,4.6,5,rr(27,31),i%2?'#f3fafc':'#bfe0ee');for(let i=0;i<13;i++)ball(M,rr(-24,24),rr(6,16),2,rr(4,7),'#fbfdfd',.6)}
// Pandavleni facade cut into the cliff, and the white stupa at its foot
{const z0=26;for(let k=0;k<9;k++){const a=(k-4)*.17+1.5708,X=1830+Math.cos(a)*180*.735,Yp=Math.sin(a)*165*.735,M=at(X,1860+Yp*S,-(a*57.3-90),1,z0+((k*7)%3)*1.5);box(M,0,-3,0,27,16,30,'#a58569');box(M,0,5.5,2,21,1.6,19,'#2f2a36');for(const s of[-7,0,7])cyl(M,s,7,2,1.8,1.5,19,'#c2a283',7);box(M,0,6,21,25,4,3.5,'#c2a283');box(M,0,6.5,25,17,2,4,'#6b5648')}
 const M=at(1905,1694,0,.82);cyl(M,0,0,0,46,46,5,'#e6dac5',28);cyl(M,0,0,5,38,38,7,'#f7f2e8',28);put(new THREE.SphereGeometry(33,30,14,0,6.2832,0,1.5708),T(M,0,0,12),'#fbf7ee',.006);box(M,0,0,43,13,13,8,GOLD);for(let i=0;i<4;i++)cyl(M,0,0,51+i*4,6-i*1.2,5-i*1.2,2.4,GOLD,12)}
// railway station and train
{const M=at(2648,1652,122,1);box(M,0,0,0,250,46,34,'#f3e2bd');wins(M,0,0,0,250,46,34,2,16,'#6b4f42');gable(M,0,0,34,250,46,18,'#c9603c',5,'#f3e2bd');box(M,0,10,0,62,54,50,'#efd4a0');for(const a of[-18,0,18]){box(M,a,37.5,0,12,1.6,26,'#5d6f86');cyl(M,a,37,24,0,0,0,WIN,3)}hip(M,0,10,50,62,54,22,'#b9553a',5);box(M,0,38.5,33,58,2,9,'#f5c12e');for(const s of[-1,1]){box(M,s*102,6,0,34,52,40,'#efd4a0');hip(M,s*102,6,40,34,52,16,'#b9553a',4)}
 box(M,0,-52,0,330,22,7,'#d9d2c6');for(let i=0;i<13;i++)cyl(M,-150+i*25,-52,7,1.5,1.5,25,'#6b7a86',6);box(M,0,-52,32,322,30,2.5,'#8fa9bb')}
for(let c=0;c<9;c++){const a=along(rail,.34+c*.036),M=at(a[0],a[1],a[2]);const k=c==8;box(M,0,0,4,k?60:66,18,22,k?'#d8443c':'#3f77ad');box(M,0,0,26,k?56:64,15,2.5,k?'#a9352f':'#cfd6de');shining(.8,()=>box(M,0,0,14,k?40:62,18.8,7,'#e9eef2'));if(!k)for(let i=-3;i<4;i++)box(M,i*9,0,14,2,19.4,7,'#3f77ad')}
// Mela bus stand
{const M=at(1930,1235,-4,.95);for(const y of[-26,24]){box(M,0,y,0,170,30,3,'#d9d2c6');for(let i=0;i<7;i++)cyl(M,-72+i*24,y,3,1.8,1.8,28,'#6b7a86',6);box(M,0,y,31,178,36,3,'#f5c95e');for(let i=0;i<5;i++)box(M,-70+i*36,y,34,12,36.4,.6,SAF)}box(M,-108,0,0,38,60,40,'#f3eadb');wins(M,-108,0,0,38,60,40,2,14);box(M,-108,0,40,42,64,3,'#c9603c')}
bus(1912,1235,-4,'#d8443c');bus(1988,1231,-4,SAF);bus(1940,1272,-4,'#3f8a6a',.95);
// airport
{const M=at(3143,34,-14,1);box(M,0,0,0,150,44,24,'#e9eef2');box(M,0,22.6,4,140,1.4,15,'#6f9dbd');for(let i=0;i<12;i++)box(M,-66+i*12,23.4,4,1.6,1.6,15,'#f8f3e8');gable(M,0,0,24,150,44,9,'#8fb4cc',6,'#e9eef2');cyl(M,-98,0,0,8,7,58,'#f3eadb',10);cyl(M,-98,0,58,14,16,12,'#6f9dbd',10);cyl(M,-98,0,70,17,15,4,'#c9603c',10)}
{const M=at(3263,-81,-14+90,1.15,3);cyl(T(M,0,0,14).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),0,0,-46,9,9,86,'#fbf8f2',14);ball(T(M,0,46,14),0,0,0,9,'#fbf8f2',1);for(const s of[-1,1]){const q=new THREE.Shape([[s*6,12],[s*62,-14],[s*62,-24],[s*6,-10]].map(p=>new THREE.Vector2(p[0],p[1])));put(new THREE.ExtrudeGeometry(q,{depth:2.4,bevelEnabled:false}).rotateX(Math.PI/2),T(M,0,0,13),'#dfe4ea');cyl(T(M,s*24,8,8).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),0,0,-8,4,4,16,SAF,10);box(M,s*13,-44,16,20,9,2,'#dfe4ea')}box(M,0,-44,18,2.4,15,24,SAF);box(M,0,2,16.5,18.6,60,2.4,'#5d6f86')}
// market
for(const[X,Y,r]of[[2150,1235,10],[2210,1255,10],[2270,1275,10],[2165,1290,10],[2330,1300,10],[2240,1320,10]]){const M=at(X,Y,r,1);box(M,0,0,0,34,20,11,'#b98a5a');for(const a of[-17,17])for(const b of[-11,11])cyl(M,a,b,0,1,1,28,'#7c5a3c',5);rec('stall',M);shining(.45,()=>gable(M,0,0,27,38,28,9,(R(),['#d8443c',SAF,'#f0b636','#3f8a6a'][Math.floor(X/10)%4]),3,'#f8efdc'));for(let i=0;i<9;i++)ball(M,-13+(i%5)*6.5,i>4?5:-3,12,3,pick([SAF,'#f0b636','#6fa04a','#8a4a7a']),1,.02,1)}
// ---------- houses, placed by hand in neighbourhoods
const HOUSES=[[-300,2062,-10,1],[-300,2130,10,1],[-100,2120,-14,1],[-90,1880,10,1],[-212,2072,8,1],[-262,2180,-8,1],[-96,2182,14,1],[-60,2060,-10,1],[-84,1960,6,1],[-345,2185,-6,1]];
const FIELDS=FARMS;
for(const[X,Y,a,w,q]of ROWS){const M=at(X,Y,a,.9);w?wada(M,{a:q,b:58}):rowhouse(M,q,38);HOUSES.push([X,Y])}
const gapH=(X,Y,d)=>!HOUSES.some(p=>Math.hypot(p[0]-X,(p[1]-Y)/S)<d)&&!FARMS.some(f=>Math.abs(f[0]-X)<120&&Math.abs(f[1]-Y)<84);
const fill=(n,k,m,d,zs,s0=.86)=>{for(let i=0,c=0;i<9000&&c<n;i++){const z=pick(zs),X=z[0]+rr(-z[2],z[2]),Y=z[1]+rr(-z[3],z[3]);if(!free(X,Y,m)||!gapH(X,Y,d))continue;const up_=k!='new'||[30,58].every(d=>free(X,Y-d,20));house(X,Y,rr(-16,16),s0*rr(.94,1.06),up_?k:'bung');HOUSES.push([X,Y]);c++}};
// workshops at Satpur and Ambad, on the western side
fill(9,'shed',58,112,[[1330,1230,90,60],[1330,1480,70,150],[1700,1560,70,60]],.8);
// newer Nashik: Gangapur Road, College Road, the roads to Mumbai and Pune, and Nashik Road
fill(74,'new',34,68,[[1620,1180,260,100],[1750,1430,200,110],[2650,1500,240,170],[2350,1700,180,110],[2880,1640,100,140],[2120,1640,200,70]]);
fill(34,'new',34,74,[[2050,480,120,140],[2850,620,170,150],[3050,640,120,120],[2350,480,120,80],[1450,1010,120,60],[2620,1860,180,90]]);
HOUSES.slice(0,10).forEach(h=>house(h[0],h[1],h[2]+rr(-3,3),.92,'old'));
for(const[id,X,Y]of FIND)DRAW[id](X,Y);
// ---------- the hill country of the Trimbakeshwar taluka: villages, low hills and woods
const TK=[...OUT,[-90,765,290,60]];
for(const[x,y,a,b,h]of TH){if(x==-990)continue;const H_=hill(x,y,a,b,h,{seed:x*.01+3,n:90});for(let i=0;i<20;i++){const u=rr(0,6.28),d=.25+.75*Math.sqrt(R()),dx=Math.cos(u)*a*d,dy=Math.sin(u)*b*d,z=H_(dx,dy)[2];if(z>1&&Math.abs(H_(dx+6,dy)[2]-H_(dx-6,dy)[2])<8)up(z,()=>round(x+dx,y+dy*S,rr(.34,.5)))}TK.push([x,y-20,a,b*S+34])}
const freeT=(x,y,m)=>[[0,0],[1,0],[-1,0],[0,1],[0,-1]].every(d=>inTri(x+d[0]*m,y+d[1]*m*.7))&&!TK.some(k=>Math.abs(x-k[0])<k[2]+m*.4&&Math.abs(y-k[1])<k[3]+m*.4)&&near(x,y,river)>m+42&&[...Object.values(RD),...lanes].every(l=>near(x,y,l)>m+8);
const TF=FARMS,clear=(x,y,L,d)=>L.every(q=>Math.hypot(q[0]-x,(q[1]-y)/S)>d);
// villages: small groups of tiled houses along the lanes of the open country
for(let i=0,n=0;i<9000&&n<62;i++){const X=rr(OX,OX+W),Y=rr(OY,OY+H);if(!wild(X,Y,70)||!clear(X,Y,TF,190)||HOUSES.some(p=>p[2]=='v'&&Math.hypot(p[0]-X,(p[1]-Y)/S)<300))continue;const c=3+Math.floor(R()*5),w=X<700;for(let q=0;q<c;q++){const x=X+rr(-105,105),y=Y+rr(-62,62);if(wild(x,y,30)&&clear(x,y,HOUSES,70)){house(x,y,rr(-25,25),rr(.8,.95),w||R()<.6?'village':'old');HOUSES.push([x,y])}}HOUSES.push([X,Y,'v']);n++}
// Ozar, the small town at the airport turn
for(let i=0,n=0;i<900&&n<16;i++){const x=3440+rr(-150,170),y=250+rr(-90,95);if(wild(x,y,32)&&clear(x,y,HOUSES,74)){house(x,y,rr(-20,20),rr(.84,.96),'old');HOUSES.push([x,y]);n++}}
// ---------- planting
OF([[930,620,7,50,14,.4],[1150,610,5,30,16,.4],[960,340,9,70,16,.5]],-118,275).concat([[830,1230,7,30,16,.5],[2993,-96,8,20,40,.6],[3383,24,10,40,20,.6],[3283,-161,8,80,10,.6]]).forEach(q=>grove(...q));
{const Q=[];for(let i=0;i<40000&&Q.length<560;i++){const X=rr(OX-10,OX+W+10),Y=rr(OY,OY+H+30),w=X<800;if(!w&&R()<.5||!wild(X,Y,26)||!clear(X,Y,HOUSES,70)||!clear(X,Y,FARMS,136)||!clear(X,Y,Q,w?104:128))continue;Q.push([X,Y]);grove(X,Y,w?3+Math.floor(R()*4):1+Math.floor(R()*4),36,16)}}
{const T=[];for(let i=0;i<6000&&T.length<190;i++){const X=rr(1140,3230),Y=rr(330,2140);if(!free(X,Y,34)||HOUSES.some(h=>Math.hypot(h[0]-X,(h[1]-Y)/S)<56)||T.some(q=>Math.hypot(q[0]-X,(q[1]-Y)/S)<62)||FIELDS.some(f=>Math.hypot(f[0]-X,(f[1]-Y)/S)<130))continue;T.push([X,Y]);grove(X,Y,1+Math.floor(R()*2.6),20,9)}}
// trees along the main roads
for(const k in RD){let e=1,q=0;const l=RD[k];for(let i=1;i<l.length;i++){q+=Math.hypot(l[i][0]-l[i-1][0],(l[i][1]-l[i-1][1])/S);if(q<92)continue;q=0;e=-e;const a=Math.atan2((l[i][1]-l[i-1][1])/S,l[i][0]-l[i-1][0]),X=l[i][0]-Math.sin(a)*27*e,Y=l[i][1]+Math.cos(a)*27*e*S;if((inCity(X,Y)||inTri(X,Y))&&near(X,Y,river)>52&&FL.every(m=>m==l||near(X,Y,m)>24)&&clear(X,Y,HOUSES,44)&&!KEEP.some(z=>Math.abs(X-z[0])<z[2]&&Math.abs(Y-z[1])<z[3]))tree(X,Y,.62,pick(['neem','rain','neem','rain','mango','gul','copper']))}}
[[1900,1040],[2120,1185],[1690,1040],[2620,1385],[2480,1352]].forEach(p=>banana(...p));

[[1930,1130],[2080,1165],[2390,1330],[2560,1390],[2330,1110],[2690,1360],[1640,1050],[1240,860],[3060,1390]].forEach(p=>palm(p[0],p[1],rr(.9,1.15)));
// ---------- people and traffic
const CARS=[];{const no=[river,DAR,rail],C=['#d8443c','#f2f0ea','#f0b636','#3a6fa8','#3f8a6a',SAF];for(const k in RD){const n={mumbai:6,pune:6,dhule:6,trimbak:8,peth:4,dindori:3,gangapur:2,sambhaji:3,ghoti:3,jawhar:3,saputara:3}[k];for(let i=0;i<n;i++){const t=(i+.5+rr(-.25,.25))/n,q=along(RD[k],t);if(q[0]<OX+60||q[0]>OX+W-60||q[1]<OY+60||q[1]>OY+H-60||no.some(l=>near(q[0],q[1],l)<78)||inCity(q[0],q[1])&&near(q[0],q[1],[HUB,HUB,HUB])<330||CARS.some(c=>{const p=along(RD[c[0]],c[1]);return Math.hypot(p[0]-q[0],p[1]-q[1])<120}))continue;CARS.push([k,t,pick(C),i%3==1])}}}// people keep out of the way of vehicles, of the water and of the two decks on the Pune road
window.VEH=[...CARS.map(q=>along(RD[q[0]],q[1])),...[.34,.74].map(t=>along(AIR,t)),...[rail,DAR].flatMap(m=>{const l=RD.pune,i=meet(l,m);return[-3,-1,1,3].map(d=>l[Math.max(0,i+d*2)])})];
for(const k in RD){const n={mumbai:34,pune:30,peth:26,dindori:18,dhule:18,gangapur:14,trimbak:70,sambhaji:8,ghoti:16,jawhar:14,saputara:14}[k];crowd(RD[k],n,.02,1,9)}
crowd(RD.trimbak,18,0,.06,10);for(const[X,Y,a,b,n]of[[2080,1040,40,8,8],[2270,1055,70,8,14],[2430,960,10,40,8],[2590,985,60,8,14],[-245,1992,70,8,18],[-505,1928,80,5,12],[2680,1235,90,6,10],[2230,1275,90,40,26],[1930,1295,80,8,12],[2560,1690,26,30,12],[1800,1998,70,8,9],[1905,1738,40,6,6],[975,1232,40,6,6],[3143,69,60,8,7]])for(let i=0;i<n;i++)man(X+rr(-a,a),Y+rr(-b,b));
for(const[k,t,c,f]of CARS){const q=along(RD[k],t);(f?bus:car)(q[0],q[1]+3,q[2],c,f?.82:.9)}
for(const[x,y,a,c]of[[2100,1088,0,SAF],[2360,1200,30,'#f0b636'],[2610,1343,4,'#d8443c'],[1740,986,0,'#3a6fa8']]){const p=river[RI(x,y)];boat(p[0],p[1],a,c,.8)}

// ---------- added last, so that nothing drawn before them moves
// Artillery Centre: a low hall with two old guns on the lawn
{const M=at(2296,1862,-8,.9);box(M,0,0,0,96,34,24,'#efe3c8');wins(M,0,0,0,96,34,24,1,14);hip(M,0,0,24,96,34,15,'#7f8f5a',4);box(M,0,18,0,16,4,20,'#e3d2ae');flag(M,-58,6,0,48,SAF);for(const q of[-1,1]){const G=T(M,q*32,44,0,-.5);for(const w of[-1,1])put(new THREE.CylinderGeometry(7,7,2.4,14),T(G,w*8,0,7).multiply(new THREE.Matrix4().makeRotationZ(Math.PI/2)),'#5c4a38');put(new THREE.CylinderGeometry(2.2,3.6,38,10),T(G,0,8,13).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2-.28)),'#4d5a4a');box(G,0,-10,3,5,24,3,'#5c6a4a')}}
// All Religion Temple, Tapovan (position approximate): white, with towers in different styles
{const M=at(2742,1262,-4,.8);box(M,0,6,0,104,60,7,'#d9ccbb');box(M,0,0,7,88,40,24,'#fbf3e4');for(let i=-3;i<4;i++)box(M,i*11.5,20.5,9,6.500,1.500,16,'#4a3b46');box(M,0,0,31,94,46,3,'#e8b25a');spire(M,0,-2,34,17,46,'#f0a35c',{n:13,mini:2});for(const q of[-1,1]){ball(M,q*31,0,39,11,q<0?'#8fc0a9':'#f3f0ea',.95);cyl(M,q*31,0,48,1.300,0,9,GOLD,6)}flag(M,44,10,7,40,'#f2f0ea',.8)}
// by Ramkund: the pavilion and marble memorial at Gandhi Talav, and Dutondya Maruti by the river (positions approximate)
maruti(at(1862,892,0,.62));pavilion(at(1934,905,0,.56));gandhi(at(1982,886,0,.56));
// traffic on the airport road
for(const[t,c,f]of[[.34,'#f2f0ea'],[.74,'#3a6fa8',1]]){const q=along(AIR,t);(f?bus:car)(q[0],q[1]+3,q[2],c,f?.8:.88)}
// places of the district map that fall inside this picture, drawn here at their own spot, so that nothing vanishes on the way in
const enlarge=(X,Y,s,fn)=>{const n=pos.length,Z=Y/S;fn();for(let i=n;i<pos.length;i+=3){pos[i]=X+(pos[i]-X)*s;pos[i+1]*=s;pos[i+2]=Z+(pos[i+2]-Z)*s}};
enlarge(2110,-70,2.1,()=>FORT.ramshej(2110,-70));
{const M=at(463,1780,-6,1.25);box(M,0,0,0,84,44,26,'#f3e6c8');for(let i=-3;i<4;i++)cyl(M,i*12,25,0,2,2,24,'#fffaf0',8);box(M,0,24,24,88,10,4,'#e6d2a4');hip(M,0,0,26,84,44,14,'#c9603c',4);cyl(M,0,30,28,9,9,3,GOLD,18);box(M,0,22.500,2,14,1.500,18,'#4a3b46')}
{const X=-990,Y=1760,F=hill(X,Y,96,82,92,{seed:3.3,n:110,steps:[[0,0],[.2,.1],[.28,.86],[1,1]]});for(let i=0;i<7;i++)box(at(X-20+i*7,Y+53*S,0,1),0,18,0,8,8,rr(82,90),i%2?'#f3fafc':'#bfe0ee');for(let i=0;i<9;i++)ball(at(X+rr(-30,30),Y+80*S+rr(-6,8)),0,0,3,rr(5,8),'#fbfdfd',.6)}
