// THE DOT: the dot of "कुठे?" travels through Nashik and lands as the dot of ".com". One paused GSAP timeline; seek(frame).
const S=document.getElementById('stage'),P='#2D1B69',D='#1A0F40',M='#F2A71B',O='#E8621A',C='#FCFAF7',B=60/96;
const el=(c,css,p=S,h='')=>{const e=document.createElement('div');e.className=c;e.style.cssText=css;e.innerHTML=h;p.append(e);return e};
// three-layer offset lettering: face, second colour, third colour, each a solid step to the lower right
const off=(b,c,d)=>{const l=[];for(let i=2;i<=d;i+=2)l.push(`${i}px ${i}px 0 ${b}`);for(let i=d+2;i<=2*d;i+=2)l.push(`${i}px ${i}px 0 ${c}`);return l.join(',')};
const seg=new Intl.Segmenter('mr',{granularity:'grapheme'});
const word=(p,t,x,y,s,[a,b,c],d=Math.round(s*.055))=>{const dv=/[\u0900-\u097f]/.test(t),e=el('k'+(dv?' dv':''),`left:${x}px;top:${y}px;font-size:${s}px;color:${a};text-shadow:${off(b,c,d)}`,p,[...seg.segment(t)].map(g=>`<span>${g.segment==' '?'&nbsp;':g.segment}</span>`).join(''));e.L=[...e.children];return e};
const fit=(e,w)=>{const k=w/(e.offsetWidth*1.03),s=parseFloat(e.style.fontSize);if(k<1){e.style.fontSize=s*k+'px'}return e};
const mid=(e,cx=535)=>{e.style.left=cx-e.offsetWidth/2+'px';return e};
// scenes open as a circle from wherever the dot lands
const scene=(bg)=>el('sc',`background:${bg}`);
(async()=>{await Promise.all(['900 90px Poppins','700 60px Poppins'].map(f=>document.fonts.load(f,'कुठे Nashik?')));await document.fonts.ready;
const q=scene(M),misal=scene(P),grape=scene(C),trek=scene(M),river=scene(P),all=scene(C);
// 1 the question
const w1=mid(word(q,'रविवारी',0,256,160,[C,P,D])),w2=mid(word(q,'कुठे',0,508,376,[P,C,P],18)),w3=word(q,'जायचं',96,1040,232,[C,P,D]);
// the question mark is drawn without its dot; the dot is our actor
const qx=96+w3.offsetWidth+10,qm=word(q,'?',qx,985,300,[P,C,P],16);qm.style.clipPath='inset(-20% -40% 31.5% -20%)';
const qd={x:qx+86,y:985+246};
// 2 misal: hot
const m1=mid(fit(word(misal,'झणझणीत',0,430,262,[C,M,D],14),880)),bowl=el('a',`left:270px;top:860px;width:540px;height:270px;border-radius:0 0 270px 270px;background:${C}`,misal),pav=[0,1].map(i=>el('a',`left:${i?850:60}px;top:1000px;width:170px;height:130px;border-radius:85px 85px 26px 26px;background:${M}`,misal));el('lb',`top:1165px;color:${M}`,misal,'Misal');
// 3 grapes
const g1=mid(word(grape,'द्राक्षं',0,268,360,[P,M,P],14)),GR=[[0,0],[-1,0],[1,0],[-.5,.87],[.5,.87],[-1.5,.87],[1.5,.87],[-1,1.74],[0,1.74],[1,1.74],[-.5,2.6],[.5,2.6],[0,3.45]].map(([x,y])=>[540+x*112,800+y*102]),gr=GR.slice(1).map(([x,y])=>el('a',`left:${x-58}px;top:${y-58}px;width:116px;height:116px;border-radius:50%;background:${P}`,grape));el('lb',`top:1218px;color:${P}`,grape,'Vineyards');
// 4 trek: the word is the staircase
const t1=[...'TREK'].map((c,i)=>{const x=66+i*240,y=1010-i*165;el('a',`left:${x-66*(i==0)}px;top:${y+270}px;width:${243+66*(i==0)+300*(i==3)}px;height:1900px;background:${P}`,trek);return word(trek,c,x,y,300,[C,P,D],14)});
// 5 the river: the word is the water
const r1=mid(fit(word(river,'गोदावरी',0,560,270,[C,M,D],15),900)),wv=[0,1,2].map(i=>el('a','left:0;top:0',river)),wave=(t)=>wv.forEach((w,i)=>{let d='M-40 1920';for(let x=-40;x<=1120;x+=20)d+=`L${x} ${1010+i*150+Math.sin(x*.0095+t*(3.2-i*.5)+i*1.4)*(34-i*4)}`;w.innerHTML=`<svg width="1080" height="1920" style="display:block"><path d="${d}L1120 1920Z" fill="${[M,C,M][i]}"/></svg>`});
wv.forEach((w,i)=>w.style.zIndex=1);
// 6 one place, then the address
const a1=mid(word(all,'सगळं',0,560,330,[P,M,P],13)),a2=mid(fit(word(all,'एका ठिकाणी',0,940,186,[P,M,P],8),900));
const u1=word(all,'Nashik',64,330,250,[P,M,P],11),u2=fit(word(all,'Tourism',64,610,240,[P,M,P],11),930),u3=word(all,'com',184,862,250,[P,M,P],11);const sub=el('a',`left:64px;top:1176px;font-weight:700;font-size:66px;letter-spacing:-.02em;color:${P}`,all,'Plan your Nashik trip');
const end={x:118,y:862+200};
const dot=el('a',`left:-100px;top:-100px;width:200px;height:200px;border-radius:50%;background:${O};z-index:9`);
const tl=gsap.timeline({paused:true}),at=(x,y,s,dur,t,e='power2.in',o={})=>tl.to(dot,{x,duration:dur,ease:'none'},t).to(dot,{y,duration:dur,ease:e},t).to(dot,{scaleX:s/200,scaleY:s/200,duration:dur*.8,ease:'power1.out',...o},t);
const squash=(t,s,k=.62)=>tl.to(dot,{scaleX:s/200*1.35,scaleY:s/200*k,duration:.05,ease:'power2.out'},t).to(dot,{scaleX:s/200,scaleY:s/200,duration:.3,ease:'elastic.out(1,.45)'},t+.05);
const open=(sc,x,y,t)=>tl.set(sc,{autoAlpha:1},t).fromTo(sc,{clipPath:`circle(0px at ${x}px ${y}px)`},{clipPath:`circle(2300px at ${x}px ${y}px)`,duration:.42,ease:'power2.in'},t);
const pop=(e,t,o={})=>tl.fromTo(e.L||e,{scaleY:.02,transformOrigin:'50% 100%'},{scaleY:1,duration:.42,ease:'back.out(2.2)',stagger:.035,...o},t).fromTo(e.L||e,{opacity:0},{opacity:1,duration:.01,stagger:.035},t);
[misal,grape,trek,river,all].forEach(s=>gsap.set(s,{autoAlpha:0}));
// question, there from the first frame; the words lean and look about
gsap.set(dot,{x:qd.x,y:qd.y,scaleX:.34,scaleY:.34});tl.fromTo(w2,{scale:1.12,rotation:-5},{scale:1,rotation:0,duration:.5,ease:'back.out(2)'},0).fromTo([w1,w3,qm],{y:i=>[-14,14,14][i]},{y:0,duration:.45,ease:'back.out(2)',stagger:.05},0)
 .to(w2.L,{rotation:i=>[-13,13][i%2],y:i=>[-24,14][i%2],duration:.16,yoyo:true,repeat:3,ease:'sine.inOut'},B*1.1).to(qm,{rotation:14,duration:.14,yoyo:true,repeat:5,ease:'sine.inOut',transformOrigin:'50% 80%'},B*1.3);
// the dot drops off, bounces, and the search begins
at(560,1770,120,.34,B*2.5,'power2.in');squash(B*2.5+.34,120);tl.to([w1,w2,w3,qm],{y:-34,duration:.08,yoyo:true,repeat:1,ease:'power2.out'},B*2.5+.34);
at(540,640,200,.36,B*3.2,'power2.out');at(540,900,300,.2,B*3.2+.36,'power2.in');open(misal,540,900,B*4-.04);
// misal
pop(m1,B*4+.1);tl.fromTo(bowl,{y:900},{y:0,duration:.4,ease:'back.out(1.6)'},B*4+.12).fromTo(pav,{y:900},{y:0,duration:.4,ease:'back.out(1.6)',stagger:.07},B*4+.2).to(dot,{scaleX:2.42,scaleY:.7,y:860,duration:.25,ease:'back.out(2)'},B*4+.3);
// grapes
at(540,430,170,.26,B*5.35,'power2.out');at(GR[0][0],GR[0][1],116,.2,B*5.35+.26,'power2.in');open(grape,540,800,B*6-.06);pop(g1,B*6+.1);tl.fromTo(gr,{x:i=>GR[0][0]-GR[i+1][0],y:i=>GR[0][1]-GR[i+1][1],scale:.6},{x:0,y:0,scale:1,duration:.5,ease:'back.out(1.9)',stagger:.018},B*6+.1);
// trek: up the letters, one hop per half beat
at(-80,900,110,.02,B*7.72,'none');open(trek,0,1300,B*7.75);t1.forEach((w,i)=>pop(w,B*7.9+i*.07));
[0,1,2,3].forEach(i=>{const x=66+i*240+92,y=1010-i*165-24,t=B*8.05+i*B*.45;at(x-(i?120:90),y-150,120,.13,t,'power2.out');at(x,y,120,.14,t+.13,'power2.in');squash(t+.27,120,.6);tl.to(t1[i],{y:16,duration:.07,yoyo:true,repeat:1},t+.27)});
// river
at(860,-160,130,.2,B*9.75,'power2.out');at(800,440,170,.22,B*9.75+.22,'power2.in');open(river,800,440,B*10-.02);pop(r1,B*10+.12);
// everything in one place: the word shrinks into the dot
at(540,300,170,.26,B*11.55,'power2.out');at(540,480,170,.18,B*11.55+.26,'power2.in');open(all,540,480,B*12-.02);pop(a1,B*12+.08);pop(a2,B*12.5+.05);
tl.to([a1,a2],{x:i=>0,y:i=>[-80,-480][i],scale:0,duration:.34,ease:'power3.in',stagger:.04,transformOrigin:'50% 0%'},B*13.75).to(dot,{scaleX:1.7,scaleY:1.7,duration:.34,ease:'power2.in'},B*13.75);
// the dot lands as the dot of .com
at(end.x,150,90,.26,B*14.4,'power2.out');at(end.x,end.y,74,.32,B*14.4+.26,'power2.in');
pop(u1,B*14.35);pop(u2,B*14.6);pop(u3,B*15.33);squash(B*14.4+.58,74,.5);tl.to([u1,u2,u3],{y:-16,duration:.07,yoyo:true,repeat:1,ease:'power2.out'},B*14.4+.58).fromTo(sub,{y:40,autoAlpha:0},{y:0,autoAlpha:1,duration:.35,ease:'back.out(2)'},B*16.2).to({},{duration:2},B*17);
window.seek=n=>{const t=n/30;tl.seek(t,false);
 // heat: the letters of झणझणीत never sit still; the river's letters ride the wave
 const h=Math.max(0,Math.min(1,(t-B*4.6)*4));m1.L.forEach((s,i)=>{s.style.translate=`${Math.sin(n*2.9+i*2.1)*7*h}px ${Math.cos(n*3.7+i*1.7)*9*h}px`;s.style.rotate=Math.sin(n*2.3+i)*3.2*h+'deg'});
 r1.L.forEach((s,i)=>{s.style.translate=`0 ${Math.sin(t*6-i*.95)*46}px`;s.style.rotate=Math.cos(t*6-i*.95)*7+'deg'});wave(t);
 const rt=(t-B*10.4);if(rt>0&&t<B*11.55){const x=800-rt*560;dot.style.translate=`${x-800}px ${Math.sin(t*6-(x-60)/190*.95)*46}px`}else if(t<B*12.0&&t>=B*11.55){const k=1-(t-B*11.55)/(B*.45);dot.style.translate=`${-(B*1.15*560)*0}px 0px`}else dot.style.translate='0 0';
 g1.L.forEach((s,i)=>s.style.rotate=Math.sin(t*9+i*2)*4+'deg')};
seek(0);window.TOTAL=360;window.READY=1})();
