// "The Dot", 30 s at 100 BPM: one beat is exactly 18 frames, so every landing sits on a frame and on a drum.
// seek(frame) draws any moment, also between frames (the renderer uses that for motion blur). EV lists the sound cues.
const S=document.getElementById('stage'),P='#2D1B69',D='#1A0F40',M='#F2A71B',O='#E8621A',C='#FCFAF7',B=.6,EV=[];
const el=(c,css,p=S,h='')=>{const e=document.createElement('div');e.className=c;e.style.cssText=css;e.innerHTML=h;p.append(e);return e};
const off=(b,c,d)=>{const l=[];for(let i=1;i<=d;i++)l.push(`${i}px ${i}px 0 ${b}`);for(let i=d+1;i<=2*d;i++)l.push(`${i}px ${i}px 0 ${c}`);return l.join(',')};
const seg=new Intl.Segmenter('mr',{granularity:'grapheme'}),WORDS=[];
const word=(p,t,x,y,s,[a,b,c],d=Math.round(s*.055))=>{const dv=/[\u0900-\u097f]/.test(t),e=el('k'+(dv?' dv':''),`left:${x}px;top:${y}px;font-size:${s}px;color:${a};text-shadow:${off(b,c,d)}`,p,[...seg.segment(t)].map(g=>`<span>${g.segment==' '?'&nbsp;':g.segment}</span>`).join(''));e.L=[...e.children];WORDS.push(e);return e};
const fit=(e,w)=>{const k=w/(e.offsetWidth*1.03);if(k<1)e.style.fontSize=parseFloat(e.style.fontSize)*k+'px';return e},mid=(e,cx=535)=>{e.style.left=cx-e.offsetWidth/2+'px';return e};
const scene=bg=>el('sc',`background:${bg}`),top_=()=>el('sc top',''),lab=(p,t,y,c,s=64)=>el('lb',`top:${y}px;color:${c};font-size:${s}px`,p,t),disc=(p,x,y,d,c)=>el('a',`left:${x-d/2}px;top:${y-d/2}px;width:${d}px;height:${d}px;border-radius:50%;background:${c}`,p);
const IMG='../../nashiktourism/kumbh-mela-2027/map/img/',cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),sm=u=>{u=cl(u);return u*u*u*(u*(6*u-15)+10)};
(async()=>{await Promise.all(['900 90px Poppins','700 60px Poppins'].map(f=>document.fonts.load(f,'कुठे Nashik?')));await document.fonts.ready;
const q=scene(M),misal=scene(P),grape=scene(C),trek=scene(M),river=scene(P),all=scene(C),mapS=scene(P),days=scene(C),kumbh=scene(P),upd=scene(M),end=scene(C),daysT=top_(),kumT=top_();
// ---- 1 question
const w1=mid(word(q,'रविवारी',0,256,160,[C,P,D])),w2=mid(word(q,'कुठे',0,508,376,[P,C,P],18)),w3=word(q,'जायचं',96,1040,232,[C,P,D]),qx=96+w3.offsetWidth+10,qm=word(q,'?',qx,985,300,[P,C,P],16);qm.style.clipPath='inset(-20% -40% 31.5% -20%)';const QD=[qx+86,1231];
// ---- 2 misal, on a striped table
const table=el('a',`left:0;top:1290px;width:1080px;height:640px;background:${M}`,misal);[0,1,2,3,4,5].forEach(i=>el('a',`left:${i*180+90}px;top:0;width:90px;height:640px;background:${C}`,table));el('a',`left:0;top:0;width:1080px;height:26px;background:${D}`,table);
const m1=mid(fit(word(misal,'झणझणीत',0,400,262,[C,M,D],14),900)),bowlB=el('a','left:270px;top:905px;width:540px;height:400px',misal),bowl=el('a',`left:0;top:0;width:540px;height:270px;border-radius:0 0 270px 270px;background:${C}`,bowlB);el('a',`left:180px;top:262px;width:180px;height:34px;border-radius:0 0 14px 14px;background:${C}`,bowlB);
const pav=[0,1].map(i=>el('a',`left:${i?850:50}px;top:1130px;width:180px;height:166px;border-radius:95px 95px 26px 26px;background:${M};box-shadow:inset -18px -14px 0 #C98410`,misal));const m2=lab(misal,'Misal',990,P,92);m2.style.zIndex=3;m2.style.fontWeight=900;
const drops=Array.from({length:7},(_,i)=>disc(misal,0,0,[34,24,40,28,36,22,30][i],O));
// ---- 3 grapes, over vineyard rows
const rowsV=el('a','left:0;top:0',grape),g1=mid(word(grape,'द्राक्षं',0,262,352,[P,M,P],14)),GR=[[0,0],[-1,0],[1,0],[-.5,.87],[.5,.87],[-1.5,.87],[1.5,.87],[-1,1.74],[0,1.74],[1,1.74],[-.5,2.6],[.5,2.6],[0,3.45]].map(([x,y])=>[540+x*108,770+y*100]),gr=GR.slice(1).map(([x,y])=>disc(grape,x,y,112,P)),g2=lab(grape,'Vineyards',1186,P);
const vine=t=>{let h='';for(let i=0;i<7;i++){const r=560+((i+t*.55)%7)*150;h+=`<circle cx="540" cy="2560" r="${2560-1300-((i+t*.9)%7)*110}" fill="none" stroke="${i%2?M:P}" stroke-width="44"/>`}rowsV.innerHTML=`<svg width="1080" height="1920" style="clip-path:inset(1330px 0 0 0)">${h}</svg>`};
// ---- 4 trek
const TX=i=>66+i*240,TY=i=>1010-i*165,t1=[...'TREK'].map((c,i)=>word(trek,c,TX(i),TY(i),300,[C,P,D],14)),st=[...'TREK'].map((c,i)=>{const e=el('a',`left:${TX(i)-66*(i==0)}px;top:${TY(i)+270}px;width:${243+66*(i==0)+300*(i==3)}px;height:1900px;background:${P}`);trek.insertBefore(e,t1[0]);return e}),TOP=i=>[TX(i)+92,TY(i)-26];
// ---- 5 river
const mkW=(p,ys,cs)=>ys.map((y,i)=>({w:el('a','left:0;top:0',p),y,c:cs[i],i})),drawW=(W,t,amp=1)=>W.forEach(({w,y,c,i})=>{let d='M-40 2000';for(let x=-40;x<=1120;x+=16)d+=`L${x} ${(y+Math.sin(x*.0095+t*(3.2-i*.4)+i*1.4)*(36-i*4)*amp).toFixed(2)}`;w.innerHTML=`<svg width="1080" height="2000" style="display:block"><path d="${d}L1120 2000Z" fill="${c}"/></svg>`});
const r1=mid(fit(word(river,'गोदावरी',0,560,270,[C,M,D],15),900)),rw=mkW(river,[1010,1150,1290,1430,1570],[M,C,M,C,M]),WV=(x,t)=>Math.sin(t*5.2-(x-60)/190*.95);
// ---- 6 one place, the address
const a1=mid(word(all,'सगळं',0,560,330,[P,M,P],13)),a2=mid(fit(word(all,'एका ठिकाणी',0,940,186,[P,M,P],8),900)),u1=word(all,'Nashik',64,330,250,[P,M,P],11),u2=fit(word(all,'Tourism',64,610,240,[P,M,P],11),930),u3=word(all,'com',184,862,250,[P,M,P],11),E1=[118,1062];
// ---- 7 map
const WAY=(await(await fetch('../data/way.json')).json())[0].slice(1).split('L').map(a=>a.split(' ').map(Number)),len=[0];for(let i=1;i<WAY.length;i++)len.push(len[i-1]+Math.hypot(WAY[i][0]-WAY[i-1][0],WAY[i][1]-WAY[i-1][1]));const LEN=len.at(-1);
const along=p=>{const L=cl(p)*LEN;let i=1;while(i<len.length-1&&len[i]<L)i++;const k=(L-len[i-1])/((len[i]-len[i-1])||1);return[0,1].map(q=>WAY[i-1][q]+(WAY[i][q]-WAY[i-1][q])*k)},smooth=p=>{let x=0,y=0,w=0;for(let i=-12;i<=12;i++){const k=Math.exp(-i*i/60),a=along(p+i*.018);x+=a[0]*k;y+=a[1]*k;w+=k}return[x/w,y/w]};
const mw=mid(fit(word(mapS,'हा घ्या रस्ता!',0,262,170,[C,M,D],10),900)),pinB=el('a','left:0;top:0;width:1080px;height:1920px;transform-origin:540px 845px',mapS),tail=el('a',`left:390px;top:1005px;width:300px;height:300px;background:${O};transform:rotate(45deg)`,pinB),ring=disc(pinB,540,845,810,O);
const lens=el('a','inset:0;overflow:hidden;background:#c9d6a0',mapS),wd=el('a','left:0;top:0;width:0;height:0;transform-origin:0 0;will-change:transform',lens);
for(let r=0;r<4;r++)for(let c=1;c<4;c++){const i=new Image;i.src=IMG+'h'+r+c+'.webp';i.className='a';i.style.cssText=`left:${-1200+c*1250}px;top:${-300+r*750}px;width:1251px;height:751px`;wd.append(i)}
const ds='M'+WAY.map(a=>a.join(' ')).join('L');el('a','left:0;top:0',wd,`<svg width="5000" height="3000" fill="none" stroke-linecap="round" stroke-linejoin="round" style="overflow:visible"><path class="rt" d="${ds}" stroke="${P}" stroke-width="40"/><path class="rt" d="${ds}" stroke="${C}" stroke-width="24"/></svg>`);const rts=[...wd.querySelectorAll('.rt')];rts.forEach(r=>{r.style.strokeDasharray=LEN+' '+LEN});
const band=el('a',`left:0;top:-200px;width:1080px;height:760px;background:${P}`,mapS),b1=mid(fit(word(band,'स्टेशन ते रामकुंड',0,468,150,[C,M,D],8),920)),b1s=lab(band,'Follow the line.',636,M,66),b3=mid(fit(word(band,'Tap a place.',0,500,170,[C,M,D],9),880)),b2=mid(fit(word(band,'आता मराठीतही!',0,468,160,[C,M,D],9),900)),b2s=lab(band,'Temples, ghats, parking, routes',640,M,54);
const PN=[['Ramkund','रामकुंड',2205,800],['Kalaram Temple','काळाराम मंदिर',2585,735],['Naroshankar','नारोशंकर मंदिर',2475,985]],pn=PN.map(([a])=>el('pn','',mapS,`<span>${a}</span>`)),osm=el('a',`left:26px;bottom:20px;font-weight:500;font-size:21px;color:${P};background:#fffc;padding:4px 12px;border-radius:6px`,mapS,'Map data © OpenStreetMap contributors');
// one unbroken camera move: a smooth curve through these places (beat, x, y, zoom, focus height)
const PB=b=>sm((b-20.5)/3.5),CAM=[[16,2395,1165,.76,845],[17.5,2410,1172,.82,845],[18.9,2440,1200,.92,850],[20,2535,1540,1.26,1005],...[20.6,21.2,21.8,22.4,23,23.6].map(b=>{const c=smooth(PB(b));return[b,c[0],c[1],1.3,1010]}),[24.6,2392,905,1.16,935],[26,2398,882,1.13,930],[28.6,2404,872,1.2,930]];
const camAt=b=>{let i=0;while(i<CAM.length-2&&b>CAM[i+1][0])i++;const a=CAM[i],c=CAM[i+1],h=c[0]-a[0],u=cl((b-a[0])/h),sl=(j,k)=>{const A=CAM[Math.max(0,j-1)],Z=CAM[Math.min(CAM.length-1,j+1)];return j==0||j==CAM.length-1?0:(Z[k]-A[k])/(Z[0]-A[0])};return[1,2,3,4].map(k=>{const u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a[k]+(u3-2*u2+u)*h*sl(i,k)+(-2*u3+3*u2)*c[k]+(u3-u2)*h*sl(i+1,k)})};
// ---- 8 days, over a small calendar
const cal=Array.from({length:21},(_,i)=>disc(days,150+(i%7)*130,1385+Math.floor(i/7)*150,96,i<2?P:M)),dw=mid(fit(word(days,'किती दिवस?',0,262,180,[P,M,P],9),900)),NX=[215,540,865],nums=['1','2','3'].map((n,i)=>mid(word(daysT,n,0,505,360,[P,M,P],13),NX[i]-6)),rows=[['','Day 1: The sacred city'],['5:30','Ramkund at dawn'],['8:00','Kalaram Temple'],['10:00','Pandavleni Caves']].map(([a,b],i)=>{const r=el('a',`left:0;top:${(i?962:940)+i*74}px;width:1080px;height:80px;font-weight:700;font-size:${i?54:56}px;letter-spacing:-.02em`,days);if(a)el('a',`left:72px;color:#B87400`,r,a);el('a',`left:${a?270:72}px;white-space:nowrap;color:${P}`,r,b);return r});
// ---- 9 kumbh
const k1=mid(fit(word(kumbh,'2 ऑगस्ट',0,296,200,[C,M,D],11),900)),k2=mid(word(kumbh,'2027',0,488,232,[M,C,D],12));
const spire=(cx,base,w,h)=>{const n=9,W=t=>w/2*(1-.8*Math.pow(t,1.7));let d=`M${cx-w/2} ${base}`;for(let i=0;i<=n;i++){const t=i/n;d+=`L${cx-W(t)} ${base-t*h}`;if(i<n)d+=`L${cx-W((i+.8)/n)-5} ${base-t*h-h/n*.8}`}d+=`L${cx} ${base-h-46}`;for(let i=n;i>=0;i--){const t=i/n;if(i<n)d+=`L${cx+W((i+.8)/n)+5} ${base-t*h-h/n*.8}`;d+=`L${cx+W(t)} ${base-t*h}`}return d+'Z'};
const SP=[[270,150,190],[810,150,190],[540,210,280]].map(([x,w,h])=>el('a',`left:0;top:0;transform-origin:${x}px 1110px`,kumT,`<svg width="1080" height="1112"><path d="${spire(x,1110,w,h)}" fill="${M}"/></svg>`)),FL=[[270,876],[810,876],[540,790]].map(()=>el('a','left:0;top:0',kumT)),steps=el('a','left:0;top:0',kumT,`<svg width="1080" height="1920"><path d="M110 1110H970V1150H1010V1190H1050V1230H1080V1290H0V1230H30V1190H70V1150H110Z" fill="${C}"/></svg>`),ks=lab(kumT,'First Amrut Snan',1168,P,66),kw=mkW(kumT,[1330,1470,1610,1750],[M,C,M,C]);
const flags=t=>[[270,876],[810,876],[540,790]].forEach(([x,y],i)=>{const a=Math.sin(t*7+i)*7,b=Math.sin(t*7+i+1.2)*6;FL[i].innerHTML=`<svg width="1080" height="1112" style="overflow:visible"><path d="M${x} ${y+6}V${y-72}" stroke="${C}" stroke-width="6"/><path d="M${x} ${y-72}Q${x+28} ${y-66+a} ${x+56} ${y-54+b}Q${x+28} ${y-48+a} ${x} ${y-38}Z" fill="${C}"/></svg>`});
// ---- 10 stop
const haz=el('a','left:0;top:1330px;width:1080px;height:150px;overflow:hidden',upd),hz=el('a',`left:-400px;top:0;width:1900px;height:150px;background:repeating-linear-gradient(115deg,${P} 0 90px,${C} 90px 180px)`,haz);
const s1=fit(word(upd,'थांबा',84,290,330,[C,P,D],17),700),sx=84+s1.offsetWidth+30,s2=word(upd,'!',sx,262,340,[P,C,P],17);s2.style.clipPath='inset(-20% -40% 31% -20%)';const SD=[sx+62,541];
const box=el('a',`left:72px;top:690px;width:936px;height:372px;border-radius:44px;background:${P}`,upd),bx=[['✓ Confirmed',M,40,34],['Trimbakeshwar Temple',C,62,104],['closed to devotees',C,62,182],['until 31 January 2027',C,62,260]].map(([t,c,s,y])=>el('a',`left:52px;top:${y}px;white-space:nowrap;font-weight:700;letter-spacing:-.02em;font-size:${s}px;color:${c}`,box,t)),chk=lab(upd,'Check before you go.',1120,P,78);
// ---- 11 end: the owner's logo, untouched; its sun is where the dot rests last but one
const LW=560,LK=LW/1008,LX=260,LY=256,lg=new Image;lg.src='logo.png';lg.className='a';lg.style.cssText=`left:${LX}px;top:${LY}px;width:${LW}px;mix-blend-mode:multiply;transform-origin:50% 100%`;end.append(lg);const LB=[LX+(1049-127)*LK,LY+(520.5-217)*LK],LBd=64*LK;
const v1=mid(fit(word(end,'NashikTourism',0,748,130,[P,M,P],6),950),540),v2=word(end,'com',0,862,262,[P,M,P],13);v2.style.left=540-(v2.offsetWidth-92)/2+'px';const E2=[540-(v2.offsetWidth-92)/2-52,862+209],E2d=78,sub=lab(end,'Plan your Nashik trip',1160,P,72);
// ================= the dot: gravity arcs between landings
const dot=el('a',`left:-100px;top:-100px;width:200px;height:200px;border-radius:50%;background:${O};z-index:9;will-change:transform`),halo=()=>{};
const J=[];let cur=[...QD,68];const snd=(n,b,g=1)=>EV.push([n,b*B,g]);
const sit=(b0,b1)=>J.push({b0,b1,sit:1,x:cur[0],y:cur[1],s:cur[2]}),hop=(b0,b1,x,y,s,H,g=1)=>{J.push({b0,b1,x0:cur[0],y0:cur[1],s0:cur[2],x1:x,y1:y,s1:s,H});cur=[x,y,s];if(g)snd('bounce',b1,g)};
sit(0,3);hop(3,3.5,560,1770,120,40);hop(3.5,4.5,540,905,300,900,0);const X4=[546,560];J.push({b0:4.5,b1:5.5,bowl:1});cur=[540,905,300];snd('pop',4.5,1);
hop(5.5,6.5,GR[0][0],GR[0][1],112,520,.8);sit(6.5,7.5);hop(7.5,8,...TOP(0),120,300);for(let i=1;i<4;i++)hop(8+(i-1)*.5,8+i*.5,...TOP(i),120,130,.85);
hop(9.5,10.5,800,455,170,300,.8);J.push({b0:10.5,b1:11.5,ride:1});cur=[800-330,455,170];hop(11.5,12.5,540,480,170,330,.9);J.push({b0:12.5,b1:14,eat:1});cur=[540,480,330];hop(14,15,...E1,74,430);sit(15,15.5);hop(15.5,16,540,845,300,520,0);
J.push({b0:16,b1:27.5,map:1});const RKx=()=>{const c=camAt(27.5),e=along(1);return[540+(e[0]-c[0])*c[2],c[3]+(e[1]-c[1])*c[2]]};cur=[...RKx(),72];
hop(27.5,28,NX[0],700,330,420);hop(28,28.5,NX[1],700,330,170);hop(28.5,29,NX[2],700,330,170);hop(29,29.5,NX[1],700,350,200);sit(29.5,31.5);hop(31.5,32,540,1180,300,420,.8);J.push({b0:32,b1:35.5,sun:1});cur=[540,900,430];
hop(35.5,36,...SD,92,120);sit(36,39.5);hop(39.5,40,250,1520,150,240);hop(40,41,830,1520,140,520);hop(41,42,400,1520,120,520);hop(42,43,...LB,LBd,760,.9);hop(43,44,...E2,E2d,420);sit(44,51);
const dotAt=(b,t)=>{const j=J.find(j=>b>=j.b0&&b<j.b1)||J.at(-1),ta=(b-j.b0)*B,spr=k=>k*Math.exp(-ta*11)*Math.cos(ta*34);
 if(j.sit){const k=j.b0==0?0:spr(.30),a=j.b1<50?.22*sm((b-j.b1+.28)/.28):0,q=k+a;return{x:j.x,y:j.y+j.s/2*q*.9,sx:j.s*(1+q*.7),sy:j.s*(1-q),r:0}}
 if(j.bowl){const q=spr(.35);return{x:540,y:905+Math.sin(t*9)*2,sx:486*(1-q*.12)*cl(.6+ta*6),sy:138*(1-q),r:Math.sin(t*8)*1.5}}
 if(j.ride){const x=800-330*sm((b-j.b0)/(j.b1-j.b0))*1,q=spr(.28);return{x,y:455+WV(x,t)*42*cl(ta*5)*cl((j.b1-b)*B*7),sx:170*(1+q*.7),sy:170*(1-q),r:0}}
 if(j.eat){const q=spr(.26),g=170+160*sm((b-13.45)/.5)+14*Math.sin(cl((b-13.45)/.55)*Math.PI*5);return{x:540,y:480,sx:g*(1+q*.7),sy:g*(1-q),r:0}}
 if(j.map){const c=camAt(b),e=along(PB(b));if(b<19.95)return{x:540,y:845,sx:b<16.04?300:0,sy:b<16.04?300:0,r:0};const g=72*(1-Math.exp(-(b-19.95)*B*16)*Math.cos((b-19.95)*B*30)),p=b>23.98?30*Math.exp(-(b-24)*B*9)*Math.cos((b-24)*B*26):0;return{x:540+(e[0]-c[0])*c[2],y:c[3]+(e[1]-c[1])*c[2],sx:g+p,sy:g+p,r:0,ring:1}}
 if(j.sun){const u=1-Math.pow(1-cl(ta/1.15),3);return{x:540,y:1180-280*u,sx:300+130*u,sy:300+130*u,r:0}}
 const u=(b-j.b0)/(j.b1-j.b0),T=(j.b1-j.b0)*B,s=j.s0+(j.s1-j.s0)*sm(u),vx=(j.x1-j.x0)/T,vy=((j.y1-j.y0)-4*j.H*(1-2*u))/T,v=Math.hypot(vx,vy),k=Math.min(.13,v/22000)*cl(u*6)*cl((1-u)*8);return{x:j.x0+(j.x1-j.x0)*u,y:j.y0+(j.y1-j.y0)*u-4*j.H*u*(1-u),sx:s*(1+k),sy:s*(1-k*.8),r:Math.atan2(vy,vx)*180/Math.PI,dir:1}};
// ================= everything else, on the same grid
const tl=gsap.timeline({paused:true});gsap.defaults({overwrite:false});
const SC=[misal,grape,trek,river,all,mapS,days,kumbh,upd,end];[...SC,daysT,kumT].forEach(s=>gsap.set(s,{autoAlpha:0}));
const open=(sc,b,g=.55,p)=>{const d=p?{x:p[0],y:p[1]}:dotAt(b-1e-4,b*B);tl.set(sc,{autoAlpha:1},b*B-.001).fromTo(sc,{clipPath:`circle(0px at ${d.x}px ${d.y}px)`},{clipPath:`circle(2350px at ${d.x}px ${d.y}px)`,duration:.46,ease:'power2.out'},b*B);if(g)snd('whoosh',b,g)};
// land: the letters come to rest ON beat b (they set off before it)
const land=(e,b,{y=95,st=.016,d=.44,lead=.17}={})=>{const L=e.L||[e],n=L.length;L.forEach((s,i)=>{const t0=b*B-lead-(n-1-i)*st;tl.fromTo(s,{y,scaleY:.55,rotation:(i%2?7:-7),transformOrigin:'50% 100%'},{y:0,scaleY:1,rotation:0,duration:d,ease:'back.out(1.9)'},t0).fromTo(s,{opacity:0},{opacity:1,duration:.07,ease:'none'},t0)})};
const rise=(e,b,{y=46,d=.42,lead=.14}={})=>tl.fromTo(e,{y},{y:0,duration:d,ease:'back.out(1.5)'},b*B-lead).fromTo(e,{opacity:0},{opacity:1,duration:.1,ease:'none'},b*B-lead);
const away=(e,b,o={})=>tl.to(e.L||e,{y:-70,opacity:0,duration:.2,ease:'power2.in',stagger:.01,...o},b*B-.2);
const nod=(l,b,a=14)=>tl.to(l,{y:'+='+a,duration:.07,ease:'power2.out'},b*B).to(l,{y:'-='+a,duration:.34,ease:'elastic.out(1,.5)'},b*B+.07);
// 1: the words nod as if spoken
[[w1,0,.3],[w2,1.5,.9],[w3,2.5,1]].forEach(([w,b])=>w.L.forEach((s,i)=>{const t=(b+i*.25)*B;tl.to(s,{y:-26,duration:.08,ease:'power2.out'},Math.max(.001,t-.04)).to(s,{y:0,duration:.36,ease:'elastic.out(1,.55)'},t+.05)}));
tl.to(w2.L,{rotation:i=>i%2?9:-9,duration:.3,ease:'sine.inOut'},B*1.9).to(w2.L,{rotation:0,duration:.4,ease:'elastic.out(1,.6)'},B*2.5).to(qm,{rotation:16,duration:B*.45,ease:'power2.inOut',transformOrigin:'45% 85%'},B*2.5).to(qm,{rotation:0,duration:.5,ease:'elastic.out(1.1,.4)'},B*3);nod([w1,w2,w3],3.5,-22);
// 2
open(misal,4);tl.fromTo([table],{y:640},{y:0,duration:.42,ease:'power3.out'},B*4).fromTo(bowlB,{y:900},{y:0,duration:.36,ease:'back.out(1.3)'},B*4+.02).fromTo(pav,{y:900},{y:0,duration:.44,ease:'back.out(1.6)',stagger:.06},B*4+.05);land(m1,4.5);rise(m2,4.75);tl.to(bowlB,{y:22,duration:.06,ease:'power2.out'},B*4.5).to(bowlB,{y:0,duration:.4,ease:'elastic.out(1,.45)'},B*4.5+.06);nod([...pav],5,-34);
// 3
open(grape,6);land(g1,6.5);GR.slice(1).forEach(([x,y],i)=>{const b=6.75+Math.floor(i/4)*.25;tl.fromTo(gr[i],{x:GR[0][0]-x,y:GR[0][1]-y,scale:.3},{x:0,y:0,scale:1,duration:.4,ease:'back.out(1.7)'},b*B-.14+(i%4)*.012)});[6.75,7,7.25].forEach((b,i)=>snd('pop',b,.7+i*.1));rise(g2,7);
// 4
open(trek,8);st.forEach((e,i)=>{const o={duration:.4,ease:'back.out(1.15)'},t0=i?B*(8+i*.5)-.2:B*8;tl.fromTo(i?[e,t1[i]]:e,{y:i?1500:500},{y:0,...o},t0)});tl.fromTo(t1[0].L,{scaleY:.3,transformOrigin:'50% 100%'},{scaleY:1,duration:.3,ease:'back.out(2)'},B*8);t1.forEach((w,i)=>nod(w.L,8+i*.5,18));
// 5
open(river,10);land(r1,10.5);
// 6
open(all,12);land(a1,12.5);land(a2,13);const suck=(e,d)=>e.L.forEach((s,i)=>{const r=s.getBoundingClientRect();tl.to(s,{x:540-(r.left+r.width/2),y:480-(r.top+r.height/2),scale:0,rotation:(i%2?160:-160),duration:.3,ease:'power2.in',transformOrigin:'50% 50%'},B*13.42+i*.012+d)});suck(a2,0);suck(a1,.03);snd('whoosh',13.7,.8);
land(u1,14);land(u2,14.5);land(u3,15);nod([u1,u2],15,-16);
// 7
open(mapS,16,.9);tl.fromTo(pinB,{scale:.37},{scale:1,duration:.55,ease:'back.out(1.8)'},B*16).fromTo(tail,{x:0,y:-300},{x:0,y:0,duration:.5,ease:'back.out(1.6)'},B*16+.05);land(mw,16.5);[17,18].forEach(b=>tl.to(pinB,{scale:1.035,duration:.07,ease:'power2.out'},b*B).to(pinB,{scale:1,duration:.35,ease:'power2.out'},b*B+.07));away(mw,19,{y:-420,opacity:1});
tl.fromTo(band,{y:-600},{y:0,duration:.5,ease:'back.out(1.1)'},B*20-.3);land(b1,20.5);rise(b1s,21);snd('pop',20,1);away(b1,23.9);away(b1s,23.9);land(b3,24.5,{st:.01});away(b3,25.85);land(b2,26,{st:.008,lead:.12});rise(b2s,26.5);
pn.forEach((e,i)=>{const b=24+i*.5;tl.fromTo(e,{scale:0},{scale:1,duration:.4,ease:'back.out(2)',transformOrigin:'50% 118%'},b*B-.13);snd('pop',b,1);const f=(26+i*.25)*B;tl.to(e,{rotationX:90,duration:.09,ease:'power2.in'},f-.09).to(e,{rotationX:0,duration:.4,ease:'back.out(2.4)'},f)});
// 8
open(days,28);tl.set(daysT,{autoAlpha:1},B*28);land(dw,28.25,{lead:.15,st:.006});nums.forEach((n,i)=>{const b=28+i*.5;tl.fromTo(n,{scale:0},{scale:1,duration:.4,ease:'back.out(2)',transformOrigin:'50% 60%'},b*B-(i?.12:.02))});
const inv=(i,b,on)=>tl.set(nums[i],{color:on?C:P,textShadow:on?off(P,D,13):off(M,P,13)},b*B);inv(0,27.99,1);inv(0,28.14,0);inv(1,28.38,1);inv(1,28.64,0);inv(2,28.88,1);inv(2,29.14,0);inv(1,29.38,1);nod(nums[1],29.5,-20);
cal.forEach((c,i)=>tl.fromTo(c,{scale:0},{scale:1,duration:.4,ease:'back.out(2)'},B*(29.5+(i%7+Math.floor(i/7)*2)*.12)));rise(rows[0],30);rise(rows[1],30.25);rise(rows[2],30.5);rise(rows[3],31);[30,30.5,31].forEach(b=>snd('pop',b,.6));tl.to(nums,{scale:0,duration:.2,ease:'back.in(1.5)',stagger:.025},B*31.6-.02);
// 9
open(kumbh,32);tl.set(daysT,{autoAlpha:0},B*32.06).set(kumT,{autoAlpha:1},B*32);tl.fromTo(steps,{y:850},{y:0,duration:.42,ease:'power3.out'},B*32).fromTo(SP,{scaleY:0},{scaleY:1,duration:.5,ease:'back.out(1.3)',stagger:.09},B*32+.2).fromTo(FL,{y:420,opacity:0},{y:0,opacity:1,duration:.5,ease:'back.out(1.3)',stagger:.09},B*32+.22).fromTo(kw.map(w=>w.w),{y:560},{y:0,duration:.55,ease:'power3.out',stagger:.05},B*32);land(k1,32.75);land(k2,33);rise(ks,34);
tl.to([...SP,...FL,steps,ks],{y:900,duration:.26,ease:'power2.in'},B*35.55).to(kw.map(w=>w.w),{y:700,duration:.26,ease:'power2.in'},B*35.55).set(kumT,{autoAlpha:0},B*36.1);
// 10: a slam, then nothing moves, like the music
open(upd,36,.9);tl.fromTo([s1,s2],{scale:1.5},{scale:1,duration:.16,ease:'power3.in',transformOrigin:'50% 60%'},B*36-.1).fromTo([s1,s2],{x:0},{x:12,duration:.04,yoyo:true,repeat:5,ease:'none'},B*36+.06);
tl.fromTo(box,{y:1300},{y:0,duration:.44,ease:'back.out(1.1)'},B*37-.24);rise(bx[0],37);rise(bx[1],37);rise(bx[2],37.5);rise(bx[3],38);rise(chk,38.5);[37,37.5,38].forEach(b=>snd('pop',b,.7));tl.to(hz,{x:360,duration:B*1,ease:'power2.in'},B*39);
// 11
open(end,40);tl.fromTo(lg,{scale:.2,opacity:0},{scale:1,duration:.5,ease:'back.out(1.5)'},B*41-.2).fromTo(lg,{opacity:0},{opacity:1,duration:.08},B*41-.2);nod(lg,41,10);land(v1,42,{y:70,st:.012});land(v2,42.5,{y:110});rise(sub,43.5);tl.to([v1,v2],{y:10,duration:.06,ease:'power2.out'},B*44).to([v1,v2],{y:0,duration:.22,ease:'power2.out'},B*44+.06);tl.to({},{duration:.1},30);
// scenes and their time, for the slow drift and the pulse on every beat
const LIFE=new Map([[q,[0,4]],[misal,[4,6]],[grape,[6,8]],[trek,[8,10]],[river,[10,12]],[all,[12,16]],[mapS,[16,20]],[band,[20,28]],[days,[28,32]],[daysT,[28,32]],[kumbh,[32,36]],[upd,[36,40]],[end,[40,44]]]);
window.seek=n=>{const t=Math.min(29.99,n/30),b=t/B;tl.seek(t,false);
 const beat=Math.exp(-((b+1e-6)%1)*B/.085)*(b<44&&!(b>36.02&&b<38.98)?1:0);
 for(const w of WORDS){const l=LIFE.get(w.parentNode);if(!l)continue;const u=cl((b-l[0])/(l[1]-l[0]));const still=w.parentNode==upd;w.style.scale=still?1:(1+(w.parentNode==end?0:.035*u)+.022*beat).toFixed(5);w.style.transformOrigin='50% 60%'}
 const d=dotAt(b,t);dot.style.transform=`translate(${d.x.toFixed(2)}px,${d.y.toFixed(2)}px) rotate(${(d.r||0).toFixed(2)}deg) scale(${(d.sx/200).toFixed(5)},${(d.sy/200).toFixed(5)}) rotate(${(-(d.dir?d.r:0)).toFixed(2)}deg)`;dot.style.boxShadow=d.ring?`0 0 0 26px ${C}`:'none';dot.style.visibility=d.sx<1?'hidden':'visible';
 if(b>4&&b<6.8){const h=.35+.95*Math.exp(-((b-4.5+8)%.5)*B/.16)*cl((b-4.5)*20);m1.L.forEach((s,i)=>{s.style.translate=`${(Math.sin(t*61+i*2.1)*6*h).toFixed(2)}px ${(Math.cos(t*77+i*1.7)*8*h).toFixed(2)}px`;s.style.rotate=(Math.sin(t*53+i)*2.8*h).toFixed(2)+'deg'});const ta=(b-4.5)*B;drops.forEach((e,i)=>{const vx=[-520,-330,-140,60,230,390,560][i],vy=[-820,-1180,-1010,-1330,-1080,-1220,-760][i];e.style.visibility=ta>0&&ta<.9?'visible':'hidden';e.style.transform=`translate(${540+vx*ta}px,${890+vy*ta+2600*ta*ta/2}px)`})}
 if(b>6&&b<8.8){vine(t*1.1);g1.L.forEach((s,i)=>s.style.rotate=(Math.sin(t*6.5+i*2)*3).toFixed(2)+'deg')}
 if(b>10&&b<12.8){r1.L.forEach((s,i)=>{const x=60+(i+.5)*225;s.style.translate=`0 ${(WV(x,t)*42).toFixed(2)}px`;s.style.rotate=(Math.cos(t*5.2-(x-60)/190*.95)*-6).toFixed(2)+'deg'});drawW(rw,t)}
 if(b>32&&b<36.3){drawW(kw,t);flags(t)}
 if(b>15.9&&b<28.9){const[x,y,s,fy]=camAt(b),r=b<19?cl((b-16.08)/.7)<1?375*(1+.12*Math.sin(cl((b-16.08)/.7)*Math.PI)*1)*(1-Math.pow(1-cl((b-16.08)/.7),3)):375:375+1900*Math.pow(cl((b-19)/1),2.2)*1.02;const ps=b<19?gsap.getProperty(pinB,'scale'):1;wd.style.transform=`matrix(${s},0,0,${s},${540-x*s},${fy-y*s})`;lens.style.clipPath=`circle(${(b<19?r*(b>16.7?ps:1):r).toFixed(2)}px at 540px 845px)`;pinB.style.visibility=b>19.2?'hidden':'visible';
  rts.forEach(e=>{e.style.strokeDashoffset=LEN*(1-Math.max(.0001,PB(b)));e.style.visibility=b>20.5?'visible':'hidden'});pn.forEach((e,i)=>{const X=540+(PN[i][2]-x)*s,Y=fy+(PN[i][3]-y)*s;e.style.visibility=b>23.7?'visible':'hidden';const T=PN[i][b>=26+i*.25?1:0];if(e.firstChild.textContent!=T)e.firstChild.textContent=T;e.style.left=(X-e.offsetWidth/2).toFixed(2)+'px';e.style.top=(Y-e.offsetHeight-22).toFixed(2)+'px'})}
 const hb=b<43;lg.style.webkitMaskImage=hb?`radial-gradient(circle ${LBd/2+1.5}px at ${LB[0]-LX}px ${LB[1]-LY}px,transparent 98%,#000)`:'none'};
await Promise.all([...document.images].map(i=>i.decode()));seek(0);window.EV=EV;window.BEAT=B;window.READY=1})().catch(e=>{window.READY=-1;window.ERR=e.stack});
