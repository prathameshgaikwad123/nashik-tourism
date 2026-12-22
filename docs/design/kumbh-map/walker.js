// The walker who shows where you are: a pilgrim with a staff and flag. Eight directions, eight walking and eight running frames, and one row standing.
// node walker.js  ->  site/img/walker.webp   (columns: 0-7 walk, 8-15 run; rows: 0-7 facing E, SE, S, SW, W, NW, N, NE; row 8: standing, waving)
const {chromium}=require('playwright'),fs=require('fs');
const page=()=>{
 const C=96,Rw=128,NX=16,NY=9,EL2=30*Math.PI/180,sk='#a5683f',KU='#f0701f',KD='#d95c12',WH='#fbf5e8',MA='#a3283a',HR='#2a2230';
 const limb=(M,a,b,r0,r1,c)=>{const A=V(...a),B=V(...b),d=B.clone().sub(A),L=d.length(),q=new THREE.Quaternion().setFromUnitVectors(V(0,1,0),d.clone().normalize());put(new THREE.CylinderGeometry(r1,r0,L,14),M.clone().multiply(new THREE.Matrix4().compose(A.clone().add(B).multiplyScalar(.5),q,V(1,1,1))),c,.004);ball(M,b[0],b[2],b[1],r1,c,1,.004,2)};
 // front is +z here; everything in units where the figure is about 86 tall
 function figure(cx,cy,dir,ph,mode){
  const M=new THREE.Matrix4().compose(V(cx,0,cy),new THREE.Quaternion().setFromAxisAngle(V(0,1,0),dir),V(1,1,1)),run=mode=='run',idle=mode=='idle',a=ph*2*Math.PI,sw=idle?0:run?1.05:.62,s=Math.sin(a),lean=run?.24:idle?0:.06;
  const bob=idle?Math.sin(a)*.5:run?Math.abs(Math.cos(a))*4.5:Math.abs(Math.cos(a))*1.6,hz=30+bob,P=M.clone().multiply(new THREE.Matrix4().makeTranslation(0,hz,0)).multiply(new THREE.Matrix4().makeRotationX(lean)).multiply(new THREE.Matrix4().makeTranslation(0,-hz,0));
  for(const q of[-1,1]){const t=q*s*sw,kn=Math.max(0,(run?1.5:.75)*(-Math.cos(a)*q)*.9+.12)*(idle?0:1)+(idle?0:.06);const h=[q*5,hz,0],k=[q*5.4,hz-15*Math.cos(t),15*Math.sin(t)],t2=t-kn,f=[q*5.6,Math.max(3,k[1]-14*Math.cos(t2)),k[2]+14*Math.sin(t2)];limb(M,h,k,6.6,5.2,WH);limb(M,k,f,5.2,3.4,WH);put(new THREE.SphereGeometry(4,14,10),M.clone().multiply(new THREE.Matrix4().compose(V(f[0],f[1]-1,f[2]+2.4),new THREE.Quaternion(),V(.95,.62,1.55))),'#6b3f26',.004)}
  // kurta: a flared coat with a hem, belt and scarf
  const T2=(g,y,z,c,sx=1,sz=1,j=.006)=>put(g,P.clone().multiply(new THREE.Matrix4().compose(V(0,y+bob,z),new THREE.Quaternion(),V(sx,1,sz))),c,j);
  T2(new THREE.CylinderGeometry(10,14.2,18,28),31,0,KU,1,.8);T2(new THREE.CylinderGeometry(14.300,14.6,2.6,28),22.6,0,GOLD,1,.8);T2(new THREE.CylinderGeometry(8.6,10.2,17,28),48,0,KU,1.12,.8);T2(new THREE.CylinderGeometry(10.5,10.7,3,28),40,0,MA,1.05,.82);T2(new THREE.SphereGeometry(9.4,24,14),55.5,0,KU,1.08,.8);
  // scarf over one shoulder, and a cloth bag
  for(let i=0;i<13;i++){const u=i/12,x=-9.5+u*18;for(const f of[1,-1])put(new THREE.SphereGeometry(2.6,10,8),P.clone().multiply(new THREE.Matrix4().makeTranslation(x,bob+59-u*18,f*(8.3-Math.abs(u-.45)*2.4))),MA,.004)}
  put(new THREE.BoxGeometry(5,12,10),P.clone().multiply(new THREE.Matrix4().makeTranslation(13,bob+33+s*(idle?0:1.2),-1)),'#f3dca6',.006);put(new THREE.BoxGeometry(5.3,3,10.3),P.clone().multiply(new THREE.Matrix4().makeTranslation(13,bob+37.500+s*(idle?0:1.2),-1)),'#2f7d5c',.006);
  // arms: the right one carries the staff, the left swings or waves
  const y0=56+bob,hand=idle?[-16,y0-12,9]:[-15,y0-13+(run?3:0),9+s*(run?3:2)];limb(P,[-10,y0,0],[-14.500,y0-11,2],4,3.4,KU);limb(P,[-14.500,y0-11,2],hand,3.3,2.7,sk);
  if(idle){const w=Math.sin(a)*4;limb(P,[10,y0,0],[17,y0+3,3],4,3.4,KU);limb(P,[17,y0+3,3],[19+w,y0+17,5],3.2,2.700,sk);ball(P,19.500+w,5,y0+20,3.7,sk,1.1,.004)}else{const t=s*(run?1.15:.6),e=[13.500,y0-11*Math.cos(t),11*Math.sin(t)],b=t+(run?1.25:.35);limb(P,[10,y0,0],e,4,3.4,KU);limb(P,e,[13,e[1]-11*Math.cos(b),e[2]+11*Math.sin(b)],3.2,2.700,sk)}
  limb(P,[hand[0],hand[1]-(idle?38:30),hand[2]+(run?-4:1)],[hand[0]-1,hand[1]+50,hand[2]+(run?9:0)],1.25,1.1,'#7a4a24');
  {const top=[hand[0]-1,hand[1]+49,hand[2]+(run?9:0)],n=7;for(let i=0;i<n;i++){const u=i/n,h=13*(1-u),w=Math.sin(a+u*5)*2.2*u;for(const z of[0])put(new THREE.BoxGeometry(run?1:3.2,h,run?3.6:1),P.clone().multiply(new THREE.Matrix4().makeTranslation(top[0]-(run?w:u*21),top[1]-7-u*(run?0:1),top[2]-(run?u*24:-w))),i%2?'#ee7424':'#f58a35',.004)}ball(P,top[0],top[2],top[1]+1,2.1,GOLD,1,.004)}
  // head: large and friendly, with a marigold turban
  const hy=69+bob,H2=P.clone().multiply(new THREE.Matrix4().makeTranslation(0,hy,1));const hb=(x,y,z,r,c,sx=1,sy=1,sz=1)=>put(new THREE.SphereGeometry(r,26,18),H2.clone().multiply(new THREE.Matrix4().compose(V(x,y,z),new THREE.Quaternion(),V(sx,sy,sz))),c,.004);
  limb(P,[0,y0+1,0],[0,hy-6,1],4.2,4,sk);hb(0,0,0,11,sk,1,1.02,.96);hb(0,1.500,-1.800,10.9,HR,1.01,1,.93);for(const q of[-1,1]){hb(q*10.7,-1,0,2.300,sk,.7,1.1,1);hb(q*3.9,.6,10.05,1.55,'#241c28',.9,1.25,.6);hb(q*3.9+.45,1.350,10.900,.5,'#ffffff');hb(q*6.300,-3.200,8.700,1.900,'#c9764f',1,.7,.5);hb(q*3.900,4.100,9.900,1.700,HR,1.15,.3,.6)}
  hb(0,-2.200,10.800,1.500,'#8f5633',1,.9,.9);for(let i=-3;i<=3;i++)hb(i*1.050,-5.200+i*i*.16,9.600-Math.abs(i)*.18,.72,'#6e2a24');hb(0,5.200,10.300,1,'#d8362a',.7,1.500,.5);
  for(let i=0;i<5;i++){const r=11.600-i*i*.32;put(new THREE.TorusGeometry(r*.8,3.300,10,34).rotateX(Math.PI/2+(i%2?.16:-.13)),H2.clone().multiply(new THREE.Matrix4().makeTranslation(0,6.200+i*2.500,-.6)),i%2?'#f7b92e':'#f2a11c',.004)}hb(0,15,-.6,7.4,'#f7b92e',1,.62,1);hb(0,10,10.200,2.100,'#d8362a',1,1,.6);
  put(new THREE.BoxGeometry(5,17,1.600),H2.clone().multiply(new THREE.Matrix4().compose(V(4,-3.500,-12.300-(run?3:0)),new THREE.Quaternion().setFromAxisAngle(V(1,0,0),run?.7:.12+s*.08),V(1,1,1))),'#f2a11c',.004)}
 const s2=Math.sin(EL2),cl=(c,r)=>[c*C+C/2,(r*Rw+Rw-17)/s2];
 for(let r=0;r<8;r++)for(let c=0;c<16;c++){const[x,z]=cl(c,r);figure(x,z,Math.PI/2-r*Math.PI/4,(c%8)/8,c<8?'walk':'run')}for(let c=0;c<16;c++){const[x,z]=cl(c,8);figure(x,z,0,c/8,'idle')}
 return{C,Rw,NX,NY,EL2}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
fs.writeFileSync('walker.html','<script src="node_modules/three/build/three.js"></script><script src="scene.js"></script>');await p.goto('file://'+__dirname+'/walker.html');
const u=await p.evaluate(`(()=>{const q=(${page})(),{C,Rw,NX,NY,EL2}=q,K=4,W2=C*NX,H2=Rw*NY,sc=new THREE.Scene(),g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
const m=new THREE.Mesh(g,new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide}));sc.add(m);sc.add(new THREE.HemisphereLight('#ffffff','#cdbfd6',Math.PI*.76));const d=new THREE.DirectionalLight('#fff3dc',Math.PI*.42);d.position.set(-900,1500,1100);sc.add(d);
const r=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.outputColorSpace=THREE.LinearSRGBColorSpace;r.setClearColor(0,0);r.setSize(W2*2,H2*2);const zc=H2/2/Math.sin(EL2),cam=new THREE.OrthographicCamera(-W2/2,W2/2,H2/2,-H2/2,1,12000),c=new THREE.Vector3(W2/2,0,zc);cam.position.copy(c).add(new THREE.Vector3(0,Math.sin(EL2),Math.cos(EL2)).multiplyScalar(5000));cam.lookAt(c);r.render(sc,cam);return r.domElement.toDataURL('image/png')})()`);
fs.writeFileSync('walker.png',Buffer.from(u.split(',')[1],'base64'));fs.unlinkSync('walker.html');await b.close();
require('child_process').execFileSync('python3',['-c',"from PIL import Image;i=Image.open('walker.png');print(i.size);i.resize((2304,1728),3).save('site/img/walker.webp',quality=82,method=6)"],{stdio:'inherit'})})()
