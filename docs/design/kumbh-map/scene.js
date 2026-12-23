/* Painted map of Nashik and Trimbak. World px (X,Y) are picture positions on the ground; everything is modelled in 3D and lit once. */
THREE.ColorManagement.enabled=false;
const[W,OX,H]=window.DIM||[4100,-800,2280],EL=41*Math.PI/180,S=Math.sin(EL),CO=Math.cos(EL),V=(x,y,z)=>new THREE.Vector3(x,y,z);
let sd=7;const R=()=>{sd=(sd*1664525+1013904223)%4294967296;return sd/4294967296},rr=(a,b)=>a+(b-a)*R(),pick=a=>a[Math.floor(R()*a.length)];
const pos=[],nor=[],col=[];
/* night: which faces shine. Kept apart from the picture's own random numbers, so the day painting never changes */
const emi=[],SHINE=[],REC=[],LIT={'#5d6f86':'win','#6b4f42':'win','#4f6f7a':'win','#6f9dbd':'win','#53677c':'cab','#3a3442':'door','#2f2a36':'door','#4a3b46':'door'};let es=11,force=0;const ER=()=>(es=(es*16807)%2147483647)/2147483647;
const WARM=[[1,.70,.30],[1,.76,.38],[1,.64,.24],[1,.80,.48]],glowOf=c=>{const k=typeof c=='string'&&LIT[c];if(k=='win'){const q=ER();return q<.34?[.03,.035,.06]:q>.95?[.62,.76,.86]:(b=>WARM[Math.floor(ER()*4)].map(v=>v*b))(.6+.4*ER())}return k=='cab'?[.55,.42,.22]:k=='door'?[1,.58,.18]:null};
const rec=(k,M,...a)=>REC.push({k,M:M.clone(),a,i:pos.length,dz:0});const cc=c=>new THREE.Color(c);
const glowOf0=c=>typeof c=='string'&&!!LIT[c],shining=(k,fn)=>{const o=force;force=k;fn();force=o};
function put(g,m,c,j=.02,grad=0){ // merge geometry with flat normals, per-face colour drift
  const c0=c;g=g.index?g.toNonIndexed():g;g.applyMatrix4(m);const p=g.attributes.position.array;c=cc(c);let lo=1e9,hi=-1e9;if(grad)for(let i=1;i<p.length;i+=3){lo=Math.min(lo,p[i]);hi=Math.max(hi,p[i])}
  const a=V(),b=V(),d=V(),E=glowOf(c0)||(force?[c.r*force*1.1,c.g*force*.72,c.b*force*.4]:[0,0,0]);if(glowOf0(c0))SHINE.push([pos.length,p.length,E]);
  for(let i=0;i<p.length;i+=9){a.set(p[i],p[i+1],p[i+2]);b.set(p[i+3],p[i+4],p[i+5]);d.set(p[i+6],p[i+7],p[i+8]);b.sub(a);d.sub(a);b.cross(d).normalize();
    const k=1+(R()-.5)*2*j+(grad?grad*(((p[i+1]+p[i+4]+p[i+7])/3-lo)/(hi-lo||1)-.5):0);
    for(let q=0;q<9;q+=3){pos.push(p[i+q],p[i+q+1],p[i+q+2]);nor.push(b.x,b.y,b.z);emi.push(E[0],E[1],E[2]);col.push(Math.min(1,c.r*k),Math.min(1,c.g*k),Math.min(1,c.b*k))}}}
/* a local frame at picture point X,Y with rotation (deg, clockwise seen from above) and scale */
const at=(X,Y,rot=0,s=1,z=0)=>new THREE.Matrix4().compose(V(X,z,Y/S),new THREE.Quaternion().setFromAxisAngle(V(0,1,0),-rot*Math.PI/180),V(s,s,s));
const T=(M,x,y,z,ry=0,sx=1,sy=1,sz=1)=>M.clone().multiply(new THREE.Matrix4().compose(V(x,z,y),new THREE.Quaternion().setFromAxisAngle(V(0,1,0),ry),V(sx,sy,sz))); // x right, y front, z up
const box=(M,x,y,z,a,b,h,c,j)=>put(new THREE.BoxGeometry(a,h,b),T(M,x,y,z+h/2),c,j);
const cyl=(M,x,y,z,r0,r1,h,c,n=12,j)=>put(new THREE.CylinderGeometry(r1,r0,h,n),T(M,x,y,z+h/2),c,j);
const ball=(M,x,y,z,r,c,sy=1,j,d=2)=>put(new THREE.IcosahedronGeometry(r,d),T(M,x,y,z,0,1,sy,1),c,j);
function prism(M,pts,z,h,c,j){const s=new THREE.Shape(pts.map(p=>new THREE.Vector2(p[0],-p[1])));put(new THREE.ExtrudeGeometry(s,{depth:h,bevelEnabled:false}).rotateX(-Math.PI/2),T(M,0,0,z),c,j)}
function gable(M,x,y,z,a,b,h,c,ov=4,wall){ // ridge along x
  const g=new THREE.BufferGeometry(),A=a/2+ov,B=b/2+ov,d=-ov*h/(b/2);const v=[[-A,d,-B],[A,d,-B],[A,h,0],[-A,h,0],[-A,d,B],[A,d,B]];const f=[0,3,2,0,2,1,4,5,2,4,2,3];
  g.setAttribute('position',new THREE.Float32BufferAttribute(f.flatMap(i=>v[i]),3));put(g,T(M,x,y,z+1.5),c,.01);
  const w=new THREE.BufferGeometry(),q=[[-a/2,0,-b/2],[-a/2,0,b/2],[-a/2,h,0],[a/2,0,b/2],[a/2,0,-b/2],[a/2,h,0]];w.setAttribute('position',new THREE.Float32BufferAttribute(q.flat(),3));put(w,T(M,x,y,z),wall||c);
  const n=Math.round(a/7);const cd=cc(c).multiplyScalar(.86);for(let i=1;i<n;i++)for(const s of[-1,1]){const L=Math.hypot(B,h-d);put(new THREE.BoxGeometry(1.1,.9,L),T(M,x-A+i*2*A/n,y+s*B/2,z+1.9+(h+d)/2).multiply(new THREE.Matrix4().makeRotationX(s*Math.atan2(h-d,B))),cd)}
  box(M,x,y,z+h+.2,a+2*ov,3,2.6,cd)}
function hip(M,x,y,z,a,b,h,c,ov=5){const A=a/2+ov,B=b/2+ov,r=Math.max(0,a/2-b/2),v=[[-A,0,-B],[A,0,-B],[A,0,B],[-A,0,B],[-r,h,0],[r,h,0]],f=[3,2,5,3,5,4,1,0,4,1,4,5,2,1,5,0,3,4],g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(f.flatMap(i=>v[i]),3));put(g,T(M,x,y,z),c,.01);box(M,x,y,z-1.5,2*A,2*B,2,cc(c).multiplyScalar(.85));
  const cd=cc(c).multiplyScalar(.88);for(let k=1;k<5;k++){const t=k/5;box(M,x,y+B*(1-t)+.4,z+h*t,2*(A+(r-A)*t),1.2,.8,cd)}}
const WIN='#5d6f86';
function wins(M,x,y,z,a,b,h,fl,step=15,c=WIN,w=6,wh=8.5){const fh=h/fl;for(let f=0;f<fl;f++){for(let s of[-1,1]){let n=Math.max(1,Math.floor(a/step));for(let i=0;i<n;i++)box(M,x-a/2+(i+.5)*a/n,y+s*b/2,z+f*fh+fh*.32,w,1.4,wh,c);n=Math.max(1,Math.floor(b/step));for(let i=0;i<n;i++)box(M,x+s*a/2,y-b/2+(i+.5)*b/n,z+f*fh+fh*.32,1.4,w,wh,c)}}}
const RATHA=[[-1,.42],[-.86,.42],[-.86,.7],[-.7,.7],[-.7,.86],[-.42,.86],[-.42,1],[.42,1],[.42,.86],[.7,.86],[.7,.7],[.86,.7],[.86,.42],[1,.42],[1,-.42],[.86,-.42],[.86,-.7],[.7,-.7],[.7,-.86],[.42,-.86],[.42,-1],[-.42,-1],[-.42,-.86],[-.7,-.86],[-.7,-.7],[-.86,-.7],[-.86,-.42],[-1,-.42]];
const ratha=(M,x,y,z,r,h,c,j)=>prism(M,RATHA.map(p=>[x+p[0]*r,y+p[1]*r]),z,h,c,j);
const GOLD='#e9b13c',SAF='#ee7424';
function flag(M,x,y,z,h=40,c=SAF,k=1){cyl(M,x,y,z,1.1,.9,h,'#7c5a3c',5);const s=new THREE.Shape([[0,0],[26*k,-7*k],[0,-15*k]].map(p=>new THREE.Vector2(...p)));const g=new THREE.ShapeGeometry(s),b=g.clone().rotateY(Math.PI);b.scale(-1,1,-1);for(const e of[g,g.clone().scale(1,1,1)])put(new THREE.ExtrudeGeometry(s,{depth:1.2,bevelEnabled:false}),T(M,x,y,z+h),c,.01)}
function finial(M,x,y,z,r,c,gold=GOLD){cyl(M,x,y,z,r*.62,r*.62,r*.3,c,14);for(let i=0;i<3;i++)cyl(M,x,y,z+r*.3+i*r*.13,r*[.82,1,.82][i],r*[1,1,.7][i],r*.14,cc(c).multiplyScalar(1.12),20);cyl(M,x,y,z+r*.72,r*.4,r*.3,r*.2,c,12);ball(M,x,y,z+r*1.22,r*.36,gold,1.05,.01);cyl(M,x,y,z+r*1.5,r*.16,0,r*.7,gold,8)}
function spire(M,x,y,z,r,h,c,o={}){ // curved tower built of thin ribbed courses, with small spires climbing the corners
  rec('spire',M,x,y,z,r,h);const n=o.n||24,wd=t=>r*(1-.76*Math.pow(t,1.75)),cd=cc(c).multiplyScalar(.8),cl=cc(c).multiplyScalar(1.1);
  for(let i=0;i<n;i++){const t=i/n,hh=h/n;ratha(M,x,y,z+t*h,wd(t)*.955,hh*.45,cd,.03);ratha(M,x,y,z+t*h+hh*.4,wd(t),hh*.62,i%2?c:cl,.035)}
  if(o.mini)for(let l=0;l<o.mini;l++){const t=l/(o.mini+1.2),q=wd(t)*.72,rs=r*.2*(1-t*.45);for(const[a,b]of[[-1,-1],[1,-1],[-1,1],[1,1],[0,1.18],[1.18,0],[-1.18,0]]){const X=x+a*q,Y=y+b*q,zz=z+t*h;for(let i=0;i<7;i++)ratha(M,X,Y,zz+i*rs*.36,rs*(1-.1*i*Math.sqrt(i)*.4),rs*.3,i%2?c:cl);ball(M,X,Y,zz+rs*2.75,rs*.42,cl,.7)}}
  finial(M,x,y,z+h,r*.34,c)}
function pyrRoof(M,x,y,z,a,b,h,c,n=8){for(let i=0;i<n;i++){const t=i/n,k=1-t*.86;box(M,x,y,z+t*h,a*k,b*k,h/n*.6,i%2?c:cc(c).multiplyScalar(1.1),.02);box(M,x,y,z+t*h+h/n*.55,a*k*.92,b*k*.92,h/n*.5,cc(c).multiplyScalar(.78))}finial(M,x,y,z+h,Math.min(a,b)*.12,c)}
function temple(M,o={}){ // sanctum behind, hall in front, porch, plinth
  const c=o.c||'#6d6670',c2=o.c2||cc(c).multiplyScalar(1.12),r=52,p=o.plinth||'#a79e9b';
  prism(M,RATHA.map(q=>[q[0]*78,q[1]*78-34]),0,9,p);box(M,0,42,0,112,96,9,p);prism(M,RATHA.map(q=>[q[0]*70,q[1]*70-34]),9,7,c2);box(M,0,42,9,100,86,7,c2);
  const cy=-34;for(let i=0;i<9;i++)ratha(M,0,cy,16+i*5.4,r*[1.06,1,1.04,.96,.96,1,.96,1.04,1.1][i],5.5,i%2?c:c2,.03);
  for(const s of[-1,1]){box(M,s*r*1.02,cy,28,3,13,20,'#3a3442');}
  spire(M,0,cy,65,r*1.02,o.h||150,o.sc||c,{n:26,mini:o.mini??5});
  // hall
  box(M,0,36,16,80,62,34,c,.02);for(const s of[-1,1])for(let i=0;i<4;i++)box(M,s*40.5,14+i*14.5,22,2,7,20,'#3a3442');
  for(let i=0;i<4;i++)box(M,0,36,16+i*11.5,84,66,2,c2);pyrRoof(M,0,34,51,92,74,44,o.rc||c,8);
  // porch with pillars and a doorway
  box(M,0,80,9,50,26,6,c2);for(const a of[-19,-7,7,19])for(const b of[73,89]){cyl(M,a,b,15,2.8,2.4,24,c2,8);box(M,a,b,37,7,7,3,c2)}box(M,0,68,16,16,3,22,'#2f2a36');pyrRoof(M,0,81,40,54,32,17,o.rc||c,4);
  for(let i=0;i<4;i++)box(M,0,98+i*5,0,34,6,13-i*3.4,p);
  if(o.flag!==0)flag(M,0,cy,65+(o.h||150)+26,34,SAF,1.1)}
function shrine(M,o={}){const c=o.c||'#f1ece2',c2=cc(c).multiplyScalar(.93),h=o.h||62;box(M,0,4,0,62,66,6,'#c9c1b6');box(M,0,-6,6,40,40,28,c);box(M,0,-6,32,46,46,3,c2);spire(M,0,-6,35,21,h,o.sc||c,{n:13,mini:2});box(M,0,15,6,13,2,19,'#4a3b46');
  for(const a of[-15,15])cyl(M,a,27,6,2.2,2,22,c2,8);box(M,0,24,28,42,16,3,c2);gable(M,0,24,31,40,15,8,o.rc||'#c9603c',2);if(o.flag)flag(M,0,-6,35+h+14,24,SAF,.75)}
// ---------- town
const WALL=['#f6efdf','#f3e6c8','#efe9e0','#f0d9b4','#e9e3da','#ecc9a0','#e6b98c'],TILE=['#d2703f','#c9603c','#dd8a4e','#b9553a'],FLAT=['#cfd0da','#dcdad6','#c3c6d3','#d9d2c4','#9fb872'];
function house(X,Y,rot,s=1,low){const M=at(X,Y,rot,s),k=low?R()*.5:R(),w=pick(WALL);
  if(k<.52){const a=rr(44,70),b=rr(34,46),f=pick([1,2,2]),h=f*19;box(M,0,0,0,a,b,h,w);wins(M,0,0,0,a,b,h,f,14,pick([WIN,'#6b4f42','#4f6f7a']));box(M,rr(-10,10),b/2,0,8,2,13,'#7c4a34');(R()<.35?hip:gable)(M,0,0,h,a,b,rr(13,18),pick(TILE),4,w);if(f==2){box(M,0,b/2+4,18,a*.7,9,2,'#8c5a3c');for(let i=-3;i<4;i++)box(M,i*a*.1,b/2+8,19,1.4,1.4,7,'#8c5a3c');box(M,0,b/2+8,26,a*.7,1.8,1.6,'#8c5a3c')}}
  else{const a=rr(42,64),b=rr(38,50),f=pick([2,3,3,4,5]),h=f*17,br=R()<.3?pick(['#b9684b','#cc8a5c','#c77c5a']):w;box(M,0,0,0,a,b,h,br);for(let i=1;i<=f;i++)box(M,0,0,i*17-2,a+2,b+2,2,'#f8f3e8');wins(M,0,0,0,a,b,h,f,13);const t=pick(FLAT);box(M,0,0,h,a+2,b+2,2,'#f3eee4');box(M,0,0,h+2,a-5,b-5,.8,t);for(const s of[-1,1]){box(M,s*(a/2),0,h+1,2,b+2,5,'#f8f3e8');box(M,0,s*b/2,h+1,a+2,2,5,'#f8f3e8')}box(M,-a*.22,-b*.2,h+2,15,13,12,w);if(R()<.7)cyl(M,a*.22,-b*.15,h+3,5.5,5.5,9,pick(['#3b4654','#5f8fb5','#e9e4da']),12)}}
// ---------- trees
const GR=['#2f6f3a','#357a3e','#2a6538','#3f8443','#2d7045'];
function lump(M,x,y,z,r,c,sy=1){const g=new THREE.IcosahedronGeometry(r,3),p=g.attributes.position,f=rr(0,9);for(let i=0;i<p.count;i++){const a=V().fromBufferAttribute(p,i),n=1+.085*Math.sin(a.x/r*4+f)*Math.cos(a.z/r*4.5-f)+.05*Math.sin(a.y/r*8+f);a.multiplyScalar(n);p.setXYZ(i,a.x,a.y,a.z)}put(g,T(M,x,y,z,0,1,sy,1),c,.07,.42)}
function round(X,Y,s=1,c=pick(GR)){const M=at(X,Y,rr(0,360),s);cyl(M,0,0,0,2.6,2,16,'#6a4a35',7);lump(M,0,0,28,17,c,.92);if(R()<.7)lump(M,rr(8,12),rr(-6,6),23,12,c,.9);if(R()<.7)lump(M,-rr(8,12),rr(-6,6),24,11.5,c,.9)}
function tall(X,Y,s=1,c=pick(GR)){const M=at(X,Y,0,s);cyl(M,0,0,0,1.8,1.6,12,'#6a4a35',6);const g=new THREE.IcosahedronGeometry(11,3),p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i)/11,k=1-.34*Math.max(0,y);p.setXYZ(i,p.getX(i)*k,p.getY(i)*2.55,p.getZ(i)*k)}put(g,T(M,0,0,36),c,.07,.4)}
function banyan(X,Y,s=1){const M=at(X,Y,0,s);for(let i=0;i<6;i++)cyl(M,rr(-22,22),rr(-12,12),0,2.6,2,30,'#6a4a35',6);cyl(M,0,0,0,7,5,34,'#5d412f',8);for(const[a,b,z,r]of[[0,0,52,30],[-30,4,42,22],[30,3,43,23],[-13,16,40,22],[16,15,42,22],[4,-16,56,24]])lump(M,a,b,z,r,'#2c6938',.78)}
function palm(X,Y,s=1){const M=at(X,Y,rr(0,360),s);for(let i=0;i<6;i++)cyl(M,i*i*.35,0,i*9,2,1.8,9.4,'#8a6a4a',7);for(let i=0;i<9;i++){const a=i/9*6.283;for(let q=0;q<5;q++){const d=4+q*5.6;put(new THREE.BoxGeometry(9,1.6,6.4-q*1.1),T(M,12+Math.cos(a)*d,Math.sin(a)*d,56+3-q*q*1.15,-a).multiply(new THREE.Matrix4().makeRotationZ(-.05-q*.33)),'#3d8044',.06)}}}
const hedge=(X,Y,s=1)=>{const M=at(X,Y,0,s);for(let i=0;i<5;i++)lump(M,i*11-22,rr(-3,3),6,rr(8,11),pick(GR),.8)};
const grove=(X,Y,n,rx,ry,k=.5,s=1)=>{for(let i=0;i<n;i++){const a=rr(0,6.28),d=Math.sqrt(R());(R()<k?tall:round)(X+Math.cos(a)*rx*d,Y+Math.sin(a)*ry*d,rr(.85,1.2)*s)}};
// ---------- people
const CL=['#ee7424','#ee7424','#f2f0ea','#d8443c','#f0b636','#3a6fa8','#e88aa0','#3f8a6a','#f2f0ea','#8a5aa0'],SK=['#9a6242','#a96e4a','#875338'];
function man(X,Y,o={}){const s=(o.s||1)*rr(.94,1.08),M=at(X,Y,o.r??rr(0,360),s,o.z||0),c=o.c||pick(CL),sk=pick(SK),st=rr(2,4.5);
  if(o.bath){cyl(M,0,0,0,4,3.4,7,sk,9);ball(M,0,0,10,3,sk,1,.02,1);ball(M,0,-.6,11.2,3,'#2a2430',.8,.02,1);return}
  if(o.robe??R()<.45){cyl(M,0,0,0,5.6,3.6,19,c,10);cyl(M,1.2,.8,9,4.5,3.8,8,pick([c,'#f0b636','#f6eedd']),8)}else{for(const q of[-1,1])put(new THREE.BoxGeometry(2.7,10,2.7),T(M,q*1.9,q*st*.55,5).multiply(new THREE.Matrix4().makeRotationX(q*-st*.09)),pick(['#f2f0ea','#3b4058','#3b4058']));cyl(M,0,0,9,3.8,3.7,11,c,9);for(const q of[-1,1])put(new THREE.BoxGeometry(1.8,9.5,1.8),T(M,q*4.7,-q*1.6,15).multiply(new THREE.Matrix4().makeRotationX(q*.4)),R()<.5?c:sk)}
  ball(M,0,0,23.6,3.5,sk,1.05,.02,1);if(o.turban)ball(M,0,0,26,3.9,o.turban,.62,.02,1);else ball(M,0,-.9,24.9,3.6,o.hair||'#2a2430',.85,.02,1);
  if(o.pot){ball(M,0,0,30.5,3.6,'#c98a3c',.9)}if(o.flag)flag(M,5,0,0,44,SAF,.75);if(o.staff)cyl(M,6,0,0,.7,.7,34,'#7c5a3c',5);if(o.chattri){cyl(M,0,4,0,.8,.8,44,GOLD,5);cyl(M,0,4,40,15,2,9,o.chattri,14);cyl(M,0,4,38,15.4,15,2.4,GOLD,14)}}
const bez=(p,n=22)=>{const c=new THREE.CatmullRomCurve3(p.map(q=>V(q[0],0,q[1])),false,'catmullrom',.5);return c.getPoints(p.length*n).map(v=>[v.x,v.z])};
const along=(l,t)=>{const i=Math.min(l.length-2,Math.floor(t*(l.length-1))),a=l[i],b=l[i+1];return[a[0],a[1],Math.atan2((b[1]-a[1])/S,b[0]-a[0])*180/Math.PI]};
function crowd(l,n,a,b,w,o={}){for(let i=0;i<n;i++){const q=along(l,rr(a,b));man(q[0]+rr(-w,w),q[1]+rr(-w,w)*.65,{r:q[2]+90+rr(-30,30),...o})}}
// ---------- vehicles
function bus(X,Y,rot,c,s=1){const M=at(X,Y,rot,s);rec('car',M,31);box(M,0,0,4,62,19,21,c);box(M,0,0,25,60,17,1.6,'#f8f3e8');box(M,0,0,14.5,63,20,7,'#53677c');for(let i=-3;i<4;i++)box(M,i*9,0,14.5,1.6,20.6,7,c);box(M,0,0,10,63,20,2,'#f8f3e8');for(const a of[-20,19])for(const b of[-9,9])put(new THREE.CylinderGeometry(4.4,4.4,3,12),T(M,a,b,4.4).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),'#34313c')}
function car(X,Y,rot,c,s=1){const M=at(X,Y,rot,s);rec('car',M,15);box(M,0,0,3,29,14,7,c);box(M,-1,0,10,16,12.5,6.5,'#53677c');box(M,-1,0,16,15,12,1.4,c);for(const a of[-9,9])for(const b of[-6.5,6.5])put(new THREE.CylinderGeometry(3,3,2.4,10),T(M,a,b,3).multiply(new THREE.Matrix4().makeRotationX(Math.PI/2)),'#34313c')}
function boat(X,Y,rot,c,s=1){const M=at(X,Y,rot,s);rec('boat',M);const sh=(k)=>[[-30*k,0],[-18*k,-9*k],[14*k,-9*k],[31*k,0],[14*k,9*k],[-18*k,9*k]];prism(M,sh(.86),0,5,c);prism(M,sh(1),5,3,cc(c).multiplyScalar(1.08));prism(M,sh(.8),8,.6,'#7c5a3c');for(const a of[-10,4])box(M,a,0,8,4,13,2,'#d9b483');man(X-12*s,Y-3,{z:6,s:.9,robe:1});}
function umb(X,Y,c,s=1){const M=at(X,Y,0,s);cyl(M,0,0,0,1,1,30,'#8a6a4a',5);for(let i=0;i<8;i++){const a=i/8*6.283;const g=new THREE.BufferGeometry(),b=a+6.283/8;g.setAttribute('position',new THREE.Float32BufferAttribute([0,41,0,Math.cos(b)*20,30,Math.sin(b)*20,Math.cos(a)*20,30,Math.sin(a)*20],3));put(g,T(M,0,0,0),i%2?c:'#f8f1e0')}}
function tent(X,Y,rot,c,s=1,fl=1){const M=at(X,Y,rot,s);rec('tent',M);shining(.2+.22*ER(),()=>{box(M,0,0,0,40,30,12,'#f7f1e4');gable(M,0,0,12,40,30,19,c,3,'#f7f1e4')});box(M,0,15.2,0,12,1.4,13,'#b9553a');if(fl)flag(M,20,0,28,18,SAF,.7)}
function marquee(X,Y,rot,s=1){const M=at(X,Y,rot,s);for(let i=-3;i<4;i++)for(const b of[-26,26])cyl(M,i*24,b,0,1.4,1.4,26,'#e9b13c',6);for(let i=-3;i<3;i++)shining(.55,()=>gable(M,i*24+12,0,26,24,56,15,i%2?SAF:'#f8efdc',0));box(M,0,0,1,150,54,1,'#d8443c');rec('hall',M)}
// ---------- hill from a height field: cliffs are basalt, benches are green
function hill(X,Y,rx,ry,h,o={}){const n=o.n||120,g=new THREE.PlaneGeometry(2.4*rx,2.4*ry,n,n).rotateX(-Math.PI/2).toNonIndexed(),p=g.attributes.position,f=o.seed||1,M=at(X,Y);
  const hf=(x,z)=>{const a=Math.atan2(z/ry,x/rx);let d=Math.hypot(x/rx,z/ry)*(1+.09*Math.sin(3*a+f)+.055*Math.sin(7*a+2*f)+.03*Math.sin(13*a+f)+.018*Math.sin(29*a));if(d>=1)return-6;let t=1-d;const T_=o.steps||[[.0,.0],[.2,.13],[.24,.3],[.38,.38],[.42,.62],[.52,.68],[.56,1],[1,1.04]];let v=0;for(let i=1;i<T_.length;i++)if(t<=T_[i][0]){const[a0,b0]=T_[i-1],[a1,b1]=T_[i];v=b0+(b1-b0)*(t-a0)/(a1-a0);break}return h*(v+.018*Math.sin(x/17+f)*Math.cos(z/19))};
  for(let i=0;i<p.count;i++)p.setY(i,hf(p.getX(i),p.getZ(i)));const a=p.array,G=['#93b04a','#86a644','#9cb852','#7f9f45'],B=['#8d6f5c','#7d6254','#9a7b63','#74594e','#a58569'];
  const m=new Map();for(let i=0;i<a.length;i+=9){if(Math.min(a[i+1],a[i+4],a[i+7])<-3)continue;const e=V(a[i+3]-a[i],a[i+4]-a[i+1],a[i+5]-a[i+2]),q=V(a[i+6]-a[i],a[i+7]-a[i+1],a[i+8]-a[i+2]);e.cross(q).normalize();const steep=Math.abs(e.y)<.72,k=steep?B[Math.floor(Math.abs(Math.sin(Math.atan2(a[i+2],a[i])*37))*4.99)]:G[Math.floor((Math.sin(a[i]/29+f)+Math.sin(a[i+2]/23))*.99+2)];if(!m.has(k))m.set(k,[]);m.get(k).push(...a.slice(i,i+9))}
  for(const[k,v]of m){const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(v,3));put(q,M.clone(),k,.035)}
  return(dx,dy)=>[X+dx,Y+dy*S-hf(dx,dy)*CO/1,hf(dx,dy)]}
const onHill=(X,Y,H_,dx,dy,fn)=>{const z=H_(dx,dy)[2];fn(X+dx,Y+dy*S,z)};
/* trees standing on a hill: shift matrices up by wrapping at() */
let lift=0;const at0=at;function up(z,fn){const s=pos.length;fn();for(const r of REC)if(r.i>=s)r.dz+=z;for(let i=s+1;i<pos.length;i+=3)pos[i]+=z}
