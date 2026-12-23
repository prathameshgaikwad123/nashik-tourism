// The whole district at one true scale. Landmarks are models, drawn larger than life, standing on their real positions.
const TA=Object.entries(TALUKA),inD=(x,y)=>inside(DISTRICT,x,y),inN=(x,y)=>inside(NMC,x,y),inT=(x,y)=>inside(TALUKA.Trimbakeshwar,x,y);
const rivers=Object.values(RIVER).map(l=>l.length>3?bez(l.filter((_,i)=>i%2==0||i==l.length-1),6):l),god=bez(RIVER.godavari,8),roads=Object.values(ROADS),rails=RAIL.map(l=>bez(l,16));
const st=(p,c,w)=>{path(p);g.strokeStyle=c;g.lineWidth=w;g.stroke()};g.lineCap=g.lineJoin='round';
// ---------- ground: every taluka in its own quiet green
const TC=['#b9ce6a','#c6d67e','#adc45c','#c0d274','#b3c964'],TO={Trimbakeshwar:'#d5d877',Nashik:'#bfd272',Igatpuri:'#a9c25a',Peth:'#a4be58',Surgana:'#abc55f',Dindori:'#c3d47a',Kalwan:'#b4ca67',Baglan:'#c2d37c',Deola:'#b2c865',Malegaon:'#cbd58a',Nandgaon:'#bccd74',Chandwad:'#c5d480',Niphad:'#b0c85f',Yeola:'#c9d687',Sinnar:'#bdcf72'};
path(DISTRICT);g.closePath();g.fillStyle='#bfd272';g.fill();
for(const[k,p]of TA){path(p);g.closePath();g.fillStyle=TO[k]||TC[0];g.fill();const xs=p.map(q=>q[0]),ys=p.map(q=>q[1]),b=[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)];dabs(['#87a63c','#dbe594','#9fbb4e','#cfdd84'],Math.round((b[2]-b[0])*(b[3]-b[1])/240),...b,.24,22)}
for(const[k,p]of TA){path(p);g.closePath();g.setLineDash([2,9]);g.strokeStyle='#5d7a35';g.globalAlpha=.75;g.lineWidth=3.2;g.stroke();g.setLineDash([]);g.globalAlpha=1}
// the city, a lighter built-up patch
path(NMC);g.closePath();g.fillStyle='#e2dcbc';g.fill();dabs(['#d2d2a0','#f0e8d2','#c9d08d'],900,1060,1780,1490,2150,.4,16);
// fields
const Y=['#e9cf72','#d9b955'],Gf=['#b5cd5c','#8eae42'],Or=['#dfa35a','#cc8d45'],Vn=['#9dbb55','#6f9440'];
const FD=[];
// water
{const tip=(l,w)=>{const p=l[0];g.fillStyle='#69b3da';g.beginPath();g.ellipse(p[0],p[1],w*.7,w*.5,0,0,7);g.fill()};for(const[c,e]of[['#e8dcbb',15],['#4f9bc9',2],['#69b3da',-8]]){for(const l of rivers){path(l);g.strokeStyle=c;g.lineWidth=Math.max(3,(e<0?9-3.500:9+e));g.stroke()}path(god);g.strokeStyle=c;g.lineWidth=17+e;g.stroke()}for(const l of rivers)tip(l,9)}
for(const p of Object.values(LAKE)){path(p);g.closePath();g.strokeStyle='#e8dcbb';g.lineWidth=9;g.stroke();g.fillStyle='#5aa6d0';g.fill()}
const lake=(p)=>{blob(p);g.strokeStyle='#e8dcbb';g.lineWidth=11;g.stroke();blob(p);g.fillStyle='#4f9bc9';g.fill();const c=p.reduce((a,q)=>[a[0]+q[0]/p.length,a[1]+q[1]/p.length],[0,0]);blob(p.map(q=>[c[0]+(q[0]-c[0])*.9,c[1]+(q[1]-c[1])*.84]));g.fillStyle='#69b3da';g.fill()};
lake([[985,1905],[1020,1868],[1062,1872],[1080,1895],[1050,1922],[1010,1930]]);lake([[1845,1935],[1880,1908],[1935,1912],[1965,1938],[1930,1962],[1875,1964]]);
for(let i=0;i<150;i++){const p=god[Math.floor(R()*god.length)];ripple(p[0]+rr(-4,4),p[1]+rr(-4,4),rr(3,6))}
// roads and rail
for(const l of roads)st(l,'#c4beb3',13);for(const l of roads)st(l,'#f8f5ee',10.5);
st([[1488,1722],[1503,1748],[1507,1774],[1496,1799]],'#c4beb3',10);st([[1488,1722],[1503,1748],[1507,1774],[1496,1799]],'#f8f5ee',7.500);
// little bridges wherever a road or a railway crosses a river
{const X=(a,b,c,d)=>{const r=(b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0]);if(!r)return;const t=((c[0]-a[0])*(d[1]-c[1])-(c[1]-a[1])*(d[0]-c[0]))/r,u=((c[0]-a[0])*(b[1]-a[1])-(c[1]-a[1])*(b[0]-a[0]))/r;return t>=0&&t<=1&&u>=0&&u<=1?[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,Math.atan2(b[1]-a[1],b[0]-a[0])]:0};window.SPAN=[];
 for(const l of[...roads,...rails])for(let i=1;i<l.length;i++)for(const w of[...rivers,god])for(let j=1;j<w.length;j++){const q=X(l[i-1],l[i],w[j-1],w[j]);if(q&&!SPAN.some(p=>Math.hypot(p[0]-q[0],p[1]-q[1])<14))SPAN.push([...q,w==god?17:11,rails.includes(l)])}}
for(const l of rails){st(l,'#c9b79d',12);g.setLineDash([3,5]);st(l,'#6b5a4b',7);g.setLineDash([])}
for(const[x,y,a,w,t]of SPAN){g.save();g.translate(x,y);g.rotate(a);const L=w+13;if(!t){g.fillStyle='#f3ead8';g.fillRect(-L/2,-7,L,14)}g.fillStyle='#8d7f70';for(const s of[-1,1])g.fillRect(-L/2,s*8-1.500,L,3);g.restore()}
// beyond the district everything fades into the paper, so the shape reads
g.save();g.beginPath();g.rect(0,0,W,H);DISTRICT.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.clip('evenodd');g.fillStyle='rgba(241,238,230,.45)';g.fillRect(0,0,W,H);for(let i=0;i<46;i++){const u=i/46;g.lineWidth=2*(46-i)*7}g.restore();
{const q=(x0,y0,x1,y1,x,y,w,h)=>{const a=g.createLinearGradient(x0,y0,x1,y1);a.addColorStop(0,PAPER);a.addColorStop(.35,PAPER);a.addColorStop(1,'rgba(241,238,230,0)');g.fillStyle=a;g.fillRect(x,y,w,h)};q(0,0,200,0,0,0,200,H);q(W,0,W-150,0,W-150,0,150,H);q(0,0,0,180,0,0,W,180);q(0,H,0,H-110,0,H-110,W,110);for(const[x,y,s]of[[3100,2432,150],[3320,825,120],[3080,270,110],[2556,2416,80],[660,2750,90],[215,2110,80],[3030,2100,80]]){const a=g.createRadialGradient(x,y,0,x,y,s);a.addColorStop(0,PAPER);a.addColorStop(.3,PAPER);a.addColorStop(1,'rgba(241,238,230,0)');g.save();g.beginPath();g.rect(0,0,W,H);DISTRICT.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.clip('evenodd');g.fillStyle=a;g.fillRect(x-s,y-s,2*s,2*s);g.restore()}}
// the borders: district, and the two Kumbh places inside it
const edge=(p,w,c='#4a2f9e',h='rgba(112,84,190,.28)')=>{path(p);g.closePath();g.strokeStyle=h;g.lineWidth=w*3.4;g.stroke();g.strokeStyle=c;g.lineWidth=w;g.setLineDash([w*3.4,w*2.1]);g.stroke();g.setLineDash([])};
edge(DISTRICT,7);edge(TALUKA.Trimbakeshwar,4.6,'#c2470c','rgba(226,86,15,.26)');edge(NMC,4.6,'#c2470c','rgba(226,86,15,.26)');
// the north arrow, the scale bar and all lettering are drawn by the page (LET in page.html), so they can change language
// ---------- what the filler keeps clear of
const LT=[[800,1000],[800,1300],[1420,900],[2150,460],[2860,640],[2030,1120],[2230,1480],[2790,1090],[1150,1620],[2030,1800],[2360,1790],[1930,2470],[1150,2560],[500,1690],[640,1690],[1215,2174]],clearL=(x,y,m)=>LT.every(l=>Math.abs(l[0]-x)>150+m||y<l[1]-40-m||y>l[1]+48+m);
const KEEP=[];const keep=(x,y,a,b)=>KEEP.push([x,y,a,b]);
const hl=(x,y,a,b,h,o={})=>{const F=hill(x,y,a,b,h,{seed:x*.013+y*.007,n:o.n||80,...o});keep(x,y-h*.35,a+8,b*S+h*.4);for(let i=0;i<(o.t??a/5);i++){const u=rr(0,6.28),d=.25+.75*Math.sqrt(R()),dx=Math.cos(u)*a*d,dy=Math.sin(u)*b*d,z=F(dx,dy)[2];if(z>1&&Math.abs(F(dx+5,dy)[2]-F(dx-5,dy)[2])<7)up(z,()=>round(x+dx,y+dy*S,rr(.26,.4)))}return{F,on:(dx,dy,f)=>up(F(dx,dy)[2],()=>f(x+dx,y+dy*S))}};
// Trimbakeshwar, in its real place: Brahmagiri behind the temple, Anjaneri to the east
{const b=hl(740,2140,60,64,58);b.on(6,6,(x,y)=>shrine(at(x,y,0,.3),{c:'#6d6670',h:58,flag:1}));temple(at(800,2085,-10,.5),{c:'#7f7582',c2:'#968b97',plinth:'#b0a5a5',h:168,mini:5,flag:1});keep(800,2050,60,95);
 const a=hl(874,2126,42,44,38);a.on(0,2,(x,y)=>shrine(at(x,y,0,.32),{c:'#f0a35c',flag:1}));
 const M=at(748,2076,-8,.2);box(M,0,0,0,170,160,16,'#d9cbb6');box(M,0,0,16,120,110,1,'#69b3da');for(const s of[-1,1]){box(M,s*72,0,16,14,150,24,'#a3968c');}box(M,0,-72,16,158,14,24,'#a3968c');keep(748,2074,24,20);for(let i=0;i<16;i++)man(800+rr(-50,50),2140+rr(-8,20),{s:.72})}
// Nashik: Ramkund and the old city, houses to fill the limit
{const M=at(1262,1938,-7,.44);const ring=(ia,ib,oa,ob,z,c)=>{const w=(oa-ia)/2,d=(ob-ib)/2;box(M,0,-(ib+d)/2,0,oa,d,z,c);box(M,0,(ib+d)/2,0,oa,d,z,c);box(M,-(ia+w)/2,0,0,w,ib,z,c);box(M,(ia+w)/2,0,0,w,ib,z,c)};ring(300,200,390,290,24,'#e9dfcc');ring(270,170,300,200,16,'#d3c2a6');ring(240,140,270,170,8,'#e6d8bf');box(M,0,0,0,240,140,4,'#69b3da');
 for(const[x,c]of[[-140,'#857b85'],[-70,'#f2ede3'],[2,'#f0a35c'],[74,'#857b85'],[142,'#f2ede3']])shrine(T(M,x,-122,24,0,.95,.95,.95),{c,h:64,flag:1});for(const[x,y,c]of[[-172,60,SAF],[172,-20,'#d8443c'],[172,80,'#f0b636']]){const v=V(x,24,y).applyMatrix4(M);up(v.y,()=>umb(v.x,v.z*S,c,.55))}
 {const on=(x,y,z,o)=>{const v=V(x,z,y).applyMatrix4(M);man(v.x,v.z*S,{s:.66,z:v.y,...o})};for(let i=0;i<20;i++)on(rr(-106,106),rr(-56,56),4,{bath:1});for(let i=0;i<30;i++){const k=Math.floor(rr(0,3)),z=8+k*8,e=R()<.5?1:-1;R()<.6?on(rr(-140,140),e*(78+k*17),z):on(e*(128+k*16),rr(-70,70),z)}}keep(1262,1915,96,70);
 const M2=at(1330,2062,-52,.46);box(M2,0,0,0,150,44,30,'#f3e2bd');wins(M2,0,0,0,150,44,30,2,16,'#6b4f42');gable(M2,0,0,30,150,44,18,'#c9603c',5,'#f3e2bd');keep(1330,2055,46,46)}
// Gangapur Dam and vineyards
{const M=at(1082,1895,75,.5);for(let i=-3;i<4;i++)box(M,i*19,0,0,19,20,30,i%2?'#d9d2c6':'#cbc3b6');box(M,0,0,30,140,24,4,'#efe8db');keep(1060,1890,70,40);for(let r=0;r<5;r++)for(let i=0;i<8;i++)lump(at(1037+i*9+r*2,1932+r*9,0,.6),0,0,5,6,pick(['#4f8a3c','#5c9644']),1);keep(1072,1952,55,35)}
// Saptashrungi: the shrine set in the cliff of its hill, with the steps up
{const b=hl(1532,1184,70,66,88,{steps:[[0,0],[.25,.22],[.3,.5],[.45,.56],[.5,1],[1,1.05]]});b.on(4,37,(x,y)=>shrine(at(x,y,0,.5),{c:'#f1ece2',sc:'#f0a35c',flag:1}));for(let i=0;i<22;i++){const dy=64-i*1.25,z=b.F(4+Math.sin(i*.6)*5,dy)[2];if(z>0)box(at(1536+Math.sin(i*.6)*5,1184+dy*S),0,0,z,12,4,2.4,'#efe4cd')}}
// the Satmala range runs east from here: Dhodap, Chandwad, Ankai
{const b=hl(1721,1190,70,58,84,{steps:[[0,0],[.3,.35],[.4,.45],[.46,.9],[1,1.05]]});b.on(0,0,(x,y)=>flag(at(x,y,0,.7),0,0,0,44));hl(1610,1200,42,38,40);{const k=hl(1868,1212,48,42,62,{steps:[[0,0],[.28,.3],[.38,.42],[.46,.92],[1,1.06]]});k.on(0,0,(x,y)=>flag(at(x,y,0,.6),0,0,0,42))}hl(1972,1240,40,36,36);hl(2225,1308,46,40,40);hl(2330,1330,42,36,34);const k=hl(2428,1582,38,34,42);k.on(0,0,(x,y)=>flag(at(x,y,0,.55),0,0,0,40))}
// Hatgad above the Saputara road, and Galna in the far north-east
for(const[x,y]of[[1249,882],[2669,420]]){const b=hl(x,y,46,42,54,{steps:[[0,0],[.26,.28],[.36,.44],[.44,.92],[1,1.04]]});b.on(0,0,(a,c)=>flag(at(a,c,0,.62),0,0,0,42))}
// Malegaon: the ground fort by the river, four round bastions and a gate
{const M=at(2678,800,-6,.36);for(const s of[-1,1]){box(M,s*78,0,0,10,120,40,'#b7a08a');box(M,0,s*60,0,156,10,40,'#b7a08a');for(let i=0;i<8;i++){box(M,-70+i*20,s*60,40,10,11,7,'#c6b19b');box(M,s*78,-52+i*15,40,11,8,7,'#c6b19b')}}for(const a of[-78,78])for(const b of[-60,60]){cyl(M,a,b,0,21,18,50,'#a8917b',14);cyl(M,a,b,50,20,20,5,'#c6b19b',14)}box(M,0,63,0,40,18,54,'#a8917b');box(M,0,73,0,18,3,34,'#4a3b46');box(M,0,-6,0,70,46,26,'#e3cba4');hip(M,0,-6,26,70,46,16,'#c9603c');flag(M,0,63,54,34);keep(2678,790,42,38);keep(2580,882,34,24);}
// Bhivtas: a fall over a dark cliff in the forest near the Peth border (position approximate)
{const b=hl(905,1105,52,46,58,{steps:[[0,0],[.2,.1],[.28,.86],[1,1]],t:12});for(let i=0;i<9;i++){const M=at(893+i*3,1105+30*S,0,1);box(M,0,8,0,3.4,4,rr(46,50),i%2?'#f3fafc':'#bfe0ee')}for(let i=0;i<12;i++)ball(at(905+rr(-17,17),1105+44*S+rr(-3,5)),0,0,2,rr(3,5),'#fbfdfd',.6)}
// Harangaon in Peth: the old victory pillar beside a small shrine (position approximate)
{const M=at(615,1400,0,.62);box(M,0,0,0,40,40,10,'#8d8187');box(M,0,0,10,28,28,10,'#a3968c');cyl(M,0,0,20,8,7,74,'#8d8187',8);for(let i=0;i<4;i++)cyl(M,0,0,30+i*17,10,10,4,'#b0a39a',8);box(M,0,0,94,24,24,6,'#a3968c');ball(M,0,0,106,8,'#8d8187',.8);shrine(T(M,58,-6,0,0,.8,.8,.8),{c:'#f0a35c',flag:1});keep(632,1385,52,48)}
// Nastanpur: the Shani temple by the railway east of Nandgaon (position approximate)
{const M=at(3160,1318,0,.62);box(M,0,8,0,96,84,8,'#cdc0ae');shrine(T(M,0,0,8,0,1.15,1.15,1.15),{c:'#4d4753',sc:'#5c5563',rc:'#3b3642',h:74,flag:1});keep(3160,1296,40,42)}
// Chandwad: Rang Mahal
{const M=at(2148,1336,-8,.5);box(M,0,0,0,150,90,44,'#e3cba4');wins(M,0,0,0,150,90,44,2,17,'#6b4f42');for(const a of[-70,70])for(const b of[-40,40]){cyl(M,a,b,0,12,11,60,'#d6b98c',10);ball(M,a,b,62,12,'#c9a878',.8)}box(M,0,46,0,34,8,52,'#d2ae7a');box(M,0,50,0,16,3,30,'#4a3b46');flag(M,0,0,44,34);keep(2148,1318,54,48)}
// the north: Salher and Mangi-Tungi
{const b=hl(1560,512,74,70,96,{steps:[[0,0],[.2,.2],[.26,.46],[.4,.52],[.46,.86],[.7,.9],[.76,1.1],[1,1.14]]});b.on(0,0,(x,y)=>flag(at(x,y,0,.8),0,0,0,46));
 for(const x of[1815,1868]){const c=hl(x,292,44,42,74,{steps:[[0,0],[.3,.3],[.42,.5],[.5,1],[1,1.12]]});c.on(0,0,(a,y)=>x<1850?shrine(at(a,y,0,.26),{c:'#f1ece2',flag:0}):0)}const M=at(1842,352,0,.5);box(M,0,-6,0,60,22,8,'#cdbfae');cyl(M,0,0,8,9,8,54,'#cfc3b4',10);ball(M,0,0,70,9,'#cfc3b4',1.1);shrine(T(M,-52,16,0,0,.8,.8,.8),{c:'#f1ece2'});keep(1842,350,70,40);hl(1700,420,40,36,32);hl(1960,300,38,34,30)}
// Igatpuri: the ghats, the railway and the golden pagoda; Tringalwadi above
{for(const[x,y,a,b,h]of[[925,2655,58,50,54],[1040,2690,42,34,36],[1090,2610,40,36,34]])hl(x,y,a,b,h);const t=hl(790,2476,46,42,50);t.on(0,0,(x,y)=>flag(at(x,y,0,.55),0,0,0,40));
 const M=at(819,2523,0,.56);cyl(M,0,0,0,46,46,6,'#e6dac5',24);cyl(M,0,0,6,36,34,8,'#e9b13c',24);put(new THREE.SphereGeometry(31,26,12,0,6.2832,0,1.5708),T(M,0,0,14),GOLD,.006);cyl(M,0,0,40,12,3,26,GOLD,14);cyl(M,0,0,66,3,0,22,GOLD,8);keep(819,2508,34,40);
 for(const[x,y,a,b,h]of[[345,1800,46,40,40],[440,1845,42,38,36],[690,1860,50,46,42],[600,1790,40,36,32],[560,1980,38,34,30],[640,1330,54,50,46],[560,1270,44,40,38],[900,1180,50,44,42],[700,1130,46,42,38],[640,720,48,44,40],[760,860,46,40,36],[1090,1190,46,40,36],[1330,1130,54,48,46],[1240,740,44,40,36],[2560,1240,44,40,34],[2670,1190,50,44,40],[2850,1240,42,38,32],[2600,520,44,40,34],[1740,2560,48,42,38],[1860,2620,42,36,32],[1560,2420,40,36,30],[1500,2560,42,38,32]])if(inD(x,y)&&!KEEP.some(k=>Math.abs(k[0]-x)<k[2]+a&&Math.abs(k[1]-y)<k[3]+b*S)&&[...roads,...rails,...rivers].every(l=>near(x,y,l)>a*.9))hl(x,y,a,b,h)}
{const b=hl(1258,1708,34,32,36);b.on(0,0,(x,y)=>flag(at(x,y,0,.55),0,0,0,42))} // Ramshej
// Sinnar: Gondeshwar, a tower with four small shrines round it
{const M=at(1666,2214,-6,.36);box(M,0,10,0,230,230,8,'#cdc0ae');temple(T(M,0,-6,8),{c:'#8a7b72',c2:'#a08f84',h:130,mini:5});for(const[a,b]of[[-88,-70],[88,-70],[-88,84],[88,84]])shrine(T(M,a,b,8,0,.8,.8,.8),{c:'#8a7b72',h:52,rc:'#8a7b72'});keep(1666,2190,48,64)}
// Yeola: Paithani silk hung out in the lanes
{const P=['#8a2f7a','#d8443c','#1f8a6a','#f0b636','#3a4fa8','#e2560f'];for(let r=0;r<2;r++){const M=at(2528,1892+r*24,4,.5);for(let i=0;i<=5;i++)cyl(M,-90+i*36,0,0,1.6,1.6,44,'#7c5a3c',6);for(let i=0;i<5;i++){const c=P[(i+r*3)%6];for(let q=0;q<6;q++)box(M,-88+i*36+q*5.6+3,Math.sin(q)*2,12,5.6,1.6,30,q%2?c:cc(c).multiplyScalar(.9));box(M,-72+i*36,1.4,9,33,2,5,GOLD)}}keep(2528,1898,54,36)}
// Lasalgaon: onions
{for(const[x,y]of[[2075,1690],[2118,1700],[2160,1690]]){const M=at(x,y,0,.62);for(let i=0;i<34;i++){const a=rr(0,6.28),d=Math.sqrt(R())*20;ball(M,Math.cos(a)*d,Math.sin(a)*d,Math.max(0,15-d*.75),5,pick(['#b5446a','#c4577a','#a83b5e','#d98a9c']),.95,.03,1)}}keep(2118,1690,75,28)}
// Nandur Madhmeshwar: birds on the water
for(let i=0;i<16;i++){const x=1905+rr(-46,46),y=1936+rr(-17,17),M=at(x,y,rr(-30,30),.62),c=pick(['#fbf7ee','#fbf7ee','#f2a6ae']);for(const s of[-1.6,1.6])cyl(M,s,0,0,.7,.7,11,'#d98a5a',5);ball(M,0,0,15,6,c,.72,.01,1);cyl(M,6,0,15,1.3,1.1,13,c,6);ball(M,7,0,29,2.3,c,1,.01,1);box(M,10.5,0,28,5,1.2,1.4,'#e9a13c')}keep(1905,1935,72,36);
// Mamdapur: blackbuck
for(const[x,y,r]of[[2860,1690,0],[2895,1700,160],[2925,1684,20],[2880,1720,-20],[2945,1712,190]]){const M=at(x,y,r,.8);box(M,0,0,11,19,6.5,7.500,'#5b4334');box(M,0,0,9.500,18,6,2.500,'#f4ead9');for(const a of[-7,7])for(const b of[-2,2])cyl(M,a,b,0,.9,1,11,'#f0e2cb',5);cyl(M,9,0,15,2.4,1.8,9,'#5b4334',7);ball(M,12,0,26,3,'#4a372c',.9,.01,1);for(const b of[-1.6,1.6])put(new THREE.CylinderGeometry(.3,.9,15,5),T(M,9.500,b*1.6,34).multiply(new THREE.Matrix4().makeRotationZ(.25)),'#3b2f2a')}keep(2900,1700,66,30);
// airport at Ozar, railway junction at Manmad
{g.save();g.translate(1492,1712);g.scale(1,S);g.rotate(-.24);g.fillStyle='#8f8f9c';g.fillRect(-62,-10,124,20);g.fillStyle='#f3f0e9';for(let i=-4;i<4;i++)g.fillRect(i*14+3,-1,8,2);g.restore();const M=at(1498,1704,76,.5);cyl(T(M,0,0,14).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),0,0,-46,9,9,86,'#fbf8f2',12);for(const s of[-1,1])prism(M,[[s*6,12],[s*62,-14],[s*62,-24],[s*6,-10]],12,2.4,'#dfe4ea');box(M,0,-44,18,2.4,15,24,SAF);keep(1492,1708,70,34)}
{const M=at(2446,1418,-16,.44);box(M,0,0,0,170,44,30,'#efd4a0');wins(M,0,0,0,170,44,30,2,16,'#6b4f42');hip(M,0,0,30,170,44,18,'#c9603c');keep(2465,1412,52,30)}
for(const[l,a,n]of[[0,.02,6],[0,.71,7],[0,.93,5]])for(let c=0;c<n;c++){const q=along(rails[l],a+c*.0085),M=at(q[0],q[1],q[2],.44),k=c==n-1;box(M,0,0,4,60,18,22,k?'#d8443c':'#3f77ad');box(M,0,0,14,60,18.8,7,'#e9eef2');box(M,0,0,26,58,15,2.5,'#cfd6de')}
// ---------- towns
const LN=[...roads,...rails,...rivers,god,...Object.values(LAKE)],HS=[];const freeH=(x,y,m)=>inD(x,y)&&!KEEP.some(k=>Math.abs(x-k[0])<k[2]+m&&Math.abs(y-k[1])<k[3]+m)&&LN.every(l=>near(x,y,l)>m+9)&&HS.every(h=>Math.hypot(h[0]-x,(h[1]-y)/S)>h[2]+m);
TOWN='small';const town=(X,Y,n,a,b,s,kind)=>{for(let i=0,c=0;i<n*60&&c<n;i++){const u=rr(0,6.28),d=Math.sqrt(R()),x=X+Math.cos(u)*a*d,y=Y+Math.sin(u)*b*d,m=17*s/.45;if(!freeH(x,y,m*.8)||!clearL(x,y,8))continue;HS.push([x,y,m*.8]);house(x,y,rr(-25,25),s*rr(.9,1.1),kind);c++}};
{let c=0;for(let i=0;i<5000&&c<78;i++){const x=rr(1070,1490),y=rr(1790,2140),m=15;if(![[0,0],[1,0],[-1,0],[0,1],[0,-1]].every(d=>inN(x+d[0]*18,y+d[1]*14))||!freeH(x,y,m))continue;if(Math.abs(x-1385)<85&&Math.abs(y-2062)<24)continue;HS.push([x,y,m]);house(x,y,rr(-25,25),rr(.38,.46));c++}}
town(800,2110,12,110,85,.36);town(2640,835,30,115,70,.44);town(2560,1880,12,120,70,.4);town(2470,1450,14,95,60,.4);town(1680,2290,16,110,60,.42);town(2040,770,13,85,48,.4);town(860,2590,10,90,45,.38);town(2900,1350,11,75,48,.4);town(1863,1790,10,75,40,.38);town(2110,1650,10,90,45,.38);town(1347,1550,11,75,45,.4);town(1450,1300,9,65,40,.38);town(735,1440,8,60,38,.38);town(980,840,8,60,38,.38);town(1705,975,11,75,42,.4);town(2010,1035,9,65,38,.38);town(2119,1360,11,85,45,.4);town(1370,2140,10,65,45,.38);town(965,2510,9,70,40,.38);town(1510,1790,7,60,30,.36);town(1186,800,6,45,30,.38);
for(let i=0,c=0;i<3000&&c<46;i++){const x=rr(300,3350),y=rr(280,2720);if(!freeH(x,y,34)||KEEP.some(k=>Math.hypot(k[0]-x,k[1]-y)<90))continue;c++;town(x,y,4,38,26,.36,'village')}
// ---------- fields: vines in Dindori and Niphad, bare hill country left as forest in the west
for(let i=0;i<9000&&FD.length<210;i++){const x=rr(300,3380),y=rr(270,2740),west=x<1100+Math.max(0,(900-y)*.3);if(west&&R()<.86)continue;const a=rr(44,72),b=rr(38,58);if(!freeH(x,y,a*.6)||!clearL(x,y,30)||FD.some(f=>Math.hypot(f[0]-x,(f[1]-y)/S)<78)||[[-1,-1],[1,-1],[1,1],[-1,1]].some(d=>!inD(x+d[0]*50,y+d[1]*32)))continue;const v=x>1150&&x<1950&&y>1350&&y<2000;FD.push([x,y]);field(x,y,a,b,rr(-14,14),...(v&&R()<.6?Vn:pick([Y,Gf,Gf,Or,Y])),7)}
// ---------- trees, thick in the Sahyadri and thin in the east
{const Q=[];for(let i=0;i<30000&&Q.length<760;i++){const x=rr(210,3440),y=rr(230,2770),west=x<1050+Math.max(0,(1100-y)*.35);if(!west&&R()<.72)continue;const m=west?22:16;if(!freeH(x,y,m)||!clearL(x,y,14)||FD.some(f=>Math.abs(f[0]-x)<48+m&&Math.abs(f[1]-y)<30+m)||Q.some(q=>Math.hypot(q[0]-x,(q[1]-y)/S)<(west?46:66)))continue;Q.push([x,y]);grove(x,y,west?3+Math.floor(R()*4):1+Math.floor(R()*3),west?18:12,8,rr(.3,.7),west?.5:.44)}}
for(const[x,y]of[[1120,770],[1230,850],[1095,840]])grove(x,y,5,18,8,.5,.5);
// ---------- a little traffic
const CARS=[];for(const l of roads)for(let i=0;i<Math.min(7,l.length/3);i++){const q=along(l,rr(.05,.95));if(!inD(q[0],q[1])||rails.some(l=>near(q[0],q[1],l)<34)||SPAN.some(p=>Math.hypot(p[0]-q[0],p[1]-q[1])<30)||KEEP.some(k=>Math.abs(q[0]-k[0])<k[2]*.8&&Math.abs(q[1]-k[1])<k[3]*.8)||CARS.some(c=>Math.hypot(c[0]-q[0],c[1]-q[1])<60))continue;CARS.push(q);(R()<.35?bus:car)(q[0],q[1]+2,q[2],pick(['#d8443c','#f2f0ea','#f0b636','#3a6fa8',SAF]),.42)}

// ---------- added last, so that nothing drawn before them moves
// Dugarwadi waterfall near the Jawhar road (position approximate)
{const F=hill(655,2066,40,34,42,{seed:3.3,n:80,steps:[[0,0],[.2,.1],[.28,.86],[1,1]]});for(let i=0;i<7;i++)box(at(646+i*3,2066+22*S,0,1),0,8,0,3.4,4,rr(36,40),i%2?'#f3fafc':'#bfe0ee');for(let i=0;i<9;i++)ball(at(655+rr(-14,14),2066+33*S+rr(-3,4)),0,0,2,rr(2.500,4),'#fbfdfd',.6)}
// the Coin Museum on the Trimbakeshwar road, short of Anjaneri (position approximate)
{const M=at(939,2070,-6,.46);box(M,0,0,0,84,44,26,'#f3e6c8');for(let i=-3;i<4;i++)cyl(M,i*12,25,0,2,2,24,'#fffaf0',8);box(M,0,24,24,88,10,4,'#e6d2a4');hip(M,0,0,26,84,44,14,'#c9603c',4);cyl(M,0,30,28,9,9,3,GOLD,18);box(M,0,22.5,2,14,1.500,18,'#4a3b46')}
