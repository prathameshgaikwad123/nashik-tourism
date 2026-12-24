// ---------- seconds 8.4-22, part of film.js (same helpers). build2() gives the drawings, play2(f) moves them and returns the dot.
const hx=(a,b,u)=>'#'+[1,3,5].map(i=>Math.round(mix(parseInt(a.slice(i,i+2),16),parseInt(b.slice(i,i+2),16),cl(u))).toString(16).padStart(2,'0')).join(''),hx3=(L,u)=>u<.5?hx(L[0],L[1],u*2):hx(L[1],L[2],u*2-1);
const wave=(x,y,h,f,s=1)=>{const w=k=>Math.sin(f*.23+k*2.3+x)*k*7*s;let t='',b='';for(let i=0;i<=8;i++){const k=i/8;t+=`L${f1(x+k*72*s)} ${f1(y-h+w(k)-4*k)}`;b=`L${f1(x+k*(72-18*(i==8))*s)} ${f1(y-h+(42-12*k)*s+w(k))}`+b}return lin(`M${x} ${y}V${y-h}`,D,5*s)+pth('M'+(t+b).slice(1)+'Z',M)};
// 7 the ghat
const SUN=[372,842,142],REF=(()=>{const r=rnd(12);return Array.from({length:17},(_,i)=>({y:1006+i*i*1.7+i*12,w:(150-i*1.5)*(.72+.42*r()),dx:(r()-.5)*44,h:8+i*.9,p:r()*6}))})(),
 RNG=[[760,900,'#FBEFD2','#DD9A5E','#6B4C94'],[758,690,'#FBEFD2','#E8A64C','#97698F'],[520,500,'#FCE3AE','#F3B33C','#CC8A56'],[300,350,M3,'#F7BC4A',M],[298,226,M3,M3,M3]];
const steps=(()=>{const s=[[1010,520],[1062,500],[1118,466],[1174,420],[1262,330],[1346,200],[1436,40],[1530,-80],[1650,-80],[1790,-80]];return s.map(([y,x],i)=>{const n=(s[i+1]||[1950])[0];return poly([[x,y],[1300,y],[1300,n],[x-6,n]],i%2?'#E3D3B2':C2)+poly([[x,y],[1300,y],[1300,y+14+i*2],[x-3,y+14+i*2]],C)}).join('')})();
const W7=()=>{let far=pth('M-60 1010V930L40 846H130L170 900L300 916L330 880H470L520 930H1140V1010Z',P2)+rec(-60,1000,1200,1100,P2);for(const[x,w,k]of[[560,60,54],[640,44,80],[-10,66,46],[62,48,70]])far+=rec(x,986-k,w,k+20,P)+poly([[x-6,986-k],[x+w+6,986-k],[x+w-4,970-k],[x+4,970-k]],P);far+=shikhara(152,990,74,150,P,P2,0);
 const r=rnd(12);for(let i=0;i<34;i++)r();let rip='';for(let i=0;i<30;i++)rip+=rec(r()*1080,1004+i*17,40+r()*150,5,P2,3);
 const town=wada(930,1010,240,300,P,D,D,M)+shikhara(780,1010,270,560,D,P2,0)+shikhara(652,1010,130,262,P,P3,0)+rec(700,900,170,112,D)+pth('M744 1012V950q41 -44 82 0V1012Z',M)+chhatri(566,1036,132,P,D,M3);
 return G('far7',ink('a7f',far))+cir(0,0,142,O,'id="set7"')+G('water7',rec(-100,984,1300,1100,P)+G('rip7',rip))+G('ref7','')+G('naav7','')+G('town7',G('flags7','')+ink('a7t',town))+G('ghat7',ink('a7s',steps)+txt('गोदाघाट',724,1246,60,P,800)+G('birds','')+G('diya',''))};
// 8 the lanes
const LZ=1.42,Lm=([x,y])=>[(x-1290)*LZ,(y-640)*LZ],Ls=p=>'M'+p.map(q=>Lm(q).map(f1).join(' ')).join('L'),J=[571,423];
const HS=HOUSES.map(([x,y,s,t])=>{const[a,b]=Lm([x,y]);return{a,b,z:Math.min(s*LZ*.94,120),t,d:Math.hypot(a-J[0],b-J[1])}});
const TR3=[[[491,643],[507,569],[537,473],[571,423]],[[571,423],[541,412],[469,383],[410,361],[366,349]],[[571,423],[645,446],[720,481]]];
const plen=p=>p.slice(1).reduce((s,q,i)=>s+Math.hypot(q[0]-p[i][0],q[1]-p[i][1]),0),walk=(p,u)=>{let d=plen(p)*cl(u),o=[p[0]];for(let i=1;i<p.length;i++){const l=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);if(d<=l){const k=l?d/l:0;o.push([mix(p[i-1][0],p[i][0],k),mix(p[i-1][1],p[i][1],k)]);return o}d-=l;o.push(p[i])}return o};
const W8=()=>{let h=rec(-1500,-1500,4200,5000,P),l='';for(let i=-20;i<90;i++)l+=lin(`M-900 ${i*34}H2000`,'#352376',3);l+=RIVER.map(p=>pth(Ls(p)+'Z',P2)).join('');for(const[c,p]of LANES)l+=lin(Ls(p),D,[34,30,38,50][c]||34);for(const[c,p]of LANES)l+=lin(Ls(p),P3,[16,15,22,32][c]||16);
 const roof=(z)=>rec(-z/2+5,-z/2+7,z,z,D)+rec(-z/2,-z/2,z,z/2,M)+rec(-z/2,0,z,z/2,M2)+[-.3,-.1,.1,.3].map(k=>lin(`M${f1(k*z)} ${f1(-z*.44)}V${f1(z*.44)}`,'#B87404',z*.03)).join('')+lin(`M${f1(-z/2)} 0H${f1(z/2)}`,M3,z*.06);
 const s=112,b='कसं',X=140+wide(b,s,800)+8,sign=ink('a8s',rec(84,742,810,330,D,26)+rec(72,728,810,330,C,26)+rec(90,746,774,294,P,16)+rec(102,758,750,270,'none',10,`stroke="${C}" stroke-width="4"`)+[[118,774],[836,774],[118,1012],[836,1012]].map(q=>cir(...q,9,M)).join(''))+txt('पण जायचं',140,880,s,C,800)+txt(b,140,1000,s,M,800)+hook(X,1000,s,M)+cir(...socket(X,1000,s),M);
 return`<g id="w8">${h}<g clip-path="url(#lit)">${ink('a8',l)}</g>${HS.map((q,i)=>`<g transform="translate(${f1(q.a)} ${f1(q.b)}) rotate(${q.t})"><g id="hs${i}">${roof(q.z)}</g></g>`).join('')}${G('trail','')}</g>${G('sign',sign)}`};
// The one moment that comes out of the screen. Timed in film frames (t, 30 a second), because it is played like music:
// lost - thud - thud - thud thud - thudthudthud - CRUSHED - silence - a push that fails - a push that does not - BREAK - the pin stabs the map
const T8={on:353.5,sign:367.5,crush:442.5,push1:463,fail:472.5,push2:474,brk:487.5,go:505.5,slam:517.5},THUD=[[397.5,190],[412.5,400],[420,520],[427.5,620],[431.25,695],[435,765],[438.75,825],[442.5,884]];
const LN={L:[[571,423],[541,412],[469,383],[410,361],[366,349],[298,338],[182,315]],R:[[571,423],[645,446],[720,481],[808,524],[856,532]],U:[[571,423],[589,423],[628,324],[646,273]],D:[[571,423],[537,473],[507,569],[491,643]]};
const barH=t=>{let h=0,w=0;for(const[a,v]of THUD){h+=(v-w)*in2(U(t,a-2.4,a));w=v}for(const[a]of THUD.slice(0,7))h+=spring(t,a,-11,3,1.6);return h},
 thump=t=>THUD.reduce((s,[a],i)=>s+spring(t,a,(i<7?9+i*1.4:26),3.1,2),0),
 bulge=t=>t<T8.fail?.36*out(U(t,T8.push1,469))*(1-in2(U(t,470.6,T8.fail)))*(1+.04*Math.sin(t*5)*U(t,466,470)):.86*Math.pow(U(t,T8.push2,486.6),1.5)+.14*in2(U(t,485.5,T8.brk))+.022*Math.sin(t*5.7)*U(t,477,486);
const camK=[[353.5,2.2,491,643,400,1160],[359,2.1,520,540,420,1060],[370,1.25,571,423,540,760],[384,1.25,571,423,540,760],[396,1.5,330,360,470,820],[400,1.5,330,360,480,825],[411,1.8,800,500,580,885],[415,1.85,780,490,570,890],[420,2,610,390,540,925],[428,2.15,560,450,540,940],[441,2.7,571,423,540,955],[452,2.9,571,423,540,960],[486,3.1,571,423,540,960]];
const cam8=t=>{const sg=Math.min(3.2,Math.max(.01,(t-353.5)*.45)),k=i=>glide(t,sg,x=>lerpK(x,camK.map(q=>[q[0],i==1?Math.log(q[1]):q[i]]))),z=Math.exp(k(1));return[z,k(4)-k(2)*z,k(5)-k(3)*z]};
// which lane, from where to where: it searches, panics, and ends where it began
const RUN=[[354,361.5,'D',1,0],[384,395,'L',0,1],[399,405,'L',1,0],[404.6,411.4,'R',0,1],[413.6,417,'R',1,0],[417,419.6,'U',0,1],[420.8,423.4,'U',1,0],[423.6,427,'D',0,.6],[428,430.8,'D',.6,0],[431.4,433.4,'L',0,.3],[433.6,435.2,'L',.3,0],[435.4,437.4,'R',0,.3],[437.6,439.4,'R',.3,0]];
const crack=(x,y,a,l,w,s)=>{const P1=[[x,y]],r=rnd(s);let A1=a;for(let i=0;i<6;i++){A1=a+(r()-.5)*1.3;x+=Math.cos(A1)*l/6;y+=Math.sin(A1)*l/6;P1.push([x,y])}const m=(k,o)=>[...P1.map(([X,Y],i)=>[X-Math.sin(a)*k*(1-i/6),Y+Math.cos(a)*k*(1-i/6)]),...P1.map(([X,Y],i)=>[X+Math.sin(a)*k*(1-i/6),Y-Math.cos(a)*k*(1-i/6)]).reverse()];return poly(m(w),M3)+poly(m(w*.62),C)};
const CRK=[[0,-1,-1.57,640,17,3,478.6],[-14,1,1.57,600,17,4,480.2],[-110,-1,-2.25,500,12,5,481.6],[112,1,.9,480,12,17,482.6],[110,-1,-.85,540,13,8,483.4],[-110,1,2.2,500,13,9,484.1],[-70,-1,-1.9,350,8,13,484.7],[70,-1,-1.2,380,8,21,485.2],[60,1,1.25,350,8,25,485.7],[-66,1,1.9,330,8,31,486.1]];
// the black itself, cut into pieces that fit together exactly: whole until the break, then they fly
const SHARD=(()=>{const r=rnd(91),o=[];for(const top of[1,0]){const c=5,n=4,V=[];for(let j=0;j<=n;j++){V.push([]);for(let i=0;i<=c;i++){const e=i==0||i==c,f=j==0||j==n;V[j].push([i*216+(e?0:(r()-.5)*150),(top?j*200:1120+j*200)+(f?0:(r()-.5)*130)])}}for(let j=0;j<n;j++)for(let i=0;i<c;i++){const q=[V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]];for(const t of r()<.5?[[0,1,2],[0,2,3]]:[[0,1,3],[1,2,3]]){const p=t.map(k=>q[k]),x=(p[0][0]+p[1][0]+p[2][0])/3,y=(p[0][1]+p[1][1]+p[2][1])/3;o.push({p:p.map(v=>[v[0]-x,v[1]-y]),x,y,w:(r()-.5)*46,v:.42+r()*.95,g:r()})}}}return o})();
const RAYS=(()=>{let h=rec(-200,-200,1480,2320,M);for(let i=0;i<36;i++){const a=i/36*6.283,w=i%2?.07:.045;h+=poly([[Math.cos(a-w)*9,Math.sin(a-w)*9],[Math.cos(a-w)*1900,Math.sin(a-w)*1900],[Math.cos(a+w)*1900,Math.sin(a+w)*1900],[Math.cos(a+w)*9,Math.sin(a+w)*9]].map(q=>[q[0]+540,q[1]+880]),i%2?C:M3)}return h})();
const pinS=t=>keys(t,[[T8.brk,4.7],[490,6.35,out],[493.5,5.35],[T8.go,5.62],[T8.slam,1,u=>(5.62-Math.pow(5.62,1-Math.pow(u,1.25)))/4.62]]),pinY=t=>keys(t,[[T8.brk,960],[491,845,out],[T8.go,852],[T8.slam,778,io]]),PIN='M0 0C-22 -58 -86 -90 -86 -152A86 86 0 0 1 86 -152C86 -90 22 -58 0 0Z';
const still8=t=>{if(t<T8.on||t>T8.slam)return null;const c=cam8(Math.min(t,T8.brk)),b=t<T8.brk?1:0,fly=t<T8.brk?0:900*(1-Math.exp(-(t-T8.brk)/2.4));return[barH(t)*b,(c[1]+c[0]*560)*b,(c[2]+c[0]*560)*b,bulge(t)*260*b,1500*in2(U(t,T8.sign-6,T8.sign))*b,fly,pinS(t)*150*(1-b)]};
// 9, 10 the painted map: city units -> screen. The sheet is 830 x 1475 units, folded 4 by 5
const SH=[2050,357,830,1475],STOP=[['रामकुंड',2205,920],['कपालेश्वर मंदिर',2442,735],['काळाराम मंदिर',2580,850],['सीता गुफा',2760,795],['नारोशंकर मंदिर',2475,1090]];
let SHEET;const load2=async()=>{const c=document.createElement('canvas'),k=2;c.width=SH[2]*k;c.height=SH[3]*k;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.filter='contrast(1.05) saturate(1.06)';await Promise.all([...Array(16)].map((_,i)=>new Promise(ok=>{const m=new Image;m.onload=()=>{x.drawImage(m,(i%4*1250-1200-SH[0])*k,((i>>2)*750-300-SH[1])*k,1250*k,750*k);ok()};m.src=`../../nashiktourism/kumbh-mela-2027/map/img/h${i>>2}${i%4}.webp`})));x.filter='none';x.strokeStyle=C;x.lineWidth=44;x.strokeRect(0,0,c.width,c.height);SHEET=c};
const view=f=>{const s=keys(f,[[375,1.5],[380,1.4],[394,1.2],[398,1.2],[410,1.5],[515,1.55,u=>u]]),
 ax=keys(f,[[375,540],[381,470],[394,540+(2205-2465)*1.2],[398,540+(2205-2465)*1.2],[410,540+(2205-2478)*1.5],[515,540+(2205-2478)*1.55,u=>u]]),ay=keys(f,[[375,930],[394,960+(920-1095)*1.2],[398,960+(920-1095)*1.2],[410,960+(920-1096)*1.5],[515,960+(920-1096)*1.55+30,u=>u]]);return{s,ax,ay,at:(x,y)=>[ax+(x-2205)*s,ay+(y-920)*s]}};
const paint=f=>{const c=$('map'),x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,1080,1920);if(f<375||f>=532)return;const v=view(f),shut=f>=517,hc=shut?2:0,hr=shut?2:1,ho=shut?STOP[4]:STOP[0];
 const op=(d,a,l,st)=>d==0?1:shut?1-inn(U(f,517+(3-Math.min(3,d))*1.1,527-d*.6+1)):cl(back(U(f,a+(d-1)*st,a+(d-1)*st+l)),0,1.06);
 const cw=[0,1,2,3].map(i=>op(Math.abs(i-hc),377,7,3)),rh=[0,1,2,3,4].map(j=>op(Math.abs(j-hr),380.5,7,3)),pop=shut?1-inn(U(f,524,531.5)):back(U(f,374.2,378));
 const W=SH[2]/4*v.s*pop,H=SH[3]/5*v.s*pop,[px,py]=v.at(ho[1],ho[2]);let sx=shut?mix(px,540,io(U(f,518,531))):px,sy=shut?mix(py,860,io(U(f,518,531))):py;
 const X=[],Y=[];X[hc]=sx-((ho[1]-SH[0])/(SH[2]/4)-hc)*W;for(let i=hc;i<4;i++)X[i+1]=X[i]+W*cw[i];for(let i=hc-1;i>=0;i--)X[i]=X[i+1]-W*cw[i];Y[hr]=sy-((ho[2]-SH[1])/(SH[3]/5)-hr)*H;for(let j=hr;j<5;j++)Y[j+1]=Y[j]+H*rh[j];for(let j=hr-1;j>=0;j--)Y[j]=Y[j+1]-H*rh[j];
 const flat=shut?U(f,517,522):1-U(f,397,406),amp=17*flat,zg=b=>(b%2?1:-1)*amp,each=(fn)=>{for(let j=0;j<5;j++)for(let i=0;i<4;i++){const w=X[i+1]-X[i],h=Y[j+1]-Y[j];if(w<1||h<1)continue;fn(i,j,w,h)}};
 const dk=Math.min(1,flat*1.4);x.fillStyle='rgba(16,8,44,.5)';if(flat>.02||shut)each((i,j,w,h)=>{x.setTransform(1,(zg(i+1)-zg(i))/w,0,1,X[i]+22*pop,Y[j]+zg(i)+34*pop);x.fillRect(0,0,w,h+.5)});
 each((i,j,w,h)=>{x.setTransform(1,(zg(i+1)-zg(i))/w,0,1,X[i],Y[j]+zg(i));const sw=SHEET.width/4,sh=SHEET.height/5;x.drawImage(SHEET,i*sw,j*sh,sw,sh,0,0,w+.6,h+.6);const fold=Math.max(1-cw[i],1-rh[j]),odd=(i+j)%2;x.fillStyle=odd?`rgba(250,249,245,${.12*dk})`:`rgba(26,15,64,${Math.min(.75,.2*dk+fold*.6)})`;x.fillRect(0,0,w+.6,h+.6);if(dk>0){x.fillStyle=`rgba(250,249,245,${.7*dk})`;if(i)x.fillRect(-1.5,0,3,h);if(j)x.fillRect(0,-1.5,w,3)}});const veil=.12*U(f,425,432)*(1-U(f,516,521));if(veil>0){x.setTransform(1,0,0,1,0,0);x.fillStyle=`rgba(45,27,105,${veil})`;x.fillRect(0,0,1080,1920)}};
const GRN='#0F6B4A',pillW=t=>wide(t,38,700)+92;
const LAB=[[-1,66,40],[0,-62,-20],[0,70,-60],[0,-62,0],[1,-6,252]].map(([,dy,dx])=>[dx,dy]);
const LAYER=()=>{const pill=(n,t)=>{const w=pillW(t);return rec(-w/2,-34,w,68,C,34)+rec(-w/2+5,-29,w-10,58,GRN,29)+cir(-w/2+36,0,23,C)+txt(n,-w/2+36,13,36,GRN,800,'text-anchor="middle"')+txt(t,-w/2+70,13,38,C,700)};
 const by=1066;return G('route','')+STOP.map((q,i)=>`<g id="pl${i}">${pill(i+1,q[0])}</g>`).join('')+G('btn',rec(80,by+12,724,128,D,64,'opacity=".35"')+G('btnT',rec(72,by,724,128,C,64)+rec(82,by+10,704,108,P,54,'id="btnF"')+txt('पंचवटी पायी',216,by+84,70,C,800)+cir(146,by+64,40,C)+cir(151,by+40,9,P)+lin(`M149 ${by+57}L146 ${by+72}L134 ${by+90}M146 ${by+72}L158 ${by+90}M132 ${by+68}L149 ${by+57}L162 ${by+68}`,P,8)))+G('osm',rec(540,1206,420,42,C,10)+txt('© OpenStreetMap contributors',556,1235,25,P,600))+G('fx','')+`<path id="pin" fill="${C}" d="M0 0C-22 -58 -86 -90 -86 -152A86 86 0 0 1 86 -152C86 -90 22 -58 0 0Z"/>`};
// 11 the address, 12 the reply
let A;const W11=()=>{const w=['Nashik','Tourism'],k=w.map(t=>936/wide(t,1000)*1000),x=66,y1=590,y2=y1+k[1]*.98+20,y3=y2+k[0]*.86,r=k[0]*.158,cx=x+r+6,cxm=x+r*2+34;A={k,x,y1,y2,y3,r,cx,L:[]};
 const s=688/((wide(w[0],1000)+wide(w[1],1000)+wide('com',1000))/1000+.33),u=278,b=574,w0=wide(w[0],s),w1=wide(w[1],s);A.s=s;A.in=[[u,b,s/k[0]],[u+w0,b,s/k[1]],[u+w0+w1+.33*s,b,s/k[0]]];A.dotIn=[u+w0+w1+.165*s,b-.105*s,.115*s];
 let n=0;const word=(t,X,Y,S,i)=>`<g id="wd${i}">${[...t].map((c,j)=>{const lx=X+wide(t.slice(0,j),S);A.L.push([lx+wide(c,S)/2,Y,i]);return`<g id="lt${n++}">${txt(c,lx,Y,S,P)}</g>`}).join('')}</g>`;A.w=[[x,y1],[x,y2],[cxm,y3]];A.comR=cxm+wide('com',k[0]);
 const N=5,W=1080/N;let tor='';for(let i=0;i<N;i++)for(let j=0;j<=9;j++){const t=j/9,X=i*W+t*W,Y=26+Math.sin(t*Math.PI)*76;tor+=cir(X,Y,19,j%2?M:M2)+cir(X-4,Y-4,8,j%2?M3:M)}let str='';for(let i=0;i<=N;i++)str+=`<g id="to${i}">${[0,1,2,3].map(j=>cir(i*W,44+j*34,18-j,j%2?M:M2)+cir(i*W-4,40+j*34,7,M3)).join('')}</g>`;
 let sk=rec(-60,1800,1200,240,C2);for(const[X,ww,H]of[[120,110,230],[250,170,420],[390,120,250],[770,150,340],[900,96,190]])sk+=shikhara(X,1810,ww,H,C2,C);sk+=chhatri(540,1810,150,C2,C,C)+chhatri(1020,1810,120,C2,C,C);sk=sk.replaceAll(M,C2).replaceAll(D,C2);
 const q=hook(134+wide(ask1,S1,800)+10,282+0,S1,C),top=rec(76,0,880,392,P,54)+pth('M82 322Q80 398 42 408Q120 412 168 382Z',P);
 const bubR=rec(236,380,772,252,M,54)+pth('M1002 562Q1004 638 1042 648Q964 652 916 622Z',M);
 return`<g id="w11">${rec(-1200,-100,3500,2200,C,0,'id="bg11"')}<g id="thread">${G('sky11',ink('a11k',sk))}${G('tor11',ink('a11t',tor)+str)}<g id="old">${ink('a12o',top)+txt('भाऊ,',134,122,72,C,600)+txt('नाशिकमध्ये',134+wide('भाऊ, ',72,600)+6,122,72,C,600)+txt(ask1,134,282,S1,C,800)+q+cir(...socket(134+wide(ask1,S1,800)+10,282,S1),C)}</g>${G('rep',ink('a12b',bubR))}${word(w[0],x,y1,k[0],0)+word(w[1],x,y2,k[1],1)+word('com',cxm,y3,k[0],2)}${lin(`M278 594H966`,P,6,'id="ul"')}<ellipse id="gap" fill="${M2}"/>${G('chala',G('chl',['चला,','नाशिक','फिरूया!'].map((t,i,a)=>`<g id="ch${i}">${txt(t,70+wide(a.slice(0,i).join(' ')+(i?' ':''),86,800),1206,86,P,800)}</g>`).join(''),'clip-path="url(#line)"'))}${lin('M914 468l12 12l24 -28M936 474l7 7l24 -28',P,6,'id="tick"')}</g></g>`};

const play2=f=>{let d=null;
 // ---- the sky keeps its rings; day turns to dusk around the rising dot
 const on7=f>=252&&f<333,s0=scr6(f);vis('sky7',on7);vis('f7',f>=258&&f<333);
 const rise=io(U(f,254,282)),nite=io(U(f,316,328));
 if(on7){const lift=26*Math.sin(U(f,254,262)*3.14)*0,x=mix(s0[0],SUN[0],io(U(f,256,284))),y=mix(s0[1],SUN[1],rise)-110*Math.sin(Math.pow(U(f,254,284),.8)*3.1416),R1=mix(s0[2],SUN[2],io(U(f,256,284)));
  const br=1+.012*Math.sin((f-284)*.13)*U(f,284,292);d=[x,y,R1*br,1+.2*Math.exp(-Math.pow((f-256.5)/2.2,2))-.0,90];if(f<254){const q=io(U(f,252,254));d=[s0[0],s0[1]+s0[2]*(1-1/(1+.22*q)),s0[2],1+.22*q,0]}
  const t=io(U(f,256,284)),cx=mix(s0[0],x,1),cy=mix(s0[1]+14,y,U(f,254,262)),sun=f>=316;$('sky7').innerHTML=rec(0,0,1080,1920,sun?hx(P2,P,nite):hx3([C,'#CF9170',P2],t))+RNG.map(([a,b,p,m,q])=>cir(sun?SUN[0]:cx,sun?mix(SUN[1],1010,nite):cy,mix(a*1.018,b,t)*(1-nite)*(1+.006*Math.sin(f*.09)*U(f,284,290)),hx3([p,m,q],t))).join('')}
 // the town comes up like stage scenery, each layer with its own weight
 if(f>=258&&f<333){const go=in2(U(f,316,327.6)),yy=(a,b)=>1300*(1-out(U(f,a,b)));T('far7',`translate(0 ${yy(259,280)*.7+go*500})`);T('water7',`translate(0 ${yy(260,280)})`);T('town7',`translate(0 ${yy(263,284)+go*1500})`);T('ghat7',`translate(${go*1500} ${yy(266,286)})`);
  at('water7',{opacity:1});at('rip7',{transform:`translate(${f1(Math.sin(f*.05)*10)} 0)`,opacity:1-nite});
  $('flags7').innerHTML=wave(780,349,95,f);
  // pigeons on the steps: each nods now and then, never together. The naav drifts in with the water and leaves to the left as the sun goes
  {const nod=(a,b)=>[a,b].reduce((q,t)=>q+Math.sin(Math.PI*U(f,t,t+7))**2,0);$('birds').innerHTML=pigeon(546,1176,1.04,1,.45*nod(290,309))+pigeon(660,1176,.94,-1,.45*nod(299,340),P3,P2)+pigeon(908,1120,.88,-1,nod(304,340));
   T('naav7',`translate(${f1(-900*in2(U(f,315,327)))} ${f1(1300*(1-out(U(f,260,280))))})`);$('naav7').innerHTML=naav(196+.55*(f-284),1108+2*Math.sin(f*.12),.92,f*.16)}
  $('diya').innerHTML=[[462,1274,0],[552,1274,2]].map(([x,y,p])=>lamp(x,y,6*Math.sin(f*.31+p),1+.1*Math.sin(f*.47+p))).join('');
  // the sun goes under; its reflection pulls itself together
  const sink=in2(U(f,316,327));at('set7',{cx:SUN[0],cy:SUN[1]+sink*320,r:SUN[2]});vis('set7',f>=316);
  const pull=io(U(f,318,328)),grow=U(f,272,288),CC=[400,1160],R=54;let h='';if(f<328)REF.forEach((o,i)=>{const e=(i-8)/8.6*R,sh=Math.sin(f*.12+o.p)*(9+i*.7),w=mix(o.w*(1+.12*Math.sin(f*.09+o.p*2))*out(cl(grow*2.2-i*.07)),Math.sqrt(R*R-e*e),pull),x=mix(SUN[0]+o.dx+sh,CC[0],pull),y=mix(o.y,CC[1]+e,pull),q=mix(o.h,R/8,pull);if(w>1)h+=rec(x-w,y-q/2*pull,w*2,q,O,mix(8,2,pull))});T('ref7','');$('ref7').innerHTML=h;
  if(f>=316)d=f<328?[0,0,0,1,0]:[400,1160,54*(1+spring(f,328,.1,6,4)),1,0]}
 // ---- lost, crushed, out
 {const t=FT,on8=t>=T8.on&&t<T8.brk,out8=t>=T8.brk&&f<384;vis('w8',on8);vis('sign',on8&&t>=T8.sign-6&&t<436);vis('brk',out8);let blk='',near='',g8='';
 if(on8){const[z,ox,oy]=cam8(t),sh=thump(t),q8=p=>[ox+p[0]*z,oy+p[1]*z],B0=bulge(t),tr=Math.sin(t*7.3)*4*U(t,476,486);T('w8',`translate(${ox+tr} ${oy+sh}) scale(${z})`);at('litC',{cx:491,cy:643,r:30+2100*Math.pow(U(t,355,374),1.6)});
  HS.forEach((q,i)=>{const a=356+Math.min(15,q.d/75);T('hs'+i,`scale(${Math.max(0,back(U(t,a,a+7)))})`)});
  let p=LN.D[3],an=0,st=1;const m={L:0,R:0,U:0,D:0};for(const[a,b,k,x,y]of RUN)if(t>=a){const u=mix(x,y,io(U(t,a,b))),w=walk(LN[k],u);p=w[w.length-1];m[k]=Math.max(m[k],k=='D'&&x==1&&a<360?1-u:Math.max(u,x));if(t<b){const v=walk(LN[k],cl(u+.03*(y>x?1:-1))),q=v[v.length-1];an=Math.atan2(q[1]-p[1],q[0]-p[0])*57.3;st=1+.24*Math.sin(U(t,a,b)*3.1416)}}
  $('trail').innerHTML=Object.keys(LN).map(k=>{if(m[k]<.02)return'';if(k=='D'&&t<423)return lin('M'+walk([...LN.D].reverse(),m.D).map(q=>q.map(f1).join(' ')).join('L'),O,13,'stroke-dasharray="1 27"');return lin('M'+walk(LN[k],m[k]).map(q=>q.map(f1).join(' ')).join('L'),O,13,'stroke-dasharray="1 27"')}).join('');
  // the question drops in, is knocked about by every thud, and is swallowed
  const dr=U(t,T8.sign-6,T8.sign),dn=250+90*U(t,395,398)+95*U(t,410,413)+130*U(t,418,421);T('sign',`translate(66 ${dn-1500*(1-in2(dr))+sh}) rotate(${-4+6*(1-dr)+spring(t,T8.sign,3.2,7,4)-2*U(t,395,398)-3*U(t,410,413)+spring(t,397.5,2,5,3)+spring(t,412.5,2.6,5,3)} 480 890)`);
  // the black closes; under the last pushes it bends, then cracks
  const H=barH(t),half=960-H,B1=half+84*B0+Math.max(0,B0)*0,ed=x=>B1+150*B0*Math.exp(-Math.pow((x-540)/210,2));if(H>0){let a='M-20 -40H1100',b='M-20 1960H1100';for(let x=1100;x>=-20;x-=B0>0?28:1120){a+=`L${x} ${f1(960-ed(x)+sh)}`;b+=`L${x} ${f1(960+ed(x)+sh)}`}blk=pth(a+'Z','#000')+pth(b+'Z','#000')}
  CRK.forEach(([x,sd,a,l,w,s,b])=>{const k=out(U(t,b,b+2.2));if(k>0)blk+=crack(540+x,960+sd*(ed(540+x)-4),a,l*k*(1+.25*U(t,484,T8.brk)),w*(1+1.6*in2(U(t,484,T8.brk))),s)});
  // the dot: scared, then flat, then stubborn
  const R1=keys(t,[[353.5,54],[372,56],[396,62],[412,70],[428,92],[442.5,142]]),s=q8(p),tm=U(t,427,441)*4;let x=mix(s[0],540,io(U(t,436,442.5))),y=mix(s[1],960,io(U(t,436,442.5)))+sh;x+=Math.sin(t*6.1)*tm*(t<442.5);const lim=half-1;let rx=R1*st,ry=R1/st,a=an;if(t>=396){const room=Math.max(0,half-Math.min(R1*1.06,lim)-6);y=960+sh+Math.max(-room,Math.min(room,y-sh-960))}
  if(t>=436||ry>lim){ry=Math.min(R1,lim);rx=R1*R1/ry;a=0}
  if(t>=T8.crush){ry=75+220*B0;rx=mix(268,300,cl(B0))-46*Math.sin(cl(B0)*3.1416)+spring(t,T8.crush,26,5,3)+spring(t,T8.fail,20,5,3);x=540+tr*.6;y=960+sh+tr*.4;a=0}
  const rr=Math.sqrt(rx*ry);d=[x,y,rr,rx/rr,a];g8=Math.min(1,H/180)}
 if(out8){const u=t-T8.brk,sx=spring(t,T8.brk,-26,2.6,2.2),sy=spring(t,T8.brk,34,2.3,2.2),K1=pinS(t),hy=pinY(t),pf=.6+.4*back(U(t,T8.brk,T8.brk+4.5)),tx=540+sx,ty=hy+sy+152*K1;
  $('brk').innerHTML=g(`translate(${f1(sx*.5)} ${f1(sy*.5)}) rotate(${f1(u*.28)} 540 880)`,RAYS)+(u<3.2?rec(0,0,1080,1920,C,0,`opacity="${f2(Math.pow(1-u/3.2,1.4))}"`):'');
  if(t<T8.slam){const tau=3.5*(1-Math.exp(-u/2.1))+.05*u+11*Math.pow(U(t,T8.go-1,T8.slam),1.7);SHARD.forEach((o,i)=>{const X=o.x-540,Y=(o.y-930)*.8,l=Math.hypot(X,Y)||1,q=tau*112*o.v,x=o.x+X/l*q*.95,y=o.y+Y/l*q*1.2,k=(1-.38*U(tau,0,3))*(o.g>.86?1+.42*tau:1),h=poly(o.p,'#000');if(x<-420||x>1500||y<-420||y>2340)return;const tf=`translate(${f1(x)} ${f1(y)}) rotate(${f1(o.w*tau*.8)}) scale(${f2(k)})`;if(o.g>.86&&tau>1.2)near+=`<g filter="url(#near)">${g(tf,h)}</g>`;else blk+=(tau>.4?g(`translate(${f1(x+14)} ${f1(y+22)}) rotate(${f1(o.w*tau*.8)}) scale(${f2(k)})`,poly(o.p,D,'opacity=".28"')):'')+g(tf,h)});
   blk+=g(`translate(${f1(tx+30*K1/5)} ${f1(ty+46*K1/5)}) scale(${f2(K1)})`,pth(PIN,D,'opacity=".32"'));
   vis('pin',true);T('pin',`translate(${f1(tx)} ${f1(ty)}) scale(${f2(K1*pf)}) translate(0 ${f1(152-152/pf)})`);d=[540+sx,hy+sy,62*K1,1,90];
   near+=g(`translate(${f1(540+sx)} ${f1(hy+sy)}) scale(${f2(K1/5.3)})`,pth('M-268 -96C-240 -210 -160 -276 -52 -292C-150 -240 -206 -180 -226 -84C-234 -56 -276 -64 -268 -96Z','#F9A36B',`opacity="${f2(U(u,1,4)*(1-U(t,T8.go+4,T8.slam-2)))}"`))}
  g8=1-U(t,T8.go,T8.slam)}
 $('shut').innerHTML=blk;$('near8').innerHTML=near;$('grain').style.opacity=g8?f2(.65*(1-g8)):''}
 // ---- it lands, the map opens
 vis('w9',f>=375&&f<518);if(f>=375&&f<518){at('shockC',{r:f<390?20+out(U(f,374.6,384))*1500:4000});T('rays',`rotate(${(f-375)*.35} 540 930)`)}
 paint(f);const v=view(f),stp=i=>v.at(STOP[i][1],STOP[i][2]);let fx='';vis('osm',(FT>=358&&FT<427)||(f>=375&&f<520));T('osm',FT<430?'translate(0 -566)':'');
 if(f>=375&&f<390)for(const[a,w]of[[375,24],[378,12]]){const u=U(f,a,a+11);if(u>0&&u<1){const q=stp(0);fx+=cir(q[0],q[1],70+out(u)*430,'none',`stroke="${C}" stroke-width="${f1(w*(1-u))}"`)}}
 const pinK=1-inn(U(f,406,410));if(f>=375)vis('pin',f<410);else if(FT<T8.brk)vis('pin',false);
 if(f>=375&&f<415){const q=stp(0),hp=Math.max(0,pinK),sq=.2*Math.exp(-(f-375)/2.2)*Math.cos((f-375)*1.15),k=io(U(f,406,410));T('pin',`translate(${q[0]} ${q[1]}) scale(${hp*(1+sq)} ${hp*(1-sq)})`);d=[q[0],mix(q[1]-152*(1-sq),q[1]-48,k),mix(62,48,io(U(f,404,411))),1+sq*(1-k),0];const cr=io(U(f,411,414.6));if(cr>0){d[3]=1+.45*cr;d[1]=q[1]-48/d[3]}}
 // ---- one tap, five stops
 vis('btn',f>=403&&f<524);if(f>=403&&f<524){const s=f<516?back(U(f,403,410)):1-inn(U(f,516,523)),pr=f>=425?Math.exp(-Math.pow((f-425)/3,2)):0;T('btn',`translate(434 1130) scale(${Math.max(0,s)*(1-.035*pr)}) translate(-434 -1130)`);T('btnT',`translate(0 ${12*pr})`);at('btnF',{fill:hx(P,P2,pr)});if(f>=425&&f<437){const u=U(f,425,437);fx+=`<rect x="${72-46*out(u)}" y="${1066-46*out(u)}" width="${724+92*out(u)}" height="${128+92*out(u)}" rx="${64+46*out(u)}" fill="none" stroke="${C}" stroke-width="${f1(16*(1-u))}"/>`}}
 const HT=[425,440,455,470,484,498],SP=[600,1066],hop2=(a,b,p,q,h,e=u=>u)=>{const u=e(U(f,a,b)),r=48,x=mix(p[0],q[0],u),y=mix(p[1],q[1],u)-4*h*u*(1-u),vy=q[1]-p[1]-4*h*(1-2*u),vx=q[0]-p[0],s=1+Math.min(.3,Math.hypot(vx,vy)/(b-a)*.0042);return[x,y-r,r,s,Math.atan2(vy,vx)*57.3]},sit2=(q,s)=>[q[0],q[1]-48/s,48,s,0];
 let got=0;if(f>=414.6&&f<518){const S0=stp(0);if(f<425)d=hop2(414.6,425,S0,[SP[0],SP[1]+12],230);
  else if(f<429){d=sit2([SP[0],SP[1]+12*Math.exp(-Math.pow((f-425)/3,2))],1+.5*Math.exp(-(f-425)/1.7)+.2*io(U(f,427.4,429)))}
  else if(f<440)d=hop2(429,440,SP,S0,260);
  else if(f<446)d=sit2(S0,1+.4*Math.exp(-(f-440)/1.6)+.26*io(U(f,443,446)));
  else if(f<455)d=hop2(446,455,S0,stp(1),150);                          // a climb
  else if(f<461){d=sit2(stp(1),1+.3*Math.exp(-(f-455)/1.6)-.1*Math.sin(U(f,457,461)*3.14));d[0]+=5*Math.sin(U(f,456,461)*6.28)}
  else if(f<470)d=hop2(461,470,stp(1),stp(2),70);                       // a small step down
  else if(f<475)d=sit2(stp(2),1+.42*Math.exp(-(f-470)/1.5)+.3*io(U(f,472.4,475)));
  else if(f<484)d=hop2(475,484,stp(2),stp(3),190);                      // over the wall
  else if(f<489){d=sit2(stp(3),1+.34*Math.exp(-(f-484)/1.4)+.3*io(U(f,486.6,489)));d[0]+=9*Math.exp(-(f-484)/2)}
  else if(f<498)d=hop2(489,498,stp(3),stp(4),250);                      // the long way home
  else{d=sit2(stp(4),1+.55*Math.exp(-(f-498)/2)+spring(f,500,-.1,7,5)+.42*io(U(f,513.6,518)))}
  got=f<440?0:f<446?1:f<455?1+U(f,446,455):f<461?2:f<470?2+U(f,461,470):f<475?3:f<484?3+U(f,475,484):f<489?4:f<498?4+U(f,489,498):5}
 vis('route',f>=440&&f<518);if(f>=440&&f<518){const P5=[0,1,2,3,4].map(stp),n=Math.min(5,Math.floor(got)),pp=P5.slice(0,n);if(got<5&&got>n){const u=got-n;pp.push([mix(P5[n-1][0],P5[n][0],u),mix(P5[n-1][1],P5[n][1],u)])}const D1='M'+pp.map(q=>q.map(f1).join(' ')).join('L');let h=pp.length>1?lin(D1,C,26)+lin(D1,O,11,'stroke-dasharray="1 23"'):'';for(let i=0;i<n;i++){const k=back(U(f,HT[i+1]-.5,HT[i+1]+4)),w=U(f,501+i*2.4,509+i*2.4);h+=cir(...P5[i],19*k,C)+cir(...P5[i],11*k,GRN);if(w>0&&w<1)fx+=cir(...P5[i],22+out(w)*52,'none',`stroke="${C}" stroke-width="${f1(11*(1-w))}"`);const j=U(f,HT[i+1],HT[i+1]+9);if(j>0&&j<1)fx+=cir(...P5[i],20+out(j)*74,'none',`stroke="${C}" stroke-width="${f1(13*(1-j))}"`)}$('route').innerHTML=h}
 STOP.forEach((q,i)=>{const a=HT[i+1];vis('pl'+i,f>=a&&f<524);if(f<a||f>=524)return;const s=f<516?back(U(f,a,a+6)):1-inn(U(f,516+i*.5,521+i*.5)),c=stp(i),w=pillW(q[0]),x=Math.max(72+w/2,Math.min(1008-w/2,c[0]+LAB[i][0])),y=c[1]+LAB[i][1],k=.02*Math.sin(U(f,501+i*2.4,509+i*2.4)*3.14)*3;T('pl'+i,`translate(${f1(mix(c[0],x,cl(s)))} ${f1(mix(c[1],y,cl(s)))}) scale(${Math.max(0,s)*(1+k)})`)});
 $('fx').innerHTML=fx;
 // ---- the map folds up behind it; the address is waiting
 vis('w11',f>=517);if(f>=517){const {k,y3,r,cx,comR}=A,gy=y3-r*.93,rx=905,out11=inn(U(f,603,612));
  T('sky11',`translate(0 ${760*(1-out(U(f,526,543)))+760*out11})`);T('tor11',`translate(0 ${-260*(1-back(U(f,528,540)))-300*out11})`);for(let i=0;i<=5;i++)T('to'+i,`rotate(${spring(f,534+i*.6,9,15,14)+1.2*Math.sin(f*.11+i)} ${i*216} 40)`);
  // letters drop in one after the other; they feel the dot arrive
  A.L.forEach(([x,y,w],i)=>{const a=524.5+[i*1.0,2.6+(i-6)*.85,13+(i-13)*1.4][w],u=U(f,a,a+7),land=a+7;let dy=w==0?(u<1?-(y+240)*(1-in2(u)):spring(f,land,-13,7,3.2)):(u<1?(2180-y)*(1-out(u)):spring(f,land,-9,7,3));let rot=0,dx=0,sx=1;const hit=570+Math.hypot(x-cx,y-y3)/190;dy+=spring(f,hit,-20*Math.exp(-Math.hypot(x-cx,y-y3)/620)-4,8,5);if(w==2){dx=spring(f,570,26,9,4.5);rot=[-1,.5,3][i-13]*io(U(f,548,553))*(1-io(U(f,570,576)))*1.4+spring(f,570.4,5,8,4);const t=(i-13),pass=Math.exp(-Math.pow((f-(566.5-t*2.2))/1.8,2));dy+=pass*16}T('lt'+i,`translate(${f1(dx)} ${f1(dy)}) rotate(${f1(rot*10)/10} ${f1(x)} ${y})`)});
  [0,1,2].forEach(i=>{const u=U(f,577+i*4,584+i*4);T('ch'+i,`translate(0 ${f1(90*(1-back(u)))})`);at('ch'+i,{opacity:u>0?1:0})});
  // the big address becomes the reply in the chat
  const m=io(U(f,608,615.5)),m2=io(U(f,612.5,619)),ms=io(U(f,605.5,614)),sc=i=>mix(1,A.in[i][2],ms),mx=(i)=>mix(mix(A.w[i][0],150,ms),A.in[i][0],m),my=(i)=>mix(mix(A.w[i][1],640+i*92,ms),A.in[i][1],m2);A.w.forEach(([x,y],i)=>T('wd'+i,ms?`translate(${mx(i)} ${my(i)}) scale(${sc(i)}) translate(${-x} ${-y})`:''));{const back2=f>=612;T('chala',back2?`translate(278 474) scale(${54/86}) translate(-70 -1206)`:'');if(f>=600)[0,1,2].forEach(i=>{const u=back2?back(U(f,618.5+i*1.4,623.5+i*1.4)):1-inn(U(f,602+i*.7,606.5+i*.7));T('ch'+i,`translate(0 ${f1(100*(1-u))})`);at('ch'+i,{opacity:u>.01?1:0})})}
  const bb=back(U(f,609,619));vis('rep',f>=609);T('rep',`translate(1008 632) scale(${Math.max(0,bb)}) translate(-1008 -632)`);T('old',`translate(0 ${-90-520*(1-out(U(f,608,620)))})`);vis('old',f>=607);vis('ul',f>=618);at('ul',{'stroke-dasharray':`${688*out(U(f,618,625))} 900`});vis('tick',f>=622);at('tick',{'stroke-dasharray':`${90*U(f,622,628)} 400`});
  const sw=io(U(f,637,650));T('thread',sw?`translate(${-1180*sw} 0)`:'');const di=A.dotIn;vis('gap',f>=634);at('gap',{cx:di[0],cy:di[1],rx:di[2]*.92,ry:di[2]*.92});
  const from=view(518).at(STOP[4][1],STOP[4][2]);
  if(f>=518&&f<535){const u=U(f,518,535),h=360;const x=mix(from[0],rx,io(u)),y0=from[1]-48,yy=mix(y0,gy,u)-4*h*u*(1-u),vy=(gy-y0-4*h*(1-2*u))/17;d=[x,yy,mix(48,r,u),1+Math.min(.28,Math.abs(vy)*.0042),90]}
  else if(f>=535&&f<570){let s=1+.45*Math.exp(-(f-535)/1.7)+spring(f,537,-.1,6,4),x=rx,a=0;x-=14*io(U(f,541,544))*(1-io(U(f,546,549)));const pk=io(U(f,548,551.5))*(1-io(U(f,554,556.4))),cr=io(U(f,555.6,558.4));s=s*(1-.36*pk)+.5*cr;
   if(f<558.4)d=[x+6*pk*Math.sin((f-551)*1.4),y3-r/s*.93-(0),r,s,0];else{const u=U(f,558.4,570),h=300,yy=gy-4*h*u*(1-u),vx=(cx-rx)/11.6,vy=-4*h*(1-2*u)/11.6;d=[mix(rx,cx,u),yy,r,1+Math.min(.26,Math.hypot(vx,vy)*.0032),Math.atan2(vy,vx)*57.3]}}
  else if(f>=570&&f<638){const s=1+.42*Math.exp(-(f-570)/1.8)+spring(f,572,-.12,7,5),q=sc(2);let X=mx(2)+mix((cx-A.w[2][0])*q,di[0]-A.in[2][0],m),Y=my(2)+mix(-r/s*.93*q,di[1]-A.in[2][1],m2),R2=mix(r*q,di[2],m),S=s;const c=io(U(f,633,637.6));if(c>0){R2*=1+.5*c;S=1+.35*c}d=[X,Y,R2,S,0]}}
 // ---- the next friend. The last frame is the first frame
 if(f>=634){vis('w1',f>=636.5);T('w1',`translate(${1180*(1-io(U(f,637,650)))} 0)`);vis('w1bg',false);vis('msg2',false);vis('bubArt',true);vis('bubFlat',false);T('hook','');at('hole1',{opacity:f<656?1:0});
  if(f>=637.6&&f<655){const u=U(f,637.6,655),a=A.dotIn,h=250,e=u;const x=mix(a[0],Q[0],io(u)),y=mix(a[1],Q[1],e)-4*h*u*(1-u),vy=(Q[1]-a[1]-4*h*(1-2*u))/17;d=[x+800*u*u*u*(1-u),y,mix(a[2]*1.5,Q[2],u)+44*Math.sin(u*3.1416),1+Math.min(.24,Math.abs(vy)*.005)*Math.min(1,(1-u)*6),90]}
  if(f>=655){const s=1+.34*Math.exp(-(f-655)/.8)*(f<659);d=[Q[0],Q[1]+Q[2]*(1-1/s),Q[2],s,0];if(f>=658.5)d=[Q[0],Q[1],Q[2],1,0]}}
 at('dot',{stroke:C,'stroke-width':f1(11*U(f,374.5,376)*(1-U(f,522,527))*(f<530))});return d};
