// Style frames, one function each. stills.html#3 shows frame 3; `node dot2/shot.js` renders them all.
const IMG='../../nashiktourism/kumbh-mela-2027/map/img/';
const bubble=(x,y,w,h,c,left=1)=>rec(x,y,w,h,c,54)+pth(left?`M${x+6} ${y+h-70}Q${x+4} ${y+h+6} ${x-34} ${y+h+16}Q${x+44} ${y+h+20} ${x+92} ${y+h-10}Z`:`M${x+w-6} ${y+h-70}Q${x+w-4} ${y+h+6} ${x+w+34} ${y+h+16}Q${x+w-44} ${y+h+20} ${x+w-92} ${y+h-10}Z`,c);
// the friend's question; returns the exact place of the question mark's dot
const ask=(y,c,k,full)=>{const s=104,a='कुठे फिरायचं',X=134+wide(a,s,800)+10;return{h:bubble(76,y,880,392,c)+txt('भाऊ,',134,y+122,72,k,600)+txt('नाशिकमध्ये',134+wide('भाऊ, ',72,600)+6,y+122,72,k,600)+txt(a,134,y+282,s,k,800)+hook(X,y+282,s,k),q:socket(X,y+282,s)}};
const laugh=(x,y,s)=>g(`translate(${x} ${y}) rotate(12) scale(${s/100})`,cir(0,0,50,M)+pth('M-31 6Q0 -4 31 6Q28 40 0 40Q-28 40 -31 6Z',P)+pth('M-27 8Q0 0 27 8L25 16Q0 9 -25 16Z',C)+lin('M-34 -10Q-22 -24 -11 -9M11 -9Q22 -24 34 -10',P,7)+pth('M-40 -2C-62 6 -66 28 -50 30C-36 30 -36 10 -40 -2ZM40 -2C62 6 66 28 50 30C36 30 36 10 40 -2Z',P3));
const flame=(x,b,s)=>pth(`M${x} ${b}c${-s*.5} 0 ${-s*.42} ${-s*.6} 0 ${-s*1.15}c${s*.42} ${s*.55} ${s*.5} ${s*1.15} 0 ${s*1.15}Z`,M3);
// painted city map: canvas with city units -> screen
let SHEET;const sheet=async()=>{if(SHEET)return SHEET;const c=document.createElement('canvas');c.width=5000;c.height=3000;const x=c.getContext('2d');await Promise.all([...Array(16)].map((_,i)=>new Promise(ok=>{const m=new Image;m.onload=()=>{x.drawImage(m,i%4*1250,(i>>2)*750);ok()};m.src=`${IMG}h${i>>2}${i%4}.webp`})));return SHEET=c};
const mapAt=async(cx,cy,z,w=1080,h=1920)=>{const s=await sheet(),c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.filter='contrast(1.05) saturate(1.06)';x.drawImage(s,cx+1200-w/2/z,cy+300-h/2/z,w/z,h/z,0,0,w,h);return c.toDataURL('image/jpeg',.95)};
const osm=(X=72)=>rec(X,1206,420,42,C,10)+txt('© OpenStreetMap contributors',X+16,1235,25,P,600);

const F=[
// 1 the message
()=>{const a=ask(700,P,C),t='आणि Google कर म्हणू नकोस',w=wide(t,46,600);return[C,a.h+rec(76,1116,w+176,126,C2,56)+txt(t,120,1195,46,P,600)+laugh(120+w+58,1178,70)+dot(...a.q)]},
// 2 escape, inside the bubble
()=>{const s=1720,x=118,y=1330,q=socket(x,y,s);return[P,txt('चं',86-wide('चं',s,800),y,s,C,800)+hook(x+30,y-40,s,C,-5)+ell(q[0]+10,q[1]+14,q[2]*.95,q[2]*.95,D)+lin(`M${q[0]-120} ${q[1]+250}Q${q[0]+40} ${q[1]+330} ${q[0]+190} ${q[1]+216}`,P2,16)+dot(q[0]+238,q[1]-128,q[2]*.94,1.17,-52)]},
// 3 misal from above
()=>{const r=rnd(5),X=664,Y=1090;let h='';for(let i=-14;i<22;i++)h+=lin(`M${i*120-300} -20l1980 1980M${i*120+300} -20l-1980 1980`,M2,7);for(let i=0;i<9;i++)for(let j=0;j<17;j++)h+=g(`translate(${i*120+60+j%2*0} ${j*120+40}) rotate(45)`,rec(-15,-15,30,30,C));
 h+=g('rotate(-7 300 380)',rec(40,268,560,300,D,0,'opacity=".2"')+rec(28,254,560,300,C)+rec(46,272,524,300,'none',0,`stroke="${P}" stroke-width="6"`)+txt('मिसळ पाव',76,392,96,P)+rec(76,420,470,8,M));
 h+=cir(X+14,Y+22,668,D,'opacity=".22"')+cir(X,Y,664,C2)+cir(X,Y,640,C)+cir(X,Y,606,'none',`stroke="${C2}" stroke-width="10"`);
 const pav=(x,y,t)=>g(`translate(${x} ${y}) rotate(${t})`,rec(-118,-112,250,250,M2,66)+rec(-126,-126,250,250,M,70)+pth('M-92 -34Q-86 -92 -28 -98Q-60 -74 -92 -34Z',M3)+lin('M-60 96Q10 112 86 84',M2,8));h+=pav(166,980,-10)+pav(204,1266,8);
 h+=g('translate(500 1556) rotate(24)',pth('M-120 0A120 120 0 0 0 120 0Z',M)+pth('M-100 4A100 100 0 0 0 100 4Z',M3)+[-50,0,50].map(a=>lin(`M0 8L${a*1.5} ${86-Math.abs(a)*.6}`,C,7)).join(''));
 for(const[x,y,z]of[[714,1580,82],[840,1530,66],[774,1504,50]])h+=cir(x,y,z,'none',`stroke="${P}" stroke-width="20"`)+cir(x,y,z-17,'none',`stroke="${P3}" stroke-width="9"`);
 h+=g('translate(14 80)',cir(1010,1330,150,C2)+cir(1010,1330,126,C)+pth('M930 1330Q960 1270 1016 1290T1100 1330Q1060 1392 1004 1380T930 1330Z',C2));
 h+=cir(X+10,Y+18,346,D,'opacity=".25"')+cir(X,Y,342,P)+cir(X,Y,314,D)+cir(X,Y,296,R);
 for(let i=0;i<46;i++){const a=r()*6.283,R1=60+r()*220,z=5+r()*17;h+=cir(X+Math.cos(a)*R1,Y+Math.sin(a)*R1,z,r()<.5?M2:'#C9501C','opacity=".9"')}
 for(let i=0;i<150;i++){const a=2.1+r()*3.5,R1=172+Math.sqrt(r())*112,x=X+Math.cos(a)*R1,y=Y+Math.sin(a)*R1,b=r()*6.28,l=26+r()*26;h+=lin(`M${f1(x)} ${f1(y)}q${f1(Math.cos(b)*l*.5-9)} ${f1(Math.sin(b)*l*.5+9)} ${f1(Math.cos(b)*l)} ${f1(Math.sin(b)*l)}`,r()<.3?M2:r()<.5?M3:M,9)}
 for(let i=0;i<13;i++){const a=5.75+r()*1.9,R1=196+r()*70;h+=g(`translate(${f1(X+Math.cos(a)*R1)} ${f1(Y+Math.sin(a)*R1)}) rotate(${f1(r()*360)})`,i%2?rec(-15,-13,30,26,C,6)+rec(-15,-13,30,8,P3,4):pth('M0 -24C22 -22 20 0 8 6C24 14 10 32 0 24C-10 32 -24 14 -8 6C-20 0 -22 -22 0 -24Z','#5B6B1E'))}
 h+=cir(X,Y,150,'none',`stroke="#C9501C" stroke-width="15"`)+cir(X,Y,96,'none',`stroke="${M2}" stroke-width="11"`);
 for(const[a,d,z]of[[-2.5,330,25],[-.2,320,30],[.55,410,17],[1.5,296,22],[2.75,372,19],[-1.95,420,16],[-.75,452,20]])h+=ell(X+Math.cos(a)*d,Y+Math.sin(a)*d,z*1.5,z*.8,R,a*57.3);
 return[M,g('',h)+ell(X+66,Y-6,120,96,D,0,'opacity=".28"')+dot(X+44,Y-172,150,1.13,-76)]},
// 4 grapes
()=>{let h='',b='';for(const[a,y,c]of[[0,1010,M3],[0,1070,M]])h+=pth(c==M3?`M-20 1140V${y+40}L120 ${y-10}L190 ${y-120}H392L450 ${y-20}L640 ${y+20}L720 ${y-60}H860L930 ${y+10}L1100 ${y+30}V1200H-20Z`:`M-20 1160V1080Q200 1036 420 1072T1100 1050V1200H-20Z`,c);
 h+=rec(0,1130,1080,800,M2);for(let i=-9;i<=9;i++)h+=poly([[430+i*13,1130],[430+i*13+9,1130],[430+i*250+120,1930],[430+i*250-60,1930]],P);for(let i=0;i<4;i++){const y=1136+i*i*34+i*12;h+=lin(`M0 ${y}H1080`,M2,4+i*3)}
 // vine and leaves
 b+=lin('M-40 250C180 190 330 330 560 250S900 160 1130 250',P2,40)+lin('M-40 250C180 190 330 330 560 250S900 160 1130 250',P3,9)+lin('M640 250C650 330 676 350 668 420',P2,24)+lin('M330 290C300 380 372 420 330 480S250 500 268 440',P2,11);
 b+=leaf(930,170,280,64,P,P3)+leaf(400,150,300,108,P2,P3)+leaf(90,300,250,40,P,P3);
 const rows=[[0,4],[-.5,5],[0,4],[-.5,5],[0,4],[.5,3],[1,2],[1.5,1]],R1=92;let gs=[];rows.forEach(([o,n],j)=>{for(let i=0;i<n;i++)gs.push([408+(o+i)*174+(j%2?6:-4),452+j*138,j,i])});
 const o=gs.find(q=>q[2]==4&&q[3]==1);for(const q of gs.filter(q=>q!=o))b+=grape(q[0]+(q[2]==4&&q[3]==0?-26:q[2]==4&&q[3]==2?22:0),q[1],R1,(q[2]*3+q[3]*5)%7!=1);
 b+=dot(o[0]-4,o[1]+4,R1*.99,.95,0)+pth(`M${o[0]-58} ${o[1]-8}A62 62 0 0 1 ${o[0]+4} ${o[1]-62}A86 86 0 0 0 ${o[0]-58} ${o[1]-8}Z`,'#F7985A');
 b+=leaf(1010,520,230,150,P2,P3);
 const cr=rec(-60,1290,560,760,P)+[0,1,2,3,4].map(i=>rec(-60,1130+i*150,600,132,i%2?M3:M3,6)+lin(`M10 ${1166+i*150}q160 18 300 0t200 6`,M,5)).join('')+rec(-30,1118,44,860,M)+rec(476,1118,44,860,M)+txt('नाशिकची द्राक्षं',34,1222,66,P,800);
 return[C,h+g('rotate(4 640 200)',b)+g('rotate(-3 200 1300)',cr)]},
// 5 TREK: the miss
()=>{const r=rnd(9);let h='';const pil=(x,y,w)=>{let o=rec(x,y,w,1950-y,P);for(let i=0;i<5;i++)o+=rec(x,y+70+i*170,w,26,P2);for(let i=0;i<w/44;i++)o+=lin(`M${x+i*44+10} ${y+12}V${y+62+r()*10}M${x+i*44+26} ${y+110}V${y+226}`,D,6);return o+rec(x-10,y,w+20,20,P2)};
 h+=pth('M-20 1500L160 1240H330L400 1130H640L700 1240L900 1290L1100 1200V1950H-20Z',M2);
 const S=700,put=(c,x,b,w)=>pil(x,b,w)+txt(c,x+14,b+4,S,C);h+=put('R',-250,1470,470)+put('E',236,1130,420)+put('K',690,760,560);
 h+=poly([[690,268],[712,262],[704,300]],M);for(const[x,y,z,a]of[[652,330,30,20],[612,262,19,50],[668,420,16,10],[590,356,12,70]])h+=g(`translate(${x} ${y}) rotate(${a})`,poly([[-z,-z*.6],[z*.4,-z],[z,z*.3],[-z*.2,z]],C));
 return[M,h+dot(560,512,66,1.2,68)]},
// 6 the whole mountain
()=>{const r=rnd(3);let h=cir(842,300,760,'#FBEFD2')+cir(842,300,520,'#FCE3AE')+cir(842,300,300,M3);
 h+=pth('M-20 900L60 780H220L270 860L360 884L420 800H520L590 900L1100 960V1300H-20Z',M3)+pth('M-20 1010L120 930L300 960L340 900H480L560 1000L1100 1060V1400H-20Z',M);
 const T=[[-40,1010,300],[232,866,246],[466,722,222],[676,578,520]];
 h+=pth('M-20 1190L-20 1010H250L262 866H476L488 722H690L702 578H1100V1950H-20Z',P);
 T.forEach(([x,y,w],i)=>{const X=x+18;for(let k=0;k<w/22;k++){const a=X+k*22+r()*6;h+=lin(`M${f1(a)} ${y+18}V${f1(y+60+r()*46)}`,k%3?D:P2,7)}h+=lin(`M${x+4} ${y}H${x+w-6}`,P3,13)});
 h+=pth('M-20 1160Q200 1080 420 1110T760 980T1100 860V1100Q800 1180 560 1210T-20 1300Z',P2);
 // the caves: pillared openings cut in the rock
 const cv=(x,y,n,s)=>{const w=n*92*s,q=rnd(n*7+3);let o=pth(`M${x-70*s} ${y+176*s}L${x-84*s} ${y+20*s}L${x-40*s} ${y-60*s}L${x+w*.3} ${y-92*s}L${x+w*.7} ${y-78*s}L${x+w+40*s} ${y-64*s}L${x+w+92*s} ${y+30*s}L${x+w+70*s} ${y+176*s}Z`,P2)+rec(x-22*s,y-6*s,w+44*s,150*s,D);for(let k=0;k<w/20+4;k++){const X=x-52*s+k*20*s;o+=lin(`M${f1(X)} ${f1(y-(50+q()*14)*s)}V${f1(y-(30-q()*14)*s)}`,k%3?P:P3,5*s)}o+=lin(`M${x-34*s} ${y-6*s}H${x+w+34*s}`,P3,9*s);for(let i=0;i<n;i++)if(i==1)o+=pth(`M${x+(i*92+20)*s} ${y+144*s}V${y+58*s}a${26*s} ${34*s} 0 0 1 ${52*s} 0V${y+144*s}Z`,M)+pth(`M${x+(i*92+29)*s} ${y+144*s}v${-26*s}a${17*s} ${19*s} 0 0 1 ${34*s} 0v${26*s}Z`,M2);for(let i=0;i<=n;i++){const X=x+i*92*s;o+=poly([[X-15*s,y],[X+15*s,y],[X+9*s,y+26*s],[X-9*s,y+26*s]],P3)+rec(X-9*s,y+20*s,18*s,104*s,P3)+ell(X,y+34*s,15*s,9*s,C2)+rec(X-17*s,y+118*s,34*s,26*s,C2)}return o+rec(x-60*s,y+142*s,w+120*s,18*s,C2)};
 h+=cv(96,1232,3,.9)+cv(520,1186,4,1.05)+cv(1010,1120,2,.9);
 let st='';for(let i=0;i<31;i++){const y=1950-i*19,x=360+i*12,w=230-i*4.4;st+=rec(x-w/2,y,w,12,i%2?C:C2)}h+=st;
 for(const[x,y,s]of[[60,1230,34],[930,1010,30],[1030,1300,40],[60,1500,54],[840,1420,46],[720,1560,60],[960,1600,66]])h+=lin(`M${x} ${y+s*1.3}V${y}`,D,s*.2)+cir(x,y,s,P2)+cir(x-s*.3,y-s*.3,s*.42,P3);
 [...'TREK'].forEach((c,i)=>{h+=txt(c,[34,262,498,716][i],[1006,862,718,574][i],[262,262,262,330][i],i==3?P:P)});
 return[C,h+[...'TREK'].map((c,i)=>txt(c,[50,262,494,708][i],[1000,856,712,568][i],[262,262,262,330][i],C,900,`stroke="${P}" stroke-width="10" paint-order="stroke"`)).join('')+dot(846,276,50,1.12,0)]},
// 7 the ghat at sunset
()=>{const X=372,Y=846;let h=cir(X,Y,1500,P2);[[900,'#6B4C94'],[690,'#97698F'],[500,'#CC8A56'],[350,M],[226,M3]].forEach(([r,c])=>h+=cir(X,Y,r,c));
 h+=pth('M-20 930L40 846H130L170 900L300 916L330 880H470L520 930H1100V1010H-20Z',P2);
 let far='';for(const[x,w,k]of[[560,60,54],[640,44,80],[-10,66,46],[62,48,70]])far+=rec(x,986-k,w,k+20,P)+poly([[x-6,986-k],[x+w+6,986-k],[x+w-4,970-k],[x+4,970-k]],P);h+=far+shikhara(152,990,74,150,P,P2,0);
 const wat=rec(0,984,1080,960,P);let sun='';const r=rnd(12);for(let i=0;i<17;i++){const y=1006+i*i*1.7+i*12,w=(150-i*1.5)*(.72+.42*r()),dx=(r()-.5)*44;sun+=rec(X-w+dx,y,w*2,8+i*.9,O,8,'class="refl"')}
 let rip='';for(let i=0;i<30;i++){const y=1004+i*17,x=r()*1080,w=40+r()*150;rip+=rec(x,y,w,5,P2,3)}h+=wat+rip+sun;
 // temples and houses of Panchavati
 h+=wada(930,1010,240,300,P,D,D,M)+shikhara(780,1010,270,560,D,P2)+shikhara(652,1010,130,262,P,P3)+rec(700,900,170,112,D)+pth('M744 1012V950q41 -44 82 0V1012Z',M)+chhatri(566,1036,132,P,D,M3);
 // stone steps down to the river
 const s=[[1010,520],[1062,500],[1118,466],[1174,420],[1262,330],[1346,200],[1436,40],[1530,-80],[1650,-80],[1790,-80]];s.forEach(([y,x],i)=>{const n=(s[i+1]||[1950])[0];h+=poly([[x,y],[1100,y],[1100,n],[x-6,n]],i%2?'#E3D3B2':C2)+poly([[x,y],[1100,y],[1100,y+14+i*2],[x-3,y+14+i*2]],C)});
 h+=txt('गोदाघाट',724,1246,60,P,800)+sitter(566,1186,1.02,P3,M,1)+sitter(672,1186,.95,P2,M3,0);
 h+=[[420,1330],[508,1338]].map(([x,y])=>ell(x,y,30,11,M2)+flame(x,y-6,26)).join('');
 return[P,h+dot(X,Y,142)]},
// 8 lost in the real lanes of Panchavati
()=>{const Z=1.42,ox=1290,oy=640,m=([x,y])=>[(x-ox)*Z,(y-oy)*Z];let h='';for(let i=0;i<60;i++)h+=lin(`M-10 ${i*34}H1090`,'#352376',3);
 h+=RIVER.map(p=>pth('M'+p.map(q=>m(q).map(f1).join(' ')).join('L')+'Z',P2)).join('');for(const[c,p]of LANES)h+=lin('M'+p.map(q=>m(q).map(f1).join(' ')).join('L'),D,[34,30,38,50][c]||34);for(const[c,p]of LANES)h+=lin('M'+p.map(q=>m(q).map(f1).join(' ')).join('L'),P3,[16,15,22,32][c]||16);
 for(const[x,y,s,t]of HOUSES){const[a,b]=m([x,y]),z=Math.min(s*Z*.94,120);h+=g(`translate(${f1(a)} ${f1(b)}) rotate(${t})`,rec(-z/2+5,-z/2+7,z,z,D)+rec(-z/2,-z/2,z,z/2,M)+rec(-z/2,0,z,z/2,M2)+[-.3,-.1,.1,.3].map(k=>lin(`M${f1(k*z)} ${f1(-z*.44)}V${f1(z*.44)}`,'#B87404',z*.03)).join('')+lin(`M${f1(-z/2)} 0H${f1(z/2)}`,M3,z*.06))}
 const s=112,a='पण जायचं',b='कसं';
 const sign=rec(84,742,810,330,D,26)+rec(72,728,810,330,C,26)+rec(90,746,774,294,P,16)+rec(102,758,750,270,'none',10,`stroke="${C}" stroke-width="4"`)+[[118,774],[836,774],[118,1012],[836,1012]].map(q=>cir(...q,9,M)).join('')+txt(a,140,880,s,C,800)+txt(b,140,1000,s,M,800)+hook(140+wide(b,s,800)+8,1000,s,M)+cir(...socket(140+wide(b,s,800)+8,1000,s),M);
 // its hesitant track: down one lane, back, down another
 for(const t of['M571 423L541 412L469 383L410 361L366 349L298 338L182 315','M571 423L645 446L720 481L808 524L856 532','M571 423L537 473L507 569L491 643'])h+=lin(t,O,13,'stroke-dasharray="1 27"');
 return[P,h+g('rotate(-4 480 890)',sign)+dot(571,414,54,1.06,-20)+osm(588)]},
// 9 the map unfolds
async()=>{const u=await mapAt(2330,880,1.62),n=4,m=5,W=284,H=372,x0=24,y0=150;let h='';
 // creased sheet: columns lean alternately, outer columns still half folded
 const wd=[.74,1,1,.74],hd=[.62,1,1,1,.6];let X=540-(W*3.48)/2,cells='';const ys=[];let y=960-H*(4.22)/2;hd.forEach(k=>{ys.push([y,H*k]);y+=H*k});
 wd.forEach((k,i)=>{const w=W*k,sk=(i%2?1:-1)*(k<1?30:15);ys.forEach(([yy,hh],j)=>{const sx=w/270,sy=hh/384,sh=((i+j)%2?.0:.2)+(k<1?.14:0)+(hd[j]<1?.14:0);const y1=i%2?0:-1;cells+=`<g transform="matrix(${f1(sx*1000)/1000} ${(sk/270).toFixed(4)} 0 ${sy.toFixed(4)} ${f1(X)} ${f1(yy+(i%2?-sk/2:-sk/2))})"><svg width="271" height="385" viewBox="${i*270} ${j*384} 270 384" preserveAspectRatio="none"><image href="${u}" width="1080" height="1920"/></svg><rect width="271" height="385" fill="${(i+j)%2?C:D}" opacity="${(i+j)%2?.1:sh}"/>${i==0?`<rect width="22" height="385" fill="${C}"/>`:''}${i==3?`<rect x="249" width="22" height="385" fill="${C}"/>`:''}${j==0?`<rect width="271" height="22" fill="${C}"/>`:''}${j==4?`<rect y="363" width="271" height="22" fill="${C}"/>`:''}<path d="M0 0V385M0 0H271" stroke="${C}" stroke-width="3" opacity=".75"/></g>`});X+=w});
 let ray='';for(let i=0;i<28;i++){const a=i/28*6.283;ray+=poly([[540+Math.cos(a-.045)*300,900+Math.sin(a-.045)*300],[540+Math.cos(a)*1500,900+Math.sin(a)*1500],[540+Math.cos(a+.045)*300,900+Math.sin(a+.045)*300]],P2)}
 const px=540+(2205-2330)*1.62*.955,py=960+(935-880)*1.62*.86;
 return[P,ray+g('translate(22 34)',`<g opacity=".5" style="filter:brightness(0)">${cells}</g>`)+cells+cir(px,py+70,118,'none',`stroke="${C}" stroke-width="12"`)+cir(px,py+70,180,'none',`stroke="${C}" stroke-width="6"`)+ell(px,py+72,44,15,D,0,'opacity=".5"')+pth(`M${px} ${py+74}C${px-22} ${py+16} ${px-86} ${py-16} ${px-86} ${py-78}A86 86 0 0 1 ${px+86} ${py-78}C${px+86} ${py-16} ${px+22} ${py+16} ${px} ${py+74}Z`,C)+dot(px,py-78,62)+osm(588)]},
// 10 one tap, five stops
async()=>{const Z=1.5,cx=2478,cy=1096,u=await mapAt(cx,cy,Z),m=(x,y)=>[540+(x-cx)*Z,960+(y-cy)*Z];
 const st=[['रामकुंड',2205,920],['कपालेश्वर मंदिर',2442,735],['काळाराम मंदिर',2580,850],['सीता गुफा',2760,795],['नारोशंकर मंदिर',2475,1090]].map(([n,x,y])=>[n,...m(x,y)]);
 const pill=(n,t,x,y)=>{const w=wide(t,38,700)+92;x=Math.max(72+w/2,Math.min(1008-w/2,x));return rec(x-w/2,y-34,w,68,C,34)+rec(x-w/2+5,y-29,w-10,58,'#0F6B4A',29)+cir(x-w/2+36,y,23,C)+txt(n,x-w/2+36,y+13,36,'#0F6B4A',800,'text-anchor="middle"')+txt(t,x-w/2+70,y+13,38,C,700)};
 let h=`<image href="${u}" width="1080" height="1920"/>`;const d='M'+st.map(q=>f1(q[1])+' '+f1(q[2])).join('L');
 h+=lin(d,C,26)+lin(d,O,11,'stroke-dasharray="1 23"');st.forEach(q=>h+=cir(q[1],q[2],19,C)+cir(q[1],q[2],11,'#0F6B4A'));
 const L=[[st[0][1]+40,st[0][2]+66],[st[1][1]-20,st[1][2]-62],[st[2][1]-60,st[2][2]+70],[st[3][1],st[3][2]-62],[st[4][1]+252,st[4][2]-6]];st.forEach((q,i)=>h+=pill(i+1,q[0],...L[i]));
 const by=1066;h+=rec(80,by+10,724,128,D,64,'opacity=".35"')+rec(72,by,724,128,C,64)+rec(82,by+10,704,108,P,54)+txt('पंचवटी पायी',216,by+84,70,C,800)+cir(146,by+64,40,C)+cir(151,by+40,9,P)+lin(`M149 ${by+57}L146 ${by+72}L134 ${by+90}M146 ${by+72}L158 ${by+90}M132 ${by+68}L149 ${by+57}L162 ${by+68}`,P,8);
 h+=lin(`M${st[4][1]-150} ${st[4][2]+190}Q${st[4][1]-130} ${st[4][2]} ${st[4][1]-14} ${st[4][2]-14}`,C,0);
 return[C,h+ell(st[4][1],st[4][2]+4,40,14,D,0,'opacity=".45"')+dot(st[4][1],st[4][2]-48,48,1.1,90)+osm()]},
// 11 the dot finds its place
()=>{const s=286,a=['Nashik','Tourism'],k=[936/wide(a[0],1000),936/wide(a[1],1000)].map(v=>v*1000);const y1=590,y2=y1+k[1]*.98+20,y3=y2+k[0]*.86,x=66,r=k[0]*.158,cx=x+r+6;
 let h='';// marigold toran, as on the site's own map
 const N=5,W=1080/N;for(let i=0;i<N;i++)for(let j=0;j<=9;j++){const t=j/9,X=i*W+t*W,Y=26+Math.sin(t*Math.PI)*76;h+=cir(X,Y,19,j%2?M:M2)+cir(X-4,Y-4,8,j%2?M3:M)}for(let i=0;i<=N;i++)for(let j=0;j<4;j++)h+=cir(i*W,44+j*34,18-j,j%2?M:M2)+cir(i*W-4,40+j*34,7,M3);
 h+=txt(a[0],x,y1,k[0],P)+txt(a[1],x,y2,k[1],P)+g(`rotate(3 ${x+r*2} ${y3})`,txt('com',x+r*2+30,y3,k[0],P));
 h+=ell(cx,y3+6,r*1.25,9,C2)+[[-1,-.5],[-1.25,.1]].map(([a,b])=>lin(`M${cx+a*r*1.3} ${y3-r+b*r*1.4}l${a*20} ${b*20}`,P,0)).join('');
 const b=1930;let sk=rec(-10,1800,1100,140,C2);for(const[X,w,H]of[[120,110,230],[250,170,420],[390,120,250],[770,150,340],[900,96,190]])sk+=shikhara(X,1810,w,H,C2,C);sk+=chhatri(540,1810,150,C2,C,C)+chhatri(1020,1810,120,C2,C,C);sk=sk.replaceAll(M,C2).replaceAll(D,C2);return[C,sk+h+txt('चला, नाशिक फिरूया!',x+4,1206,86,P,800)+dot(cx,y3-r*.93,r,1.035,0)]},
// 12 the reply, and the next friend
()=>{const a=ask(700,P,C),s=66,t='NashikTourism',x=236,y=600,W=wide(t,s,800),u=x+42;let h=bubble(x,380,772,252,M,0)+txt('चला, नाशिक फिरूया!',u,474,54,P,600)+txt(t,u,574,s,P,800)+txt('com',u+W+s*.3,574,s,P,800)+lin(`M${u} 594H${u+W+s*.3+wide('com',s,800)}`,P,6);
 const g1=[u+W+s*.15,574-s*.0935];h+=cir(...g1,s*.1,M2)+lin('M914 468l12 12l24 -28M936 474l7 7l24 -28',P,6);
 const top=ask(0,P,C);h+=g('translate(0 -90)',top.h+cir(...top.q,C));
 h+=a.h+cir(...a.q,P2);const e=a.q,mx=(g1[0]+e[0])/2+70;h+=lin(`M${g1[0]+14} ${g1[1]-20}Q${mx+70} ${g1[1]-150} ${e[0]+16} ${e[1]-60}`,P,0);
 return[C,h+dot(992,742,36,1.16,-58)]}];
(async()=>{await Promise.all([600,700,800,900].flatMap(w=>['कुठे','Nashik?'].map(t=>document.fonts.load(`${w} 90px Poppins`,t))));await document.fonts.ready;
window.show=async n=>{const[b,h]=await F[n-1]();const S=document.getElementById('stage');S.style.background=b;const map=n==9||n==10;S.innerHTML=svg(`<g class="art" ${map?'':'filter="url(#rough)"'}>${h}</g><g class="type">${h.replace(/<image[^>]*>/g,'')}</g>`)+`<div id="grain" style="opacity:${map?.35:.75}"></div>`;await Promise.all([...S.querySelectorAll('image')].map(i=>new Promise(k=>{const m=new Image;m.onload=k;m.src=i.href.baseVal})))};await show(+location.hash.slice(1)||1);window.COUNT=F.length;window.READY=1})();
