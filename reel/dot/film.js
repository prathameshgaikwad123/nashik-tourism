// "The Dot", 30 s. The dot of "कुठे?" travels through Nashik and lands as the dot of ".com".
// One paused GSAP timeline at 96 BPM; seek(frame) draws any frame. EV collects every sound cue, so the mix follows the picture.
const S=document.getElementById('stage'),P='#2D1B69',D='#1A0F40',M='#F2A71B',O='#E8621A',C='#FCFAF7',B=60/96,EV=[];
const el=(c,css,p=S,h='')=>{const e=document.createElement('div');e.className=c;e.style.cssText=css;e.innerHTML=h;p.append(e);return e};
const off=(b,c,d)=>{const l=[];for(let i=2;i<=d;i+=2)l.push(`${i}px ${i}px 0 ${b}`);for(let i=d+2;i<=2*d;i+=2)l.push(`${i}px ${i}px 0 ${c}`);return l.join(',')};
const seg=new Intl.Segmenter('mr',{granularity:'grapheme'});
const word=(p,t,x,y,s,[a,b,c],d=Math.round(s*.055))=>{const dv=/[\u0900-\u097f]/.test(t),e=el('k'+(dv?' dv':''),`left:${x}px;top:${y}px;font-size:${s}px;color:${a};text-shadow:${off(b,c,d)}`,p,[...seg.segment(t)].map(g=>`<span>${g.segment==' '?'&nbsp;':g.segment}</span>`).join(''));e.L=[...e.children];return e};
const fit=(e,w)=>{const k=w/(e.offsetWidth*1.03);if(k<1)e.style.fontSize=parseFloat(e.style.fontSize)*k+'px';return e},mid=(e,cx=535)=>{e.style.left=cx-e.offsetWidth/2+'px';return e};
const scene=bg=>el('sc',`background:${bg}`),top_=()=>el('sc top',''),lab=(p,t,y,c,s=64)=>el('lb',`top:${y}px;color:${c};font-size:${s}px`,p,t);
const IMG='../../nashiktourism/kumbh-mela-2027/map/img/';
(async()=>{await Promise.all(['900 90px Poppins','700 60px Poppins'].map(f=>document.fonts.load(f,'कुठे Nashik?')));await document.fonts.ready;
const q=scene(M),misal=scene(P),grape=scene(C),trek=scene(M),river=scene(P),all=scene(C),mapS=scene(P),days=scene(C),kumbh=scene(P),upd=scene(M),end=scene(C),daysT=top_(),kumT=top_();
// ---- 1 the question
const w1=mid(word(q,'रविवारी',0,256,160,[C,P,D])),w2=mid(word(q,'कुठे',0,508,376,[P,C,P],18)),w3=word(q,'जायचं',96,1040,232,[C,P,D]),qx=96+w3.offsetWidth+10,qm=word(q,'?',qx,985,300,[P,C,P],16);qm.style.clipPath='inset(-20% -40% 31.5% -20%)';const qd=[qx+86,1231];
// ---- 2 misal
const m1=mid(fit(word(misal,'झणझणीत',0,430,262,[C,M,D],14),880)),bowl=el('a',`left:270px;top:860px;width:540px;height:270px;border-radius:0 0 270px 270px;background:${C}`,misal),pav=[0,1].map(i=>el('a',`left:${i?850:60}px;top:1000px;width:170px;height:130px;border-radius:85px 85px 26px 26px;background:${M}`,misal));lab(misal,'Misal',1165,M);
// ---- 3 grapes
const g1=mid(word(grape,'द्राक्षं',0,268,360,[P,M,P],14)),GR=[[0,0],[-1,0],[1,0],[-.5,.87],[.5,.87],[-1.5,.87],[1.5,.87],[-1,1.74],[0,1.74],[1,1.74],[-.5,2.6],[.5,2.6],[0,3.45]].map(([x,y])=>[540+x*112,800+y*102]),gr=GR.slice(1).map(([x,y])=>el('a',`left:${x-58}px;top:${y-58}px;width:116px;height:116px;border-radius:50%;background:${P}`,grape));lab(grape,'Vineyards',1218,P);
// ---- 4 trek
const TX=i=>66+i*240,TY=i=>1010-i*165,t1=[...'TREK'].map((c,i)=>{el('a',`left:${TX(i)-66*(i==0)}px;top:${TY(i)+270}px;width:${243+66*(i==0)+300*(i==3)}px;height:1900px;background:${P}`,trek);return word(trek,c,TX(i),TY(i),300,[C,P,D],14)});
// ---- 5 river
const mkWaves=(p,ys,cs)=>ys.map(()=>el('a','left:0;top:0',p)).map((w,i)=>({w,y:ys[i],c:cs[i],i})),drawW=(W,t)=>W.forEach(({w,y,c,i})=>{let d='M-40 1920';for(let x=-40;x<=1120;x+=20)d+=`L${x} ${(y+Math.sin(x*.0095+t*(3.2-i*.5)+i*1.4)*(34-i*4)).toFixed(1)}`;w.innerHTML=`<svg width="1080" height="1920" style="display:block"><path d="${d}L1120 1920Z" fill="${c}"/></svg>`});
const r1=mid(fit(word(river,'गोदावरी',0,560,270,[C,M,D],15),900)),rw=mkWaves(river,[1010,1160,1310],[M,C,M]);
// ---- 6 one place
const a1=mid(word(all,'सगळं',0,560,330,[P,M,P],13)),a2=mid(fit(word(all,'एका ठिकाणी',0,940,186,[P,M,P],8),900));
const u1=word(all,'Nashik',64,330,250,[P,M,P],11),u2=fit(word(all,'Tourism',64,610,240,[P,M,P],11),930),u3=word(all,'com',184,862,250,[P,M,P],11);const e1=[118,1062];
// ---- 7 the map: colour lives inside the dot, then fills the screen
const WAY=(await(await fetch('../data/way.json')).json())[0].slice(1).split('L').map(a=>a.split(' ').map(Number));
const len=[0];for(let i=1;i<WAY.length;i++)len.push(len[i-1]+Math.hypot(WAY[i][0]-WAY[i-1][0],WAY[i][1]-WAY[i-1][1]));const LEN=len.at(-1);
const along=p=>{const L=Math.max(0,Math.min(1,p))*LEN;let i=1;while(i<len.length-1&&len[i]<L)i++;const k=(L-len[i-1])/((len[i]-len[i-1])||1);return[0,1].map(q=>WAY[i-1][q]+(WAY[i][q]-WAY[i-1][q])*k)};
const mw=mid(fit(word(mapS,'हा घ्या रस्ता!',0,262,170,[C,M,D],10),900)),tail=el('a',`left:390px;top:1005px;width:300px;height:300px;background:${O}`,mapS),ring=el('a',`left:135px;top:440px;width:810px;height:810px;border-radius:50%;background:${O}`,mapS);
const lens=el('a','inset:0;overflow:hidden;background:#c9d6a0',mapS),wd=el('a','left:0;top:0;width:0;height:0;transform-origin:0 0',lens);
for(let r=0;r<4;r++)for(let c=1;c<4;c++){const i=new Image;i.src=IMG+'h'+r+c+'.webp';i.className='a';i.style.cssText=`left:${-1200+c*1250}px;top:${-300+r*750}px;width:1251px;height:751px`;wd.append(i)}
const dstr='M'+WAY.map(a=>a.join(' ')).join('L');wd.append(el('a','left:0;top:0',wd,`<svg width="5000" height="3000" fill="none" stroke-linecap="round" stroke-linejoin="round" style="overflow:visible"><path class="rt" d="${dstr}" stroke="${P}" stroke-width="40"/><path class="rt" d="${dstr}" stroke="${C}" stroke-width="24"/></svg>`));const rts=[...wd.querySelectorAll('.rt')];rts.forEach(r=>{r.style.strokeDasharray=LEN+' '+LEN});
const cam={x:2400,y:1170,s:.86,fy:845,r:0,p:0,f:0};
const band=el('a',`left:0;top:0;width:1080px;height:560px;background:${P}`,mapS),b1=mid(fit(word(band,'स्टेशन ते रामकुंड',0,268,150,[C,M,D],8),920)),b1s=lab(band,'Follow the line.',436,M,66),b2=mid(fit(word(band,'आता मराठीतही!',0,268,160,[C,M,D],9),900)),b2s=lab(band,'Temples, ghats, parking, routes',440,M,54);
const PN=[['Ramkund','रामकुंड',2205,800],['Kalaram Temple','काळाराम मंदिर',2585,735],['Naroshankar','नारोशंकर मंदिर',2475,985]],pn=PN.map(([a])=>{const e=el('pn','',mapS,`<span>${a}</span>`);return e});
const osm=el('a',`left:26px;bottom:20px;font-weight:500;font-size:21px;color:${P};background:#fffc;padding:4px 12px;border-radius:6px`,mapS,'Map data © OpenStreetMap contributors');
// ---- 8 days
const dw=mid(fit(word(days,'किती दिवस?',0,262,180,[P,M,P],9),900)),NX=[215,540,865],nums=['1','2','3'].map((n,i)=>mid(word(daysT,n,0,505,360,[P,M,P],13),NX[i]-6)),rows=[['','Day 1: The sacred city'],['5:30','Ramkund at dawn'],['8:00','Kalaram Temple'],['10:00','Pandavleni Caves']].map(([a,b],i)=>{const r=el('a',`left:0;top:${(i?972:950)+i*74}px;width:1080px;height:80px;font-weight:700;font-size:${i?54:56}px;letter-spacing:-.02em`,days);if(a)el('a',`left:72px;color:#B87400`,r,a);el('a',`left:${a?270:72}px;white-space:nowrap;color:${P}`,r,b);return r});
// ---- 9 kumbh: the dot is the sun behind the ghat
const k1=mid(fit(word(kumbh,'2 ऑगस्ट',0,296,200,[C,M,D],11),900)),k2=mid(word(kumbh,'2027',0,488,232,[M,C,D],12));
const spire=(cx,base,w,h)=>{let d=`M${cx-w/2} ${base}`;const n=9;for(let i=0;i<=n;i++){const t=i/n,x=w/2*(1-.8*Math.pow(t,1.7));d+=`L${cx-x} ${base-t*h}`;if(i<n)d+=`L${cx-w/2*(1-.8*Math.pow((i+.8)/n,1.7))-5} ${base-t*h-h/n*.8}`}d+=`L${cx} ${base-h-46}`;for(let i=n;i>=0;i--){const t=i/n,x=w/2*(1-.8*Math.pow(t,1.7));if(i<n)d+=`L${cx+w/2*(1-.8*Math.pow((i+.8)/n,1.7))+5} ${base-t*h-h/n*.8}`;d+=`L${cx+x} ${base-t*h}`}return d+'Z'};
const flag=(x,y)=>`<path d="M${x} ${y}V${y-70}" stroke="${C}" stroke-width="6"/><path d="M${x} ${y-70}L${x+52} ${y-54}L${x} ${y-38}Z" fill="${C}"/>`;
const temples=el('a','left:0;top:0',kumT,`<svg width="1080" height="1920"><path d="${spire(270,1110,150,190)}" fill="${M}"/><path d="${spire(810,1110,150,190)}" fill="${M}"/><path d="${spire(540,1110,210,280)}" fill="${M}"/>${flag(540,790)}${flag(270,876)}${flag(810,876)}<path d="M110 1110H970V1150H1010V1190H1050V1230H1080V1290H0V1230H30V1190H70V1150H110Z" fill="${C}"/></svg>`),ks=lab(kumT,'First Amrut Snan',1168,P,66),kw=mkWaves(kumT,[1330,1470,1620],[M,C,M]);
// ---- 10 stop: the dot is the dot of the exclamation mark
const s1=fit(word(upd,'थांबा',84,290,330,[C,P,D],17),700),sx=84+s1.offsetWidth+30,s2=word(upd,'!',sx,262,340,[P,C,P],17);s2.style.clipPath='inset(-20% -40% 31% -20%)';const sd=[sx+62,262+279];
const box=el('a',`left:72px;top:690px;width:936px;height:372px;border-radius:44px;background:${P}`,upd),bx=[['✓ Confirmed',M,40,34],['Trimbakeshwar Temple',C,62,104],['closed to devotees',C,62,182],['until 31 January 2027',C,62,260]].map(([t,c,s,y])=>el('a',`left:52px;top:${y}px;white-space:nowrap;font-weight:700;letter-spacing:-.02em;font-size:${s}px;color:${c}`,box,t)),chk=lab(upd,'Check before you go.',1110,P,76);
// ---- 11 end
const lg=new Image;lg.src='../../nashiktourism/logo-nav-320.webp';lg.className='a';lg.style.cssText='left:64px;top:262px;width:300px';end.append(lg);
const v1=word(end,'Nashik',64,540,216,[P,M,P],10),v2=word(end,'Tourism',64,752,216,[P,M,P],10),v3=word(end,'com',172,964,216,[P,M,P],10),sub=el('a',`left:66px;top:1194px;font-weight:700;font-size:60px;letter-spacing:-.02em;color:${P}`,end,'Plan your Nashik trip');const e2=[112,1137];
fit(v2,930);
// ================= timeline
const dot=el('a',`left:-100px;top:-100px;width:200px;height:200px;border-radius:50%;background:${O};z-index:9`);
const tl=gsap.timeline({paused:true});let cur={x:qd[0],y:qd[1],s:68};gsap.set(dot,{x:cur.x,y:cur.y,scaleX:.34,scaleY:.34});
const snd=(n,b,g=1)=>EV.push([n,b*B,g]);
// hop: leaves the last place and lands exactly on beat b
const hop=(x,y,s,b,{d=.5,h=200,k=.62,q=.28,g=1,s0='bounce'}={})=>{const T=b*B,t0=T-d,ap=Math.min(cur.y,y)-h;tl.to(dot,{x,duration:d,ease:'none'},t0).to(dot,{y:ap,duration:d*.45,ease:'power2.out'},t0).to(dot,{y,duration:d*.55,ease:'power2.in'},t0+d*.45).to(dot,{scaleX:s/200,scaleY:s/200,duration:d-.01,ease:'power1.inOut'},t0);
 if(k)tl.to(dot,{scaleX:s/200*1.3,scaleY:s/200*k,duration:.05,ease:'power2.out'},T).to(dot,{scaleX:s/200,scaleY:s/200,duration:q,ease:'elastic.out(1,.5)'},T+.05);cur={x,y,s};if(s0)snd(s0,b,g)};
const SC=[misal,grape,trek,river,all,mapS,days,kumbh,upd,end];SC.forEach(s=>gsap.set(s,{autoAlpha:0}));[daysT,kumT].forEach(s=>gsap.set(s,{autoAlpha:0}));
const open=(sc,x,y,b)=>{tl.set(sc,{autoAlpha:1},b*B).fromTo(sc,{clipPath:`circle(0px at ${x}px ${y}px)`},{clipPath:`circle(2300px at ${x}px ${y}px)`,duration:.4,ease:'power2.in'},b*B);snd('whoosh',b,.55)};
const pop=(e,b,o={})=>tl.fromTo(e.L||e,{scaleY:.02,transformOrigin:'50% 100%'},{scaleY:1,duration:.42,ease:'back.out(2.2)',stagger:.035,...o},b*B).fromTo(e.L||e,{opacity:0},{opacity:1,duration:.01,stagger:o.stagger??.035},b*B);
const up=(e,b,o={})=>tl.fromTo(e,{y:50,autoAlpha:0},{y:0,autoAlpha:1,duration:.34,ease:'back.out(1.8)',...o},b*B);
const nod=(l,b,a=14)=>tl.to(l,{y:'+='+a,duration:.07,yoyo:true,repeat:1,ease:'power2.out'},b*B);
// 1
tl.fromTo(w2,{scale:1.12,rotation:-5},{scale:1,rotation:0,duration:.5,ease:'back.out(2)'},0).fromTo([w1,w3,qm],{y:i=>[-14,14,14][i]},{y:0,duration:.45,ease:'back.out(2)',stagger:.05},0)
 .to(w2.L,{rotation:i=>[-13,13][i%2],y:i=>[-24,14][i%2],duration:.156,yoyo:true,repeat:3,ease:'sine.inOut'},B).to(qm,{rotation:14,duration:.13,yoyo:true,repeat:3,ease:'sine.inOut',transformOrigin:'50% 80%'},B*1.4);
hop(560,1770,120,3,{d:.42,h:30});nod([w1,w2,w3,qm],3,-26);hop(540,900,300,4,{d:.55,h:300,k:0});open(misal,540,900,4);
// 2
pop(m1,4.15);tl.fromTo(bowl,{y:900},{y:0,duration:.4,ease:'back.out(1.6)'},B*4.15).fromTo(pav,{y:900},{y:0,duration:.4,ease:'back.out(1.6)',stagger:.07},B*4.3).to(dot,{scaleX:2.42,scaleY:.7,y:860,duration:.22,ease:'back.out(2)'},B*4.35);snd('pop',4.5,.8);cur={x:540,y:860,s:300};
hop(540,800,116,6,{d:.42,h:360,k:0});open(grape,540,800,6);
// 3
pop(g1,6.1);tl.fromTo(gr,{x:i=>GR[0][0]-GR[i+1][0],y:i=>GR[0][1]-GR[i+1][1],scale:.6},{x:0,y:0,scale:1,duration:.45,ease:'back.out(1.9)',stagger:.018},B*6.1);[6.5,6.75,7].forEach((b,i)=>snd('pop',b,.75-.1*i));
hop(TX(0)+92,TY(0)-24,120,8,{d:.42,h:420,q:.1});open(trek,TX(0)+92,TY(0)-24,8);
// 4
t1.forEach((w,i)=>pop(w,8+i*.1));[1,2,3].forEach(i=>{hop(TX(i)+92,TY(i)-24,120,8+i*.5,{d:.24,h:110,q:.02,g:.9});nod(t1[i],8+i*.5)});
hop(800,440,170,10,{d:.28,h:150,k:0});open(river,800,440,10);
// 5
pop(r1,10.1);hop(540,480,170,12,{d:.38,h:220,k:.7,q:.3});open(all,540,480,12);
// 6
pop(a1,12.05);pop(a2,12.45);tl.to([a1,a2],{y:i=>[-80,-480][i],scale:0,duration:.26,ease:'power3.in',stagger:.03,transformOrigin:'50% 0%'},B*13.3).to(dot,{scaleX:1.6,scaleY:1.6,duration:.2,ease:'power2.in'},B*13.42);snd('whoosh',13.75,.7);cur={x:540,y:480,s:320};
pop(u1,13.75);pop(u2,14);pop(u3,14.25);hop(e1[0],e1[1],74,14.5,{d:.42,h:260,k:.5});nod([u1,u2,u3],14.5,-14);
// 7 the drop: the dot becomes the pin and the window
hop(540,845,300,16,{d:.5,h:520,k:0,s0:'bounce'});open(mapS,540,845,16);gsap.set([b1,b1s,b2,b2s],{autoAlpha:0});gsap.set(band,{y:-620});gsap.set(pn,{autoAlpha:0});gsap.set(osm,{autoAlpha:0});
tl.fromTo(ring,{scale:.37},{scale:1,duration:.45,ease:'back.out(1.7)'},B*16.1).fromTo(tail,{rotation:45,y:-330,scale:.5},{rotation:45,y:0,scale:1,duration:.45,ease:'back.out(1.7)'},B*16.15).to(dot,{autoAlpha:0,duration:.01},B*16.12).fromTo(cam,{r:0},{r:375,duration:.45,ease:'back.out(1.5)'},B*16.3);pop(mw,16.3);snd('pop',16.5,1);tl.to(osm,{autoAlpha:1,duration:.1},B*16.8);
tl.to(cam,{x:2440,y:1190,s:.95,duration:B*2.4,ease:'sine.inOut'},B*16.5).to([ring,tail],{scale:1.05,duration:.12,yoyo:true,repeat:1},B*18);
tl.to(mw,{y:-700,duration:.32,ease:'back.in(1.4)'},B*18.9).to(cam,{r:2200,duration:.5,ease:'power2.in'},B*19.15);snd('whoosh',19.7,.9);
const st=along(0);tl.to(cam,{x:2470,y:1560,s:1.3,fy:1010,duration:B*1.3,ease:'power2.inOut'},B*19);tl.to(cam,{f:1,duration:.01},B*20.2);
tl.to(band,{y:0,duration:.4,ease:'back.out(1.3)'},B*19.8);tl.set(b1,{autoAlpha:1},B*20);pop(b1,20.05);up(b1s,20.7);
tl.set(dot,{autoAlpha:1,scaleX:.02,scaleY:.02,boxShadow:`0 0 0 30px ${C}`},B*19.95).to(dot,{scaleX:.36,scaleY:.36,duration:.3,ease:'back.out(3)'},B*20);snd('pop',20,1);
tl.to(cam,{p:1,duration:B*3.4,ease:'power1.inOut'},B*20.4);
tl.to(dot,{scaleX:.62,scaleY:.62,duration:.1,yoyo:true,repeat:1,ease:'power2.out'},B*23.8);snd('bounce',23.8,.9);
tl.to([b1,b1s],{y:-60,autoAlpha:0,duration:.16,ease:'power2.in'},B*23.9);tl.to(cam,{f:2,duration:B*.9,ease:'power2.inOut'},B*23.9);tl.set(b2,{autoAlpha:0},0);
pn.forEach((e,i)=>{const b=24.5+i*.5;tl.fromTo(e,{scale:0,autoAlpha:0},{scale:1,autoAlpha:1,duration:.34,ease:'back.out(2.4)',transformOrigin:'50% 120%'},b*B);snd('pop',b,.9)});
const b3=mid(fit(word(band,'Tap a place.',0,290,170,[C,M,D],9),880));gsap.set(b3,{autoAlpha:0});tl.set(b3,{autoAlpha:1},B*24.1);pop(b3,24.1,{stagger:.015});
tl.to(b3,{y:-60,autoAlpha:0,duration:.13},B*25.75).set(b2,{autoAlpha:1},B*25.95);pop(b2,26,{stagger:.03});up(b2s,26.3);
pn.forEach((e,i)=>{const b=26+i*.12;tl.to(e,{scaleY:.02,duration:.09,ease:'power2.in'},b*B).to(e,{scaleY:1,duration:.3,ease:'back.out(2.5)'},b*B+.1)});snd('whoosh',26.2,.5);
// 8
const RK=()=>[0,0];tl.set(dot,{boxShadow:'0 0 0 0px '+C},B*27.38);const hopFrom=(x,y,s,b,d,h)=>{cur=HP;hop(x,y,s,b,{d,h,q:.1})};
const HP={x:0,y:0,s:72};{const[a,c]=along(1);HP.x=540+(a-2400)*1.12;HP.y=930+(c-880)*1.12}tl.set(dot,{x:HP.x,y:HP.y},B*27.3).set(cam,{f:3},B*27.3);
hopFrom(NX[0],700,330,28,.36,320);open(days,NX[0],700,28);tl.set(daysT,{autoAlpha:1},B*28.1);pop(dw,28.15);nums.forEach((n,i)=>pop(n,28.1+i*.12));
const inv=(i,b,on)=>tl.set(nums[i],{color:on?C:P,textShadow:on?off(P,D,13):off(M,P,13)},b*B);
inv(0,28.05,1);inv(0,28.7,0);hop(NX[1],700,330,29,{d:.26,h:150,q:.05});inv(1,28.95,1);inv(1,29.2,0);hop(NX[2],700,330,29.5,{d:.24,h:150,q:.05});inv(2,29.45,1);inv(2,29.7,0);hop(NX[1],700,350,30,{d:.24,h:190,q:.28});inv(1,29.95,1);nod(nums[1],30,-18);
rows.forEach((r,i)=>{up(r,30.1+i*.25);snd('pop',30.25+i*.25,.45)});
// 9
tl.set(daysT,{autoAlpha:0},B*32.05);tl.to(nums,{scale:0,duration:.16,ease:'back.in(1.6)',stagger:.03,transformOrigin:'50% 60%'},B*31.45);hop(540,1180,300,32,{d:.4,h:260,k:0});open(kumbh,540,1180,32);tl.set(kumT,{autoAlpha:1},B*32.02).fromTo(kumT,{clipPath:'circle(0px at 540px 1180px)'},{clipPath:'circle(2300px at 540px 1180px)',duration:.4,ease:'power2.in'},B*32);
tl.fromTo(temples,{y:700},{y:0,duration:.5,ease:'back.out(1.3)'},B*32.1).fromTo(kw.map(w=>w.w),{y:500},{y:0,duration:.5,ease:'power3.out',stagger:.05},B*32.1).to(dot,{y:900,scaleX:2.15,scaleY:2.15,duration:.9,ease:'power3.out'},B*32.3);pop(k1,32.5);pop(k2,33);up(ks,33.5);snd('bell',32.5,.5);snd('pop',33,.8);cur={x:540,y:900,s:430};
// 10
tl.to(kumT,{clipPath:'circle(2300px at 540px 1180px)',duration:.01},B*33).set(kumT,{autoAlpha:0},B*36.04);tl.to(temples,{y:900,duration:.3,ease:'power2.in'},B*35.5).to(kw.map(w=>w.w),{y:900,duration:.3,ease:'power2.in'},B*35.5).to(ks,{autoAlpha:0,duration:.1},B*35.5);
hop(sd[0],sd[1],92,36,{d:.36,h:130,k:.55,q:.25});open(upd,sd[0],sd[1],36);
tl.fromTo([s1,s2],{scale:1.7,rotation:-6,autoAlpha:0},{scale:1,rotation:0,autoAlpha:1,duration:.2,ease:'power4.in',transformOrigin:'50% 50%'},B*36.05).fromTo([s1,s2],{x:0},{x:14,duration:.045,yoyo:true,repeat:5,ease:'none'},B*36.05+.2);
tl.fromTo(box,{y:700,rotation:4},{y:0,rotation:0,duration:.42,ease:'back.out(1.4)'},B*36.7);bx.forEach((e,i)=>up(e,37+i*.18));up(chk,38);snd('pop',37,.8);snd('pop',38,.7);tl.to(dot,{scaleX:.53,scaleY:.53,duration:.12,yoyo:true,repeat:1},B*38).to(dot,{scaleX:.53,scaleY:.53,duration:.12,yoyo:true,repeat:1},B*39);
// 11 down the words like steps, and home
hop(250,1500,150,40,{d:.42,h:200,k:0});open(end,250,1500,40);pop(v1,40.35);pop(v2,40.75);pop(v3,41.2);tl.fromTo(lg,{scale:0,autoAlpha:0},{scale:1,autoAlpha:1,duration:.4,ease:'back.out(1.7)',transformOrigin:'0% 100%'},B*41.3);
hop(840,512,110,41.5,{d:.6,h:90,q:.2});nod(v1,41.5);hop(480,1500,110,42.25,{d:.44,h:120,q:.1,g:.8});up(sub,41.9);hop(e2[0],e2[1],64,43,{d:.42,h:560,k:.6,q:.06});tl.to([v1,v2,v3],{y:'-=10',duration:.045,yoyo:true,repeat:1,ease:'power2.out'},43*B);snd('bell',43,1);
tl.to({},{duration:1},30);
const smooth=p=>{let x=0,y=0;const n=15;for(let i=0;i<n;i++){const a=along(p+(i-(n-1)/2)*.03);x+=a[0];y+=a[1]}return[x/n,y/n]};
window.seek=n=>{const t=n/30;tl.seek(t,false);const b=t/B;
 const h=Math.max(0,Math.min(1,(t-B*4.6)*4));if(b>4&&b<6.6)m1.L.forEach((s,i)=>{s.style.translate=`${Math.sin(n*2.9+i*2.1)*7*h}px ${Math.cos(n*3.7+i*1.7)*9*h}px`;s.style.rotate=Math.sin(n*2.3+i)*3.2*h+'deg'});
 if(b>6&&b<8.6)g1.L.forEach((s,i)=>s.style.rotate=Math.sin(t*9+i*2)*4+'deg');
 let tr='0 0';if(b>10&&b<12.6){r1.L.forEach((s,i)=>{s.style.translate=`0 ${Math.sin(t*6-i*.95)*46}px`;s.style.rotate=Math.cos(t*6-i*.95)*7+'deg'});drawW(rw,t);if(b<11.39){const f=Math.min(1,(b-10)*3);tr=`${-(b-10)*150}px ${Math.sin(t*6-(740-(b-10)*150)/190*.95)*40*f}px`}else{const k=Math.max(0,1-(b-11.39)/.5);tr=`${-1.39*150*k}px ${Math.sin(11.39*B*6-(740-1.39*150)/190*.95)*40*k}px`}}
 if(b>31.9&&b<36.6)drawW(kw,t);
 // camera of the map
 if(b>15.9&&b<28.8){let x=cam.x,y=cam.y,s=cam.s,fy=cam.fy;const f=cam.f;if(b>=20.2){const c=smooth(cam.p),k=Math.min(1,(b-20.2)/.8),e=k*k*(3-2*k);x=x+(c[0]-x)*e;y=y+(c[1]-y)*e;if(f>1){const w=Math.min(1,f-1);x+=(2400-x)*w;y+=(880-y)*w;s+=(1.12-s)*w;fy+=(930-fy)*w}}
  wd.style.transform=`matrix(${s},0,0,${s},${540-x*s},${fy-y*s})`;lens.style.clipPath=`circle(${cam.r}px at 540px 845px)`;rts.forEach(r=>{r.style.strokeDashoffset=LEN*(1-Math.max(.0001,cam.p));r.style.visibility=cam.p>0?'visible':'hidden'});
  const pr=(a,c)=>[540+(a-x)*s,fy+(c-y)*s];if(b>=19.9&&b<27.3){const d=pr(...along(cam.p));gsap.set(dot,{x:d[0],y:d[1]})}
  pn.forEach((e,i)=>{const q=pr(PN[i][2],PN[i][3]);e.firstChild.textContent=PN[i][b>=26.12+i*.12?1:0];e.style.left=q[0]-e.offsetWidth/2+'px';e.style.top=q[1]-e.offsetHeight-22+'px'})}
 dot.style.translate=tr};
await Promise.all([...document.images].map(i=>i.decode()));seek(0);window.EV=EV;window.READY=1})().catch(e=>{console.error(e);window.READY=-1;window.ERR=e.stack});
