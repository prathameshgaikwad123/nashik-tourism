// The film as one paused GSAP timeline; seek(frame) draws any frame, so renders are always the same.
const S=document.getElementById('stage'),C={mar:'#F2A71B',pur:'#2D1B69',saf:'#E8621A',cre:'#FCFAF7'},B=60/96; // one beat
const el=(html,cls,css,p=S)=>{const e=document.createElement('div');e.className='a '+cls;e.style.cssText=css;e.innerHTML=html;p.append(e);return e},pic=(src,css,p=S)=>{const i=new Image;i.src=src;i.className='a';i.style.cssText=css;p.append(i);return i};
// scene 2 lies underneath
const w2=[['Nashik',268,272,C.pur],['Tourism',506,246,C.saf],['.com',724,246,C.pur]].map(([t,y,s,c])=>{const m=el('','',`left:0;top:${y-20}px;width:1080px;height:${s*1.16}px;overflow:hidden`);return el(t,'w',`left:58px;top:20px;font-size:${s}px;color:${c};line-height:${s*.95}px`,m)});
const sub=el('Independent<br>guide to<br>Nashik','s',`left:64px;top:1030px;font-size:52px;color:${C.pur}`),hill=pic('photos/pandavleni-hill-cut.png','left:-420px;top:1390px;width:1580px');
// scene 1: it ends up as the picture on the phone
const s1=el('','','');s1.id='s1';const word=el('नाशिक','dv',`left:0;right:0;top:262px;text-align:center;font-size:304px;color:${C.pur}`,s1),t1=pic('photos/kalaram-cut.png','left:-214px;top:540px;width:1250px;transform-origin:52% 30%',s1),a1=el('एका','dv','left:64px;top:700px;font-size:118px;color:#fff',s1),a2=el('ठिकाणी.','dv','left:566px;top:700px;font-size:118px;color:#fff',s1);s1.insertBefore(a1,t1);s1.insertBefore(a2,t1);
const u=el(HOME,'','left:0;top:1920px;width:412px;height:920px;transform-origin:0 0;transform:scale('+1080/412+')',s1);
const tl=gsap.timeline({paused:true,defaults:{ease:'expo.out'}});
tl.fromTo(t1,{scale:3.1,x:60,y:250},{scale:1,x:0,y:0,duration:.95},0).fromTo(word,{scaleY:.02,y:330,transformOrigin:'50% 100%'},{scaleY:1,y:0,duration:.6,ease:'back.out(1.5)'},.32)
 .fromTo(a1,{x:-420},{x:0,duration:.5},B*1.5).fromTo(a2,{x:560},{x:0,duration:.5},B*2).fromTo(word,{autoAlpha:0},{autoAlpha:1,duration:.01},.32)
 .to(t1,{scale:1.045,duration:2.1,ease:'sine.inOut'},.95).to(word,{y:-10,duration:1.5,ease:'sine.inOut'},1)
// the whole picture shrinks into the phone: Nashik, in one place
 .fromTo(s1,{x:0,y:0,scale:1,borderRadius:0,boxShadow:'0 0 0 0px #140b2e'},{x:438,y:1028,scale:564/1080,borderRadius:143,boxShadow:'0 0 0 34px #140b2e',duration:.72,ease:'expo.inOut'},B*3.5)
 .fromTo(w2,{yPercent:115},{yPercent:0,duration:.62,stagger:B/4},B*4.35).fromTo(sub,{x:-460},{x:0,duration:.6},B*5.2).fromTo(hill,{y:560},{y:0,duration:.9},B*4.7)
 .to([word,t1,a1,a2],{y:'-=1500',duration:.62,ease:'expo.inOut'},B*5.8).to(u,{y:-1920,duration:.62,ease:'expo.inOut'},B*5.8).to(hill,{scale:1.04,duration:2,ease:'sine.out',transformOrigin:'50% 100%'},B*6);
window.seek=n=>{tl.seek(n/30,false)};(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));seek(0);await Promise.all(['800 100px Poppins','600 50px Poppins','700 20px Montserrat','800 20px Montserrat','400 20px Lato'].map(q=>document.fonts.load(q,'नाशिक Nashik')));window.READY=1})();
