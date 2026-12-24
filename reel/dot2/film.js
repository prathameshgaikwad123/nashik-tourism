// एका टिंबाची गोष्ट, 22 seconds. Seconds 8.4 on are in part2.js. seek(frame) draws any moment, also between frames (the renderer averages those for motion blur).
// Four worlds, one dot. Each world hands the dot to the next without a cut.
const END=750,WARP=[[0,0],[12,12],[31,32],[46,50],[53,57.5],[60,66],[75,82.5],[92,99],[104,112.5],[106,117.5],[108.5,132.5],[112,142],[120,155],[150,178.5],[165,198.5],[170,203.0],[176.5,213.0],[184,219.5],[191,230.0],[203,240.5],[208.5,249.0],[210.5,251.5],[217,261.0],[223.5,267.5],[232,276.0],[240,287.5],[254,300.5],[284,328.5],[316,354.5],[328,368.5],[335,377],[345.5,389.5],[355,402.5],[367,416.5],[369,419.5],[372,426],[375,430.5],[394,454.5],[410,470.5],[414.6,477.5],[425,490.5],[429,495.0],[440,508.0],[446,513.5],[455,524.0],[461,529.0],[470,539.5],[475,544.0],[484,554.5],[489,559.0],[498,570.0],[518,588.5],[535,609.5],[558.4,634.0],[570,648.0],[577,655.5],[606,683.5],[609,687.5],[619,700],[637,718.5],[650,734],[655,741.5],[660,750]];
const pace=(()=>{const X=WARP.map(q=>q[1]),Y=WARP.map(q=>q[0]),n=X.length,h=[],d=[],m=[];for(let i=0;i<n-1;i++){h[i]=X[i+1]-X[i];d[i]=(Y[i+1]-Y[i])/h[i]}m[0]=d[0];m[n-1]=d[n-2];for(let i=1;i<n-1;i++){const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];m[i]=(a+b)/(a/d[i-1]+b/d[i])}
 return F=>{F=Math.max(0,Math.min(X[n-1],F));let i=0;while(i<n-2&&F>X[i+1])i++;const t=(F-X[i])/h[i],u=1-t;return Y[i]*(1+2*t)*u*u+Y[i+1]*t*t*(3-2*t)+h[i]*(m[i]*t*u*u-m[i+1]*t*t*u)}})();
const SCENES=1,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,u)=>a+(b-a)*u,U=(f,a,b)=>cl((f-a)/(b-a));
const io=u=>u*u*u*(u*(6*u-15)+10),out=u=>1-Math.pow(1-u,3),inn=u=>u*u*u,in2=u=>u*u,back=u=>1+2.4*Math.pow(u-1,3)+1.4*Math.pow(u-1,2);
const spring=(f,a,amp,per,dec)=>f<a?0:amp*Math.sin((f-a)/per*6.283)*Math.exp(-(f-a)/dec); // a hit at frame a, then a dying wobble
const keys=(f,K)=>{for(let i=1;i<K.length;i++)if(f<K[i][0]){const a=K[i-1],b=K[i];return mix(a[1],b[1],(b[2]||io)(U(f,a[0],b[0])))}return K[K.length-1][1]};
const f2=n=>+n.toFixed(2);
const RGH=(id,s,fr=.035)=>`<filter id="${id}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="${fr}" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="${s}"/></filter>`;
const $=i=>document.getElementById(i),T=(i,t)=>$(i).setAttribute('transform',t),vis=(i,on)=>$(i).style.display=on?'':'none',at=(i,o)=>{for(const k in o)$(i).setAttribute(k,o[k])};
const G=(id,h,z='')=>`<g id="${id}" ${z}>${h}</g>`,ink=(id,h)=>`<g id="${id}" filter="url(#rough)">${h}</g>`;
(async()=>{await Promise.all([600,700,800,900].flatMap(w=>['कुठे','Nashik?'].map(t=>document.fonts.load(`${w} 90px Poppins`,t))));await document.fonts.ready;

// ---------- world 1: the message. The question mark is real type, so the camera can push right into it
const S1=104,Y1=982,ask1='कुठे फिरायचं',X1=134+wide(ask1,S1,800)+10,Q=socket(X1,Y1,S1),Z2=1720/S1,FX=(118-Z2*X1)/(1-Z2),FY=(1330-Z2*Y1)/(1-Z2);
const t2='आणि Google कर म्हणू नकोस',w2=wide(t2,46,600);
const bub=rec(76,700,880,392,P,54)+pth('M82 1022Q80 1098 42 1108Q120 1112 168 1082Z',P);
const laugh=g(`translate(${120+w2+58} 1178) rotate(12) scale(.7)`,cir(0,0,50,M)+pth('M-31 6Q0 -4 31 6Q28 40 0 40Q-28 40 -31 6Z',P)+pth('M-27 8Q0 0 27 8L25 16Q0 9 -25 16Z',C)+lin('M-34 -10Q-22 -24 -11 -9M11 -9Q22 -24 34 -10',P,7)+pth('M-40 -2C-62 6 -66 28 -50 30C-36 30 -36 10 -40 -2ZM40 -2C62 6 66 28 50 30C36 30 36 10 40 -2Z',P3));
const W1=G('w1',G('w1bg',rec(-3000,-3000,8000,8000,C))+G('bubArt',ink('b1',bub))+G('bubFlat',rec(76,700,880,392,P,54))+txt('भाऊ,',134,822,72,C,600)+txt('नाशिकमध्ये',134+wide('भाऊ, ',72,600)+6,822,72,C,600)+txt(ask1,134,Y1,S1,C,800)+ell(Q[0],Q[1],Q[2]*.97,Q[2]*.97,D,0,'id="hole1"')+G('hook',hook(X1,Y1,S1,C))+G('msg2',ink('b2',rec(76,1116,w2+176,126,C2,56))+txt(t2,120,1195,46,P,600)+laugh));

// ---------- world 3: misal, from above
const MX=664,MY=1090;const W3=(()=>{const r=rnd(5),X=MX,Y=MY;let h='',b='';for(let i=-14;i<26;i++)h+=lin(`M${i*120-300} -320l2580 2580M${i*120+300} -320l-2580 2580`,M2,7);for(let i=-8;i<18;i++)for(let j=-8;j<26;j++)h+=g(`translate(${i*120+60} ${j*120+40}) rotate(45)`,rec(-15,-15,30,30,C));
 h+=g('rotate(-7 300 380)',rec(40,268,560,300,D,0,'opacity=".2"')+rec(28,254,560,300,C)+rec(46,272,524,300,'none',0,`stroke="${P}" stroke-width="6"`)+rec(76,420,470,8,M));
 const card=g('rotate(-7 300 380)',txt('मिसळ पाव',76,392,96,P));
 let p=cir(X+14,Y+22,668,D,'opacity=".22"')+cir(X,Y,664,C2)+cir(X,Y,640,C)+cir(X,Y,606,'none',`stroke="${C2}" stroke-width="10"`);
 const pav=(x,y,t,id)=>g(`translate(${x} ${y})`,G(id,g(`rotate(${t})`,rec(-118,-112,250,250,M2,66)+rec(-126,-126,250,250,M,70)+pth('M-92 -34Q-86 -92 -28 -98Q-60 -74 -92 -34Z',M3)+lin('M-60 96Q10 112 86 84',M2,8))));p+=pav(166,980,-10,'pav1')+pav(204,1266,8,'pav2');
 p+=g('translate(500 1556) rotate(24)',pth('M-120 0A120 120 0 0 0 120 0Z',M)+pth('M-100 4A100 100 0 0 0 100 4Z',M3)+[-50,0,50].map(a=>lin(`M0 8L${a*1.5} ${86-Math.abs(a)*.6}`,C,7)).join(''));
 for(const[x,y,z]of[[714,1580,82],[840,1530,66],[774,1504,50]])p+=cir(x,y,z,'none',`stroke="${P}" stroke-width="20"`)+cir(x,y,z-17,'none',`stroke="${P3}" stroke-width="9"`);
 p+=cir(1024,1410,150,C2)+cir(1024,1410,126,C)+pth('M944 1410Q974 1350 1030 1370T1114 1410Q1074 1472 1018 1460T944 1410Z',C2);
 b+=cir(X+10,Y+18,346,D,'opacity=".25"')+cir(X,Y,342,P)+cir(X,Y,314,D)+cir(X,Y,296,R);
 for(let i=0;i<46;i++){const a=r()*6.283,q=60+r()*220,z=5+r()*17;b+=cir(X+Math.cos(a)*q,Y+Math.sin(a)*q,z,r()<.5?M2:'#C9501C','opacity=".9"')}
 let top='';for(let i=0;i<150;i++){const a=2.1+r()*3.5,q=172+Math.sqrt(r())*112,x=X+Math.cos(a)*q,y=Y+Math.sin(a)*q,e=r()*6.28,l=26+r()*26;top+=lin(`M${f1(x)} ${f1(y)}q${f1(Math.cos(e)*l*.5-9)} ${f1(Math.sin(e)*l*.5+9)} ${f1(Math.cos(e)*l)} ${f1(Math.sin(e)*l)}`,r()<.3?M2:r()<.5?M3:M,9)}
 for(let i=0;i<13;i++){const a=5.75+r()*1.9,q=196+r()*70;top+=g(`translate(${f1(X+Math.cos(a)*q)} ${f1(Y+Math.sin(a)*q)}) rotate(${f1(r()*360)})`,i%2?rec(-15,-13,30,26,C,6)+rec(-15,-13,30,8,P3,4):pth('M0 -24C22 -22 20 0 8 6C24 14 10 32 0 24C-10 32 -24 14 -8 6C-20 0 -22 -22 0 -24Z','#5B6B1E'))}
 return`<g id="set3"><g id="w3"${' clip-path="url(#iris)"'}><rect x="-900" y="-900" width="2900" height="3800" fill="${M}"/>`+ink('a3',h)+card+ink('a3p',p)+G('bowl',ink('a3b',b)+`<g clip-path="url(#soup)">${G('rip','')}</g>`+G('garn',ink('a3t',top)))+G('drops','')+'</g></g>'})();
const PC=[540,900],AIR=(()=>{const r=rnd(33);return Array.from({length:22},(_,i)=>({a:i*2.39996+r()*.4,d:430+r()*420,z:15+r()*20}))})(),
 // what the misal leaves on the dot: tarri with drips, sev, coriander, onion. Drawn for a radius of 400
 COAT=(()=>{const r=rnd(61);let h=pth('M392 78A400 400 0 0 1 -150 371A430 430 0 0 0 392 78Z','#C64A0C')+pth('M-398 -40C-392 -262 -214 -400 2 -400C224 -400 384 -250 399 -30C372 -58 350 -20 322 30C300 72 262 66 250 6C240 -50 204 -40 196 26C186 118 178 214 138 214C98 214 104 112 92 30C84 -34 44 -40 30 20C22 66 -14 72 -26 24C-40 -36 -84 -30 -92 44C-100 142 -104 292 -152 292C-200 292 -196 140 -208 50C-216 -14 -254 -20 -268 34C-280 86 -320 96 -334 44C-346 -4 -372 -44 -398 -40Z',R)
  +pth('M-352 -128C-318 -262 -210 -348 -66 -362C-190 -314 -270 -232 -296 -118C-306 -74 -362 -86 -352 -128Z','#D9682F')+[[-152,246,13],[138,170,11],[-300,40,8]].map(([x,y,z])=>ell(x-10,y-14,z*.7,z*1.9,'#E08A5A')).join('');
  for(let i=0;i<13;i++){const a=3.4+r()*2.6,q=110+r()*230;h+=cir(Math.cos(a)*q,Math.sin(a)*q,7+r()*17,M2,'opacity=".92"')}
  for(let i=0;i<46;i++){const edge=i<15,a=edge?3.5+Math.pow(r(),.8)*2.35:3.3+r()*2.9,q=edge?325+r()*70:70+r()*270,b=edge?a+(r()-.5)*2.5:r()*6.28,l=edge?44+r()*74:46+r()*44,x=Math.cos(a)*q,y=Math.sin(a)*q;h+=lin(`M${f1(x)} ${f1(y)}q${f1(Math.cos(b)*l*.5-18)} ${f1(Math.sin(b)*l*.5+18)} ${f1(Math.cos(b)*l)} ${f1(Math.sin(b)*l)}`,i%5==0?M2:i%2?M3:M,15)}
  for(const[x,y,t,k]of[[-196,-210,20,2.6],[168,-262,140,2.3],[286,-96,60,2.1],[-40,-150,250,2],[-318,-30,300,1.8]])h+=g(`translate(${x} ${y}) rotate(${t}) scale(${k})`,pth('M0 -24C22 -22 20 0 8 6C24 14 10 32 0 24C-10 32 -24 14 -8 6C-20 0 -22 -22 0 -24Z','#5B6B1E')+lin('M0 -16V20','#7F9130',3));
  for(const[x,y,t]of[[62,-256,20],[-104,-318,-30],[236,-196,50]])h+=g(`translate(${x} ${y}) rotate(${t})`,rec(-30,-25,60,50,C,11)+rec(-30,-25,60,15,P3,7));return h})(),DR=(()=>{const r=rnd(21);return Array.from({length:15},(_,i)=>({a:i*2.4+r()*.5,d:240+r()*330,z:17+r()*19,l:9+r()*7}))})(),
 PUF=(()=>{const r=rnd(8),o=[];for(let i=0;i<26;i++){const a=i*2.4;o.push({x:Math.cos(a)*(120+i*30),y:Math.sin(a)*(150+i*46)-60,z:330+r()*170,s:i*.13})}return o})();

// ---------- world 4: vineyard
const GR=[];[[0,4],[-.5,5],[0,4],[-.5,5],[0,4],[.5,3],[1,2],[1.5,1]].forEach(([o,n],j)=>{for(let i=0;i<n;i++)GR.push([408+(o+i)*174+(j%2?6:-4)+(j==4&&i==0?-26:j==4&&i==2?22:0),452+j*138,j,i])});
const GI=GR.findIndex(q=>q[2]==4&&q[3]==1),GO=GR.splice(GI,1)[0],GAP=[GO[0]-4,GO[1]+4];
const W4=(()=>{let h=pth('M-60 2050V1050L120 1000L190 890H392L450 990L640 1030L720 950H860L930 1020L1140 1040V2050Z',M3)+pth('M-60 2050V1080Q200 1036 420 1072T1140 1050V2050Z',M)+rec(-60,1130,1200,830,M2);
 for(let i=-9;i<=9;i++)h+=poly([[430+i*13,1130],[430+i*13+9,1130],[430+i*250+120,1960],[430+i*250-60,1960]],P);for(let i=0;i<4;i++){const y=1136+i*i*34+i*12;h+=lin(`M-60 ${y}H1140`,M2,4+i*3)}
 const vine=lin('M-90 270C180 190 330 330 560 250S900 160 1180 250',P2,40)+lin('M-90 270C180 190 330 330 560 250S900 160 1180 250',P3,9),stem=lin('M640 250C650 330 676 350 668 420',P2,24);
 const cr=rec(-60,1290,560,760,P)+[0,1,2,3,4].map(i=>rec(-60,1130+i*150,600,132,M3,6)+lin(`M10 ${1166+i*150}q160 18 300 0t200 6`,M,5)).join('')+rec(-30,1118,44,860,M)+rec(476,1118,44,860,M);
 return`<g id="w4"><rect id="sky4" x="-200" y="-400" width="1500" height="2360" fill="${C}"/>${G('land',ink('a4',h))}<g id="can">${ink('a4v',vine)}<g id="bunch">${ink('a4s',stem)}${GR.map((q,i)=>`<g id="gr${i}">${grape(q[0],q[1],92,(q[2]*3+q[3]*5)%7!=1)}</g>`).join('')}</g>${[[930,170,280,64,P,P3],[400,150,300,108,P2,P3],[90,300,250,40,P,P3],[1010,520,230,150,P2,P3]].map((a,i)=>`<g id="lf${i}">${ink('a4l'+i,leaf(...a))}</g>`).join('')}</g>${G('crate',g('rotate(-3 200 1300)',ink('a4c',cr)+txt('नाशिकची द्राक्षं',34,1222,66,P,800)))}${G('ridge',ink('a4r',pth('M-60 1790Q180 1700 470 1790T1140 1770V2000H-60Z',M2)+pth('M-60 1850Q240 1770 560 1846T1140 1826V2000H-60Z',M))+rec(-60,1975,1200,600,M))}</g>`})();

// ---------- world 5: TREK is the hill of Pandavleni
const LT=[['T',50,1000,262],['R',262,856,262],['E',494,712,262],['K',708,568,330]];
const W5=(()=>{const r=rnd(3);const lines=[[-460,1010,720],[232,866,246],[466,722,222],[676,578,760]];
 const night=rec(-1400,-2600,4000,6000,M)+pth('M-700 1500L-260 860H-60L60 940L200 880H420L560 760H700L900 640L1100 700V1500Z',M2);
 const day=G('c5',rec(-1400,-2600,4000,6000,C))+G('rings',cir(0,0,760,'#FBEFD2')+cir(0,0,520,'#FCE3AE')+cir(0,0,300,M3))+ink('a5h',pth('M-60 900L60 780H220L270 860L360 884L420 800H520L590 900L1140 960V1300H-60Z',M3)+pth('M-60 1010L120 930L300 960L340 900H480L560 1000L1140 1060V1400H-60Z',M));
 let h=pth('M-460 2050V1010H250L262 866H476L488 722H690L702 578H1440V2050Z',P);lines.forEach(([x,y,w])=>{for(let k=0;k<w/22-1;k++){const a=x+18+k*22+r()*6;h+=lin(`M${f1(a)} ${y+18}V${f1(y+60+r()*46)}`,k%3?D:P2,7)}h+=lin(`M${x+4} ${y}H${x+w-6}`,P3,13)});
 h+=pth('M-460 1230Q200 1080 420 1110T760 980T1440 800V1100Q800 1180 560 1210T-460 1360Z',P2);
 const cv=(x,y,n,s,id)=>{const w=n*92*s,q=rnd(n*7+3);let o=pth(`M${x-70*s} ${y+176*s}L${x-84*s} ${y+20*s}L${x-40*s} ${y-60*s}L${x+w*.3} ${y-92*s}L${x+w*.7} ${y-78*s}L${x+w+40*s} ${y-64*s}L${x+w+92*s} ${y+30*s}L${x+w+70*s} ${y+176*s}Z`,P2)+rec(x-22*s,y-6*s,w+44*s,150*s,D);for(let k=0;k<w/20+4;k++){const X=x-52*s+k*20*s;o+=lin(`M${f1(X)} ${f1(y-(50+q()*14)*s)}V${f1(y-(30-q()*14)*s)}`,k%3?P:P3,5*s)}o+=lin(`M${x-34*s} ${y-6*s}H${x+w+34*s}`,P3,9*s);
  o+=G('door'+id,pth(`M${x+112*s} ${y+144*s}V${y+58*s}a${26*s} ${34*s} 0 0 1 ${52*s} 0V${y+144*s}Z`,M)+pth(`M${x+121*s} ${y+144*s}v${-26*s}a${17*s} ${19*s} 0 0 1 ${34*s} 0v${26*s}Z`,M2));
  for(let i=0;i<=n;i++){const X=x+i*92*s;o+=poly([[X-15*s,y],[X+15*s,y],[X+9*s,y+26*s],[X-9*s,y+26*s]],P3)+rec(X-9*s,y+20*s,18*s,104*s,P3)+ell(X,y+34*s,15*s,9*s,C2)+rec(X-17*s,y+118*s,34*s,26*s,C2)}return o+rec(x-60*s,y+142*s,w+120*s,18*s,C2)};
 h+=cv(96,1232,3,.9,0)+cv(520,1186,4,1.05,1)+cv(1010,1120,2,.9,2);let st='';for(let i=0;i<31;i++){const y=1950-i*19,x=360+i*12,w=230-i*4.4;st+=`<g id="st${i}">${rec(x-w/2,y,w,12,i%2?C:C2)}</g>`}
 const tree=([x,y,s],i)=>`<g transform="translate(${x} ${y+s*1.3})"><g id="tr${i}">${lin(`M0 0V${-s*1.3}`,D,s*.2)+cir(0,-s*1.3,s,P2)+cir(-s*.3,-s*1.6,s*.42,P3)}</g></g>`;
 return`<g id="w5">${G('n5',night)}<g clip-path="url(#dawn)">${day}</g>${LT.map(([c,x,y,s],i)=>`<g id="L${i}">${txt(c,x,y,s,C,900,`stroke="${P}" stroke-width="0" paint-order="stroke" id="LL${i}"`)}</g>`).join('')}${ink('a5',h)}${st}${[[60,1230,34],[930,1010,30],[1030,1300,40],[60,1500,54],[840,1420,46],[720,1560,60],[960,1600,66]].map(tree).join('')}${G('chips','')}</g>`})();

const W9=(()=>{let ray='';for(let i=0;i<28;i++){const a=i/28*6.283;ray+=poly([[540+Math.cos(a-.045)*300,930+Math.sin(a-.045)*300],[540+Math.cos(a)*1700,930+Math.sin(a)*1700],[540+Math.cos(a+.045)*300,930+Math.sin(a+.045)*300]],P2)}return`<g id="w9" clip-path="url(#shock)">${rec(0,0,1080,1920,P)}${G('rays',ray)}</g>`})();
/*PART2*/
await load2();
$('stage').innerHTML=`<svg id="A" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>${RGH('rough',3.4)}<clipPath id="iris"><circle id="irisC" r="3000"/></clipPath><clipPath id="cut8"><rect id="cc8"/></clipPath><clipPath id="soup"><circle cx="${MX}" cy="${MY}" r="292"/></clipPath><clipPath id="dawn"><circle id="dawnC" cx="846" cy="300" r="0"/></clipPath><clipPath id="lit"><circle id="litC" r="0"/></clipPath><clipPath id="shock"><circle id="shockC" cx="540" cy="930" r="0"/></clipPath><clipPath id="line"><rect x="0" y="1104" width="1080" height="142"/></clipPath></defs>${G('sky7','')+W5+G('f7',W7())+W8()+W9+G('bars','')+W11()+W1+W3}${G('steam','')}${W4}</svg><canvas id="map" width="1080" height="1920"></canvas><svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs><filter id="near" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="13"/></filter></defs><g id="bars4"><rect id="barT" width="1080"/><rect id="barB" width="1080"/></g><g id="air4"></g><g id="steamB"></g>${LAYER()}<ellipse id="dot" fill="${O}"/><g id="coat">${COAT}</g><g id="near4"></g><g id="front4"></g></svg><div id="grain"></div>`;

// the textured layers never change: draw each once as a picture, at the size it is shown, and the film renders several times faster
const RES={a5:2.5,a5h:1.2,b1:3,b2:3,a8:1.7};await Promise.all([...document.querySelectorAll('g[filter="url(#rough)"]')].map(async e=>{const shown=[];for(let n=e;n&&n.style;n=n.parentElement)if(n.style.display=='none'){shown.push(n);n.style.display=''}const b=e.getBBox();shown.forEach(n=>n.style.display='none');
 const live=[...e.children].filter(q=>q.id||q.querySelector('[id]'));live.forEach(q=>q.remove());const x0=Math.max(-1400,Math.floor(b.x-12)),y0=Math.max(-1400,Math.floor(b.y-12)),w=Math.min(3000,Math.ceil(b.x+b.width+12))-x0,h=Math.min(3300,Math.ceil(b.y+b.height+12))-y0;if(w<2||h<2)return;const k=RES[e.id]||1.05,m=new Image;
 m.src=URL.createObjectURL(new Blob([`<svg xmlns="http://www.w3.org/2000/svg" width="${Math.ceil(w*k)}" height="${Math.ceil(h*k)}" viewBox="${x0} ${y0} ${w} ${h}"><defs>${RGH('rough',3.4)}</defs><g filter="url(#rough)">${e.innerHTML.replace(/&nbsp;/g,' ')}</g></svg>`],{type:'image/svg+xml'}));await m.decode();const c=document.createElement('canvas');c.width=Math.ceil(w*k);c.height=Math.ceil(h*k);c.getContext('2d').drawImage(m,0,0,c.width,c.height);const u=URL.createObjectURL(await new Promise(q=>c.toBlob(q)));e.removeAttribute('filter');e.innerHTML=`<image href="${u}" x="${x0}" y="${y0}" width="${w}" height="${h}" preserveAspectRatio="none"/>`;if(live.length){const n=document.createElementNS("http://www.w3.org/2000/svg","g");n.append(...live);n.setAttribute("filter","url(#rough)");e.append(n)}const t=new Image;t.src=u;await t.decode()}));
// ---------- the dot's places on the letters (world 5 units): cap height .7
const top5=i=>LT[i][2]-.698*LT[i][3],r5=27,PL=[[134,top5(0)-r5],[338,top5(1)-r5],[512,top5(2)-r5+1],[566,top5(2)-r5],[LT[3][1]+LT[3][3]*.058-r5*.8,top5(3)+34],[566,top5(2)-r5],[846,286]];
const hop=(f,a,b,p,q,h)=>{const u=(f-a)/(b-a);return[mix(p[0],q[0],u),mix(p[1],q[1],u)-4*h*u*(1-u)]};
// f -> [x,y,r,stretch,angle] in world 5
const acting5=f=>{let p,st=1,an=90,r=r5;const go=(a,b,A,B,h)=>{p=hop(f,a,b,A,B,h);const e=hop(f+.2,a,b,A,B,h),vx=e[0]-p[0],vy=e[1]-p[1],v=Math.hypot(vx,vy)*5;an=Math.atan2(vy,vx)*57.3;st=1+Math.min(.34,v*.011)*Math.min(1,(f-a)/1.5+.3)};
 const sit=(q,s)=>{p=[q[0],q[1]+r5*(1-1/s)];an=0;st=s};
 if(f<170){sit(PL[0],1+.34*Math.exp(-(f-165)/1.6)+.2*io(U(f,167.4,169.6)))}             // T: light as air
 else if(f<176.5)go(170,176.5,PL[0],PL[1],112);
 else if(f<184){const w=spring(f,176.5,9,5,3);sit(PL[1],1+.42*Math.exp(-(f-176.5)/1.8)+.34*io(U(f,180,183.4)));p[0]+=w}       // R: a wobble, a deeper crouch
 else if(f<191)go(184,191,PL[1],PL[2],86);
 else if(f<203){const u=U(f,191,199);p=[mix(PL[2][0],PL[3][0],io(U(f,194.5,200))),PL[2][1]];const tip=Math.sin(U(f,191,196)*3.14);p[0]-=tip*15;p[1]+=tip*9;an=-18*tip;st=1+.36*Math.exp(-(f-191)/1.6)+.12*tip+.4*io(U(f,199.6,202.6)*1);p[1]+=r5*(1-1/st)}       // E: only just, over the edge, hauls itself up
 else if(f<208.5)go(203,208.5,PL[3],PL[4],52);
 else if(f<210.5){p=[...PL[4]];an=90;st=1.42-.1*(f-208.5);p[0]+=r5*(1-1/st)}        // flat against the K
 else if(f<217){const u=U(f,210.5,217);p=[mix(PL[4][0],PL[5][0],out(u)),mix(PL[4][1],PL[5][1],in2(u))];an=90;st=1.22+.08*u;p[0]+=r5*(1-1/1.22)*(1-u)}        // slides off
 else if(f<240){let s=1+.75*Math.exp(-(f-217)/2.6);s+=spring(f,219,-.12,5,3);s+=.26*Math.exp(-Math.pow((f-223.5)/1,2));const c=io(U(f,226,231.6));s=mix(s,1.85,c);if(f<232){sit(PL[5],s);p[0]+=c*(U(f,228,231)*2.2*Math.sin(f*4.4))}
  else{go(232,240,PL[5],PL[6],128);r=mix(r5,50,io(U(f,232,240)))}}
 else{r=50;const s=1+.4*Math.exp(-(f-240)/2)+spring(f,242,-.13,7,5);p=[PL[6][0],PL[6][1]+50*(1-1/s)];an=0;st=s}
 return[p[0],p[1],r,st,an]};
const BELL=Array.from({length:17},(_,i)=>[(i-8)/8*2.4,Math.exp(-Math.pow((i-8)/8*2.4,2)/2)]),BSUM=BELL.reduce((a,q)=>a+q[1],0),glide=(f,sg,fn)=>BELL.reduce((a,[k,w])=>a+w*fn(f+k*sg),0)/BSUM;
const lerpK=(f,K)=>keys(f,K.map(q=>[q[0],q[1],u=>u]));
const cam5=f=>{const A=[172,814],B=[374,676],E=[628,566];const sg=Math.min(5.5,Math.max(.01,(f-165)*.5)),x0=q=>lerpK(q,[[170,A[0]],[178,B[0]],[185,B[0]],[194,E[0]],[230,E[0]],[240,540]]),y0=q=>lerpK(q,[[170,A[1]],[178,B[1]],[185,B[1]],[194,E[1]],[230,E[1]],[240,960]]),z0=q=>lerpK(q,[[230,Math.log(2.5)],[240,0]]);const s2=f>222?Math.min(3.2,5.5-(f-222)*.3>3.2?5.5-(f-222)*.3:3.2):sg,x=glide(f,s2,x0),z=glide(f,Math.min(s2,3.2),z0);let y=glide(f,s2,y0);y+=spring(f,217,4,5,3)+spring(f,240,-10,6,4);return[x,y,Math.exp(z)*(1+.018*out(U(f,241,264)))]};

const scr6=f=>{const k=cam5(f),a=acting5(Math.max(f,251));return[540+(a[0]-k[0])*k[2],960+(PL[6][1]-k[1])*k[2],50*k[2]]};
const raw=f=>{let d=[0,0,0,1,0],gx=0,gy=0,sh=null; // the dot on screen, and how far the paper has moved
 const on=[f<74,f>=60&&f<112.4,f>=112.2&&f<165.5,f>=149.5&&f<282];['w1','set3','w4','w5'].forEach((w,i)=>vis(w,on[i]));vis('steam',f>=97&&f<116);
 // ----- 1, 2
 const u1=io(U(f,31,46)),z=Math.exp(u1*Math.log(Z2)),c1=[FX*(1-z),FY*(1-z)],q1=[Q[0]*z+c1[0],Q[1]*z+c1[1]];
 if(on[0]){vis('w1bg',true);const m=back(U(f,12,19));T('msg2',f<12?'scale(0)':`translate(76 1179) scale(${m}) translate(-76 -1179)`);vis('msg2',f>=12);vis('bubArt',z<3);vis('bubFlat',z>=3);
  const pop=f>=53,sag=pop?1:0;T('hook',`translate(${sag*1.8*out(U(f,53,58))} ${sag*(-2.4*out(U(f,53,57)))}) rotate(${(pop?-5*out(U(f,53,57)):0)+spring(f,55,3.2,8,6)-1.6*Math.sin(U(f,49,53)*3.14)} ${X1+.2*S1} ${Y1-.27*S1})`);at('hole1',{opacity:f>=52?1:0});
  // it glances one way, then the other, squats, and is out
  let x=0,y=0,s=1;const R0=Q[2]*z;x+=keys(f,[[36,0],[39,-.2],[43,-.2],[46,.26],[49,.26],[51.5,-.06]])*R0;s=1+.3*io(U(f,49,52.6));
  if(f<53){s-=.1*Math.sin(U(f,20,26)*3.14);d=[q1[0]+x,q1[1]+R0*(1-1/s)*1,R0,s,0];if(f<15)d[3]=1}
  if(f>=53&&f<60){const u=out(U(f,53,59));d=[q1[0]+238*u,q1[1]-128*u-70*Math.sin(u*3.14),R0*mix(1,.96,u),1+.3*(1-u)+.02,mix(-46,-20,u)];d[0]+=-10*Math.sin(U(f,56,60)*3.1416)}}
 // ----- falls into its own hole; the hole is the way to the misal
 const pan=2000*io(U(f,150,165.4)),sw=4+spring(f,120,5.2,26,20)+spring(f,150.4,-3.4,14,9)+(1-out(U(f,112,121)))*-7;
 const rot=(x,y,a)=>{a/=57.2958;return[640+(x-640)*Math.cos(a)-(y-200)*Math.sin(a),200+(x-640)*Math.sin(a)+(y-200)*Math.cos(a)]};
 if(f>=104&&f<120){const g0=rot(...GAP,sw),u=in2(U(f,104,105.95));d=f<108.8?[mix(MX,PC[0],u),mix(MY,PC[1],u),f<105.95?52/(1-.881*U(f,104,105.95)):437-14*Math.exp(-(f-105.95)/.3)*0+9*U(f,106,108.8)+spring(f,105.95,20,1.6,.8),1,90]:[keys(f,[[108.8,PC[0]],[120,g0[0]]]),keys(f,[[108.8,PC[1]],[114,560],[120,g0[1],in2]]),keys(f,[[108.8,446],[114,170],[120,90]]),1+.2*Math.sin(U(f,112,120)*3.14),90]}
 const hf=U(f,60,75),H=[mix(463,MX,io(hf)),mix(1169,MY,io(hf))],hr=Q[2]*Z2*.97*Math.exp(inn(U(f,60,73.5))*2.75);
 if(f>=60&&on[0]){const k=hr/(Q[2]*.97);T('w1',`translate(${H[0]-Q[0]*k} ${H[1]-Q[1]*k}) scale(${k})`)}else if(on[0])T('w1',`translate(${c1[0]} ${c1[1]}) scale(${z})`);
 if(on[1]){const s3=mix(.3,1,in2(hf))+spring(f,75,.028,8,4),hot=in2(U(f,93,104)),jx=hot*7*Math.sin(f*5.1)*(f<104),jy=hot*5*Math.cos(f*6.3)*(f<104);
  const hit=1+.07*io(U(f,104.4,106))+spring(f,106,.03,2.2,1.4);T('w3',`translate(${H[0]+spring(f,106,-16,1.7,1.2)} ${H[1]+spring(f,106,22,1.5,1.2)}) scale(${s3*hit}) translate(${-MX} ${-MY})`);at('irisC',{cx:MX,cy:MY,r:f<74?hr/s3*out(U(f,60,63)):4000});
  T('bowl',`translate(${MX+jx} ${MY+jy}) scale(${1+spring(f,75,-.03,7,4)+.02*hot}) translate(${-MX} ${-MY})`);T('garn',`translate(${MX} ${MY}) scale(${1+spring(f,76,.05,9,5)}) translate(${-MX} ${-MY})`);
  T('pav1',`translate(${spring(f,75.5,-9,7,4)} 0) rotate(${spring(f,75.5,-3,8,4)})`);T('pav2',`translate(${spring(f,76,-9,7,4)} ${jy*.3}) rotate(${spring(f,76,3,8,4)})`);
  // ripples, a single bubble in the silence, then the heat
  let h='';for(const[a,w]of[[75,20],[77.5,15],[80.5,11]]){const u=U(f,a,a+17);if(u>0&&u<1)h+=cir(MX,MY,40+out(u)*262,'none',`stroke="${w>12?'#C9501C':M2}" stroke-width="${f1(w*(1-u*.6))}" opacity="${f1((1-u)*10)/10}"`)}
  for(const[a,x,y,s]of[[84.5,18,-10,30],[89,-22,16,22]]){const u=U(f,a,a+3.4),v=U(f,a+3.4,a+7);if(u>0&&v<1)h+=v?cir(MX+x,MY+y,s*(1+v*1.5),'none',`stroke="${M2}" stroke-width="${f1(7*(1-v))}"`):cir(MX+x,MY+y,s*out(u),'#C9501C')+cir(MX+x-s*.3,MY+y-s*.35,s*.24*u,M3)}
  if(f>=92&&f<104.4){const u=in2(U(f,92,104));h+=cir(MX+jx,MY+jy,50+u*110,'#C9501C')+cir(MX+jx,MY+jy,10+u*66,O)}
  if(f>=104){const u=U(f,104,112);h+=cir(MX,MY,60+out(u)*230,'none',`stroke="${M2}" stroke-width="${f1(26*(1-u))}"`)}
  if(f>=75&&f<78){h+=cir(MX,MY,62*(1-U(f,75,78)),D)}
  $('rip').innerHTML=h;
  let e='';{const u=U(f,75,84);if(u>0&&u<1){const k=Math.sin(Math.pow(u,.6)*3.1416),pt=[];for(let i=0;i<72;i++){const a=i/72*6.2832,q=70+k*(150+66*Math.pow(Math.abs(Math.sin(a*4.5+.4)),3)*(1+.3*Math.sin(a*2)));pt.push([MX+Math.cos(a)*q,MY+Math.sin(a)*q])}e+=poly(pt,'#C9501C')+cir(MX,MY,(70+k*118)*Math.min(1,.55+u),R)+(f<79?cir(MX,MY,58*(1-U(f,75,79)),D):'')}}DR.forEach((o,i)=>{if(i%2)return;const big=0,a=75.2,u=(f-a)/o.l;if(u<=0)return;const v=cl(u),D1=46+o.d*(big?1.5:.9)*v,k=1+1.5*Math.sin(v*3.14)*(big?1.5:.9),x=MX+Math.cos(o.a)*D1,y=MY+Math.sin(o.a)*D1;e+=u<1?ell(x,y,o.z*k*1.2,o.z*k*.88,R,o.a*57.3):D1>330?ell(x,y,o.z*1.25,o.z*1.05,R,o.a*57.3):''});$('drops').innerHTML=e;
  if(f<75){const u=in2(hf),a=[701,1041];d=[mix(a[0],H[0],io(U(f,60,70))),mix(a[1],H[1],io(U(f,60,70)))-34*Math.sin(U(f,60,64)*3.14),mix(178,62,1-Math.pow(1-hf,1.7)),1+.1*Math.sin(hf*3.14),mix(-20,60,hf)];}
  else if(f<104)d=f<78?[H[0],H[1],62*(1-U(f,75,78)),1,0]:[0,0,0,1,0]}
 // ----- too spicy: steam becomes the vineyard sky
 if(f>=97&&f<116){let a='',b='';PUF.forEach((o,i)=>{const w=i<3,k=w?.17*out(U(f,97+i*2,103+i*2))*(1-U(f,104,105)):1.2*io(U(f,108.6+o.s*.55,112.1+o.s*.1));if(k<=0)return;const x=w?MX+[-250,230,40][i]+Math.sin(f*.5+i)*8:PC[0]+o.x*(.3+.75*k),y=w?MY+[-190,-210,-300][i]-30*U(f,97,104):PC[1]+o.y*(.3+.8*k);a+=cir(x,y,o.z*k*1.12+14*Math.min(1,k*8),C2);b+=cir(x,y,o.z*k*1.12,C)});const full=f>=112.3;$('steam').innerHTML=full?rec(0,0,1080,1920,C):f<108?a+b:'';$('steamB').innerHTML=!full&&f>=108?a+b:''}else $('steamB').innerHTML='';
 // ----- the punch: bars snap in, the dot comes over them
 {const on=f>=104.5&&f<112.3;vis('bars4',on);if(on){const q=.42*io(U(f,104.7,105.5))+.58*out(U(f,105.4,106.3)),e=spring(f,106.3,-16,1.5,.9),T0=612*q+e,B0=1920-(1920-1190)*q-e;at('barT',{height:Math.max(0,T0)});at('barB',{y:B0,height:1920-B0})}
  let a='',c='';if(f>=104.2&&f<112.3)AIR.forEach((o,i)=>{const u=U(f,104.3,110.5),v=1-Math.pow(1-u,2.6),q=60+o.d*v*1.25,x=d[0]+Math.cos(o.a)*q,y=d[1]+Math.sin(o.a)*q*1.2,k=o.z*(.7+2.1*v),e=ell(x,y,k*1.2,k*.86,i%4?'#B8431A':R,o.a*57.3)+ell(x-k*.36,y-k*.36,k*.3,k*.17,'#E9A077',o.a*57.3);a+=e});
  if(f>=104.6&&f<112.3)for(const[x,y,z,w]of[[-1.05,-1.55,96,1],[1.12,1.62,120,1.1],[1.2,-1.2,58,.9]]){const v=1-Math.pow(1-U(f,104.6,111),2.4);c+=`<g filter="url(#near)">${ell(PC[0]+x*470*v*w,PC[1]+y*470*v*w,z*(.3+v),z*(.3+v)*.86,'#A93A12',30)}</g>`}
  $('air4').innerHTML=a;$('near4').innerHTML=c;at('near4',{opacity:f2(1-U(f,108.3,109.8))});{const k=out(U(f,108.5,110.8)),dn=1900*in2(U(f,111,114.4)),on=k>0&&f<114.4,Pf=[[-215,150,330],[225,120,345],[-20,-190,390],[30,330,360],[-40,90,360]];$('front4').innerHTML=on?Pf.map(([x,y,z])=>cir(PC[0]+x,PC[1]+y+dn+1500*(1-k),z*(.7+.3*k)+13,C2)).join('')+Pf.map(([x,y,z])=>cir(PC[0]+x,PC[1]+y+dn+1500*(1-k),z*(.7+.3*k),C)).join(''):''}$('grain').style.opacity=on?0:''}
 // ----- 4
 const cy4=-1500*(1-out(U(f,112,120)))+spring(f,120,16,8,5);
 if(on[2]){vis('sky4',f>=115.9);T('ridge',`translate(0 ${500*(1-out(U(f,112,120)))})`);T('w4',`translate(0 ${-pan})`);T('can',`translate(0 ${cy4})`);T('bunch',`rotate(${sw} 640 200)`);T('land',`translate(0 ${1000*(1-out(U(f,112,120)))})`);T('crate',`translate(0 ${1000*(1-back(U(f,112.5,121)))})`);
  const nudge=io(U(f,139,142))*(1-io(U(f,142.5,146))),shut=out(U(f,151,156));
  GR.forEach((q,i)=>{const dx=q[0]-GAP[0],dy=q[1]-GAP[1],D0=Math.hypot(dx,dy),k=spring(f,120+D0/210,1,7,4.4)*58*Math.exp(-D0/300);let x=dx/D0*k,y=dy/D0*k;if(q[2]==3&&q[3]==2){x+=nudge*-30;y+=nudge*46;x-=shut*22;y+=shut*44}if(q[2]==4&&q[3]==2)x+=nudge*26-shut*34;if(q[2]==4&&q[3]==0)x+=-nudge*16+shut*30;T('gr'+i,`translate(${f1(x)} ${f1(y)})`)});
  [0,1,2,3].forEach(i=>T('lf'+i,`rotate(${spring(f,120.5+i*.7,i%2?3:-3,17+i*2,13)} ${[930,400,90,1010][i]} ${[170,150,300,520][i]})`))}
 if(f>=120&&f<150){const g0=rot(...GAP,sw);let x=g0[0],y=g0[1]+cy4,s=1+.24*Math.exp(-(f-120)/1.8)+spring(f,122,-.07,6,4),a=0;x+=keys(f,[[131,0],[133.5,-7],[135.5,-7],[138,8],[139.5,8],[141,0]]);const nd=io(U(f,140,142.4));y+=nd*10;s+=nd*.1*(1-U(f,143,146));const sq=io(U(f,145.5,149.6));if(sq>0){a=90;s=1+.3*sq;y+=sq*22}d=[x,y,90,s,a]}
 // ----- 5
 const k5=cam5(f),scr=(x,y)=>[540+(x-k5[0])*k5[2],960+(y-k5[1])*k5[2]];
 if(on[3]){T('w5',`translate(${540-k5[0]*k5[2]} ${960-k5[1]*k5[2]+2000-pan}) scale(${k5[2]})`);const burst=U(f,239.6,252);at('dawnC',{r:f<239.6?0:40+out(burst)*2300});T('rings',`translate(846 300) scale(${Math.max(.001,back(U(f,240,254)))})`);
  const dip=[165,176.5,191,208.5].map((a,i)=>[0,spring(f,a,i==3?0:[6,8,11][i],6,3)]);dip[2][1]+=spring(f,217,17,6,4)-3*io(U(f,226,231.5))*(f<232);dip[3][1]+=spring(f,240,18,7,5);const rt=[0,spring(f,177,1.4,6,4),spring(f,191,-2.6,8,4)+spring(f,217,2.2,7,5),spring(f,208.5,3.6,5,4)];
  LT.forEach(([c,x,y,s],i)=>{T('L'+i,`translate(0 ${dip[i][1]}) rotate(${rt[i]} ${x+s*.3} ${y})`);at('LL'+i,{'stroke-width':10*io(U(f,233,241))})});
  [0,1,2].forEach(i=>{const u=back(U(f,243+i*2.6,247+i*2.6)),q=[[96+138*.9,1232+144*.9],[520+138*1.05,1186+144*1.05],[1010+138*.9,1120+144*.9]][i];T('door'+i,`translate(${q[0]} ${q[1]}) scale(1 ${Math.max(0,u)}) translate(${-q[0]} ${-q[1]})`)});
  for(let i=0;i<31;i++){const u=out(U(f,241+(30-i)*.32,244+(30-i)*.32)),x=360+i*12,y=1956-i*19;T('st'+i,`translate(${x} ${y}) scale(${u} 1) translate(${-x} ${-y})`)}
  for(let i=0;i<7;i++)T('tr'+i,`scale(${Math.max(0,back(U(f,242+i*1.1,249+i*1.1)))})`);
  // stone chips from the corner of the K; the last one lands on its head
  let c='';if(f>=208.5&&f<240){const K0=[LT[3][1]+20,top5(3)+20],t=f-208.5;[[-3.2,-8,9],[-1.8,-10.5,6.5],[-4.6,-5,5],[-1.1,-6,7]].forEach(([vx,vy,z],i)=>{const x=K0[0]+vx*t*1.7,y=K0[1]+vy*t+.95*t*t;if(y<760)c+=g(`translate(${f1(x)} ${f1(y)}) rotate(${f1(t*(24+i*9))})`,poly([[-z,-z*.6],[z*.4,-z],[z,z*.3],[-z*.2,z]].map(q=>[q[0]*1.5,q[1]*1.5]),C))});
   const u=t/15,h0=PL[5][1]-r5;if(f<223.5){c+=g(`translate(${f1(mix(K0[0],PL[5][0]+4,u))} ${f1(mix(K0[1],h0-10,u)-4*150*u*(1-u))}) rotate(${f1(t*31)})`,poly([[-13,-8],[5,-13],[13,5],[-3,12]],C))}else{const v=f-223.5;c+=g(`translate(${f1(PL[5][0]+4-v*7)} ${f1(h0-10-v*7+1.15*v*v)}) rotate(${f1(-v*29)})`,poly([[-13,-8],[5,-13],[13,5],[-3,12]],C))}}
  $('chips').innerHTML=c;gx=(540-k5[0]*k5[2]);gy=960-k5[1]*k5[2]+2000;['n5','c5','rings'].forEach(i=>vis(i,f<252));if(f>=252){const dn=in2(U(f,256,276))*1900;$('w5').setAttribute('transform',`translate(0 ${dn}) `+$('w5').getAttribute('transform'))}}
 if(f>=150&&f<165){const g0=rot(...GAP,sw),u=U(f,150,165.4),q=scr(...PL[0]),k=io(u),y0=g0[1]+22;d=[mix(g0[0],q[0],k),q[1]+2000*(1-k)-(q[1]+2000-y0)*Math.pow(1-U(f,150,165),1.12),mix(90,r5*2.5,k),1.3-.06*u,90]}
 if(f>=165){const[x,y,r,s,a]=acting5(f),q=scr(x,y);d=[q[0],q[1],r*k5[2],s,a]}
 {const e=play2(f);if(e)d=e}
 // -----
 at('dot',{cx:f2(d[0]),cy:f2(d[1]),rx:f2(d[2]*d[3]),ry:f2(d[2]/d[3]),transform:`rotate(${f1(d[4])} ${f1(d[0])} ${f1(d[1])})`});
 $('grain').style.backgroundPosition=`${Math.round(gx)}px ${Math.round(f<252?gy-pan:0)}px`;window.DOT=d;return 1};
window.raw=F=>raw(pace(F));let TRACK=null;try{const q=await fetch('track.json?'+Date.now());if(q.ok&&!window.BAKE)TRACK=await q.json()}catch(e){}
// the dot's own track, baked by bake.py: contact point, size and shape each eased, so landings swell and settle and never snap
window.seek=F=>{raw(pace(F));if(TRACK){const t=cl(F/END)*(TRACK.n-1),i=Math.min(TRACK.n-2,Math.floor(t)),u=t-i,a=TRACK.d[i],b=TRACK.d[i+1];if(a&&b){const v=a.map((q,k)=>mix(q,b[k],u)),l=Math.hypot(v[3],v[4]),st=Math.exp(l),an=Math.atan2(v[4],v[3])*28.648;DOT=[v[0],v[1],v[2],st,an];at('dot',{cx:f2(v[0]),cy:f2(v[1]),rx:f2(v[2]*st),ry:f2(v[2]/st),transform:`rotate(${f2(an)} ${f2(v[0])} ${f2(v[1])})`})}}coat(pace(F));return 1};
const coat=f=>{const on=f>=104.3&&f<111;vis('coat',on);if(on){const o=U(DOT[2],90,230)*(f<111);at('coat',{opacity:f2(o)});T('coat',`translate(${f2(DOT[0])} ${f2(DOT[1])}) scale(${f2(DOT[2]/400*100)/100}) rotate(${f2(-7+6*U(f,104,106)+5*U(f,106,110))})`)}};
// how far things move while the shutter is open: tells the renderer how many moments to average
window.speed=(F,len)=>{const f0=pace(F),c=x=>{const k=cam5(x),fast=[[104,106.4,700],[108.5,113,420],[374,394,200],[517,548,250],[605,622,150]].find(q=>x>=q[0]&&x<=q[1]+2&&f0>=q[0]&&f0<=q[1]);if(fast)return[x*fast[2],0,0];return x>=252?[x<284?1900*in2(U(x,256,276))+1300*out(U(x,260,284)):x<333?1500*in2(U(x,316,327.6)):x<374?900*io(U(x,329,355))+1300*in2(U(x,341,346)):x<415?view(x).s*900:x<517?0:x<620?0:1180*io(U(x,637,650)),0,0]:x>=165?[540-k[0]*k[2],960-k[1]*k[2],k[2]*900]:x>=149.5?[0,2000*io(U(x,150,165.4)),0]:x>=112&&x<121?[0,1500*out(U(x,112,120)),0]:x<47?[Math.exp(io(U(x,31,46))*Math.log(Z2))*170,0,0]:x>=60&&x<75?[Math.exp(inn(U(x,60,73.5))*2.75)*180,0,0]:[0,0,0]};
 const g1=()=>[DOT[0],DOT[1],DOT[2]];seek(F);const a=g1(),p=c(f0);seek(F+len);const b=g1(),q=c(pace(F+len));return Math.max(Math.hypot(b[0]-a[0],b[1]-a[1])+Math.abs(b[2]-a[2]),Math.hypot(q[0]-p[0],q[1]-p[1])+Math.abs(q[2]-p[2]))};
window.END=END;seek(0);window.READY=1})();
