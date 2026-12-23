/* Nightfall: lamps, diyas and strings of light added over the finished scene. Every lamp here also lights the walls and
   ground around it (night.py). Nothing here touches the random numbers of the day painting. */
const LM=[],GND=document.createElement('canvas');GND.width=W*K;GND.height=H*K;const ge=GND.getContext('2d');ge.fillStyle='#000';ge.fillRect(0,0,GND.width,GND.height);ge.scale(K,K);ge.translate(-OX,-OY);
const FLAME=[1,.72,.30],BULB=[1,.80,.46],LAMPC=[1,.78,.46],COOL=[.55,.78,1];
const wp=(M,x,y,z,dz=0)=>{const v=V(x,z,y).applyMatrix4(M);v.y+=dz;return v},sOf=M=>Math.hypot(M.elements[0],M.elements[1],M.elements[2]);
/* k: what it is (for the browser's flicker), r: reach of the light, i: strength */
const light=(v,r,i,c=LAMPC,k='')=>LM.push([+v.x.toFixed(1),+v.y.toFixed(1),+v.z.toFixed(1),+r.toFixed(1),i,...c,k]);
const orb=(v,r,c)=>{const g=new THREE.IcosahedronGeometry(r,1),p=g.attributes.position.array;for(let i=0;i<p.length;i+=3){pos.push(p[i]+v.x,p[i+1]+v.y,p[i+2]+v.z);nor.push(0,1,0);col.push(1,.85,.5);emi.push(...c)}};
const diya=(v,s=1,k='d')=>{orb(v.clone().add(V(0,1.5*s,0)),1.75*s,[1,.80,.36]);light(v.clone().add(V(0,5*s,0)),13*s,.62,FLAME,k)};
const bulb=(v,s=1,i=.22)=>{orb(v,1.45*s,[1,.86,.52]);light(v,9*s,i,BULB)};
const post=(X,Y,s=1,c=LAMPC,z=0)=>{const M=at(X,Y,0,s,z);cyl(M,0,0,0,1.1,.8,30,'#4b4760',6);cyl(M,0,0,29,3.2,1.6,3,'#4b4760',8);orb(wp(M,0,0,28),2.6*s,[1,.9,.62]);light(wp(M,0,0,26),30*s,1.05,c,'')};
/* strings of bulbs that hang from the top of a tower to its foot, the way temples are dressed for a festival */
function dress(r){const[x,y,z,R0,h]=r.a,s=sOf(r.M),big=R0*s>24,n=big?8:4,m=Math.max(4,Math.round(h*s/(big?8.5:7)));const wd=t=>R0*(1-.76*Math.pow(t,1.75));
 for(let j=0;j<n;j++){const a=(j+.5)/n*6.283;for(let i=0;i<=m;i++){const t=i/m,q=wd(t)*1.13;bulb(wp(r.M,x+Math.cos(a)*q,y+Math.sin(a)*q,z+t*h,r.dz),big?.82:.62,big?.26:.16)}}
 // floodlights at the foot
 const R=R0*s;for(const[a,b]of[[-1.7,1.5],[1.7,1.5],[0,2.3],[-2,-.2],[2,-.2]])light(wp(r.M,x+a*R0*1.15,y+b*R0*1.1,z+h*.12,r.dz),Math.max(18,h*s*.62),big?1.15:.7,[1,.68,.32]);orb(wp(r.M,x,y,z+h+R0*.62,r.dz),R*.13+.8,[1,.88,.5])}
const every=(l,d,fn)=>{let q=0;for(let i=1;i<l.length;i++){const a=l[i-1],b=l[i],L=Math.hypot(b[0]-a[0],(b[1]-a[1])/S);q+=L;if(q>=d){q=0;fn(b[0],b[1],Math.atan2((b[1]-a[1])/S,b[0]-a[0]),i/l.length)}}};
const lampsOn=(l,d,off,s,ok=()=>1)=>{let e=1;every(l,d,(x,y,a)=>{e=-e;const X=x-Math.sin(a)*off*e,Y=y+Math.cos(a)*off*e*S;if(ok(X,Y))post(X,Y,s)})};
// the border as a string of marigold lights
const rope=(P,w,c='#ffb347')=>{for(const[q,a]of[[ge,1],[g,1]]){q.beginPath();P.forEach((p,i)=>i?q.lineTo(...p):q.moveTo(...p));q.closePath();q.lineJoin=q.lineCap='round';if(q==g){q.strokeStyle='#3a3270';q.lineWidth=w*1.35;q.setLineDash([]);q.stroke()}q.strokeStyle=c;q.lineWidth=w;q.setLineDash([.1,w*2.5]);q.stroke();q.setLineDash([])}};
function nightfall(D){const n0=pos.length;
 for(const[i,n,E]of SHINE){const small=D||!!window.nightPlace;if(E[0]<.1)continue;let x=0,y=0,z=0,c=0;for(let q=i;q<i+n;q+=3){x+=pos[q];y+=pos[q+1];z+=pos[q+2];c++}light(V(x/c,y/c-(small?1:3),z/c+(small?2:5)),small?7:15,small?.3:.34,E)}
 for(const r of REC.slice()){const s=sOf(r.M);if(r.k=='spire')dress(r);
  if(r.k=='tent')light(wp(r.M,0,20,9,r.dz),24*s,.95,FLAME,'t');if(r.k=='hall')for(let i=-3;i<4;i++)for(const b of[-30,30]){bulb(wp(r.M,i*24,b,25,r.dz),1,.4);light(wp(r.M,i*24,b,14,r.dz),22*s,.5,LAMPC)}
  if(r.k=='stall'){orb(wp(r.M,0,9,23,r.dz),1.8*s,[1,.92,.66]);light(wp(r.M,0,12,20,r.dz),23*s,1.15,LAMPC)}
  if(r.k=='boat'){orb(wp(r.M,22,0,15,r.dz),1.9*s,[1,.85,.45]);light(wp(r.M,22,0,14,r.dz),24*s,.9,FLAME,'b')}
  if(r.k=='car'){for(const b of[-5,5])orb(wp(r.M,r.a[0],b,8,r.dz),1.5*s,[1,.95,.8]);light(wp(r.M,r.a[0]+18,0,9,r.dz),19*s,.95,[1,.93,.76]);light(wp(r.M,-r.a[0]-5,0,8,r.dz),8*s,.7,[1,.16,.08])}}
 if(window.nightPlace){for(const[x,y,z,r]of[[1089,868,24,26],[1076,862,10,18],[1102,862,10,18],[1162,900,10,32],[1142,884,8,20],[1182,884,8,20],[1330,1002,28,34],[1318,990,56,24]])light(V(x,z,y/S),r,1,[1,.74,.40]);nightPlace();return}
 if(D){rope(DISTRICT,7);rope(TALUKA.Trimbakeshwar,4.6,'#ff8a3c');rope(NMC,4.6,'#ff8a3c');for(const l of roads)lampsOn(l,46,8,.42,inD);
  for(const l of[god])every(l,26,(x,y,a,t)=>{if(inD(x,y))diya(V(x,1,y/S),.6,'')});return}
 rope(CITY,6);rope(TRI92,5);
 const land=(x,y)=>(inCity(x,y)||town_(x,y))&&near(x,y,river)>40&&!(Math.abs(x-2205)<205&&Math.abs(y-900)<150);
 for(const k in RD)lampsOn(RD[k],k=='trimbak'?86:72,19,1,k=='trimbak'?()=>true:land);for(const l of lanes)lampsOn(l,74,13,.9,land);lampsOn(AIR,72,19,1,()=>true);
 // Ramkund: diyas on every step, bulbs along the garland, and flames up the two lamp towers
 {const{M,Z}=RK,A=330,B=232,sw=8.5,st=4.6;for(const i of[0,1,3,4]){const a=A/2-sw*(i+.45),b=B/2-sw*(i+.45),z=Z-(i+1)*st,n=Math.round(a/8.5),m=Math.round(b/8.5);for(let q=-n;q<=n;q++)for(const s of[-1,1])if((q+i)%2==0)diya(wp(M,q/n*a,s*b,z),.8);for(let q=1-m;q<m;q++)for(const s of[-1,1])if((q+i)%2==0)diya(wp(M,s*a,q/m*b,z),.8)}
  for(let i=-5;i<5;i++)for(let q=0;q<6;q++){const t=q/6;bulb(wp(M,i*33+t*33,119.5,Z+24-Math.sin(t*Math.PI)*8),1,.3)}
  for(const x of[-182,182]){for(let i=0;i<8;i++)for(let q=0;q<6;q++){const a=q/6*6.283;orb(wp(M,x+Math.cos(a)*8,132+Math.sin(a)*8,Z+13+i*8),1.7,[1,.8,.34])}for(let i=0;i<4;i++)light(wp(M,x,141,Z+14+i*18),32,.9,FLAME,'d')}
  for(const x of[-120,-60,0,60,120])light(wp(M,x,104,Z+16),52,.85,FLAME,'a')}
 // Kushavarta: diyas on the steps and along the roof of its gallery
 {const M=at(-510,1822,-8,.8),Z=22;for(let i=0;i<4;i++){const a=88-9*(i+.45),b=84-9*(i+.45),z=Z-(i+1)*5,n=7-i;for(let q=-n;q<=n;q++)for(const s of[-1,1]){if((q+i)%2)continue;diya(wp(M,q/n*a,s*b,z),.85);if(Math.abs(q)<n)diya(wp(M,s*a,q/n*b,z),.85)}}
  for(let q=-8;q<=8;q++){bulb(wp(M,q*13,-89,Z+29),1,.35);for(const s of[-1,1])if(q>-7&&q<5)bulb(wp(M,s*91,q*13-6,Z+29),1,.35)}for(const[x,y]of[[-60,-70],[60,-70],[-70,0],[70,0],[0,70]])light(wp(M,x,y,Z+12),44,.75,FLAME,'d')}
 // the river ghats of the old city
 for(let j=g0;j<g1;j++)for(const s of[-1,1])for(let k=0;k<3;k++)if((j*2+k)%3==0){const q=bank(j,s*(33+k*9));diya(V(q[0],3+k*4.6,q[1]/S),.9)}
 for(let j=g0;j<g1;j+=5)for(const s of[-1,1]){const q=bank(j,s*62);if(land(...q))post(q[0],q[1],.9)}
 for(const[x,y,L,rot]of[[2260,1172,140,-80],[2470,1300,130,-60]]){const p=river[RI(x,y)],M=at(p[0],p[1],rot);for(let i=-7;i<8;i++)for(const s of[-1,1])bulb(wp(M,i*L/15,s*15,32),1,.34)}
 for(const[x,y,z,r]of[[1862,914,26,30],[1846,906,12,20],[1878,906,12,20],[1934,932,12,34],[1982,906,26,34],[1970,896,56,24]])light(V(x,z,y/S),r,1,[1,.74,.40]);
 // the small scenes have lamps of their own
 for(const[id,X,Y]of FIND)if(['tambat','rahad','jalebi','chai','misal','tulsi','film','cricket','kite','wedding','rickshaw','flowers','pind'].includes(id)){const z=id=='kite'?66:26;light(V(X-16,z,(Y+8)/S),46,.95,LAMPC);light(V(X+20,z,(Y+6)/S),40,.8,LAMPC)}
 // walls of the great temples
 const court=(M,a,b,y0,z,d=13)=>{for(let x=-a;x<=a;x+=d){bulb(wp(M,x,y0-b,z),1,.32);bulb(wp(M,x,y0+b,z),1,.32)}for(let y=-b+d;y<b;y+=d)for(const s of[-1,1])bulb(wp(M,s*a,y0+y,z),1,.32)};
 court(at(-260,1860,-12,.84),124,131,14,37);court(at(2580,880,8,.92),117,122,11,33);court(at(2475,1105,-6,.74),92,83,7,26);
 for(const[X,Y,a,b]of[[-260,1860,85,85],[2580,880,90,85],[2475,1105,55,55]])for(const[u,v]of[[-1,-1],[1,-1],[-1,1],[1,1],[0,1.1]])light(V(X+u*a,20,(Y+v*b*S)/S),60,.55,LAMPC);
 // torches of the akhada procession
 {const l=bez([[2590,1215],[2560,1150],[2580,1040],[2500,1005],[2425,995]]);for(let i=0;i<15;i++){const q=along(l,.05+i/15*.9),s=i%2?9:-9,v=V(q[0]+s,31,q[1]/S);orb(v,2.3,[1,.72,.26]);light(v.clone().add(V(0,-6,0)),30,.85,FLAME,'d')}}
 for(const x of[-70,-35,0,35,70])for(const y of[-22,26,52])light(wp(at(1930,1235,-4,.95),x,y,18),30,.75,LAMPC);
 for(const x of[-110,-70,-30,10,50,90])light(wp(at(2648,1652,122,1),x,34,24),42,.8,LAMPC);for(const x of[-140,-90,-40,10,60,110])light(wp(at(2648,1652,122,1),x,-52,22),34,.8,LAMPC);
 // dam, runway, camp and cave lamps
 {const M=at(1089,795,64,1);for(let i=-8;i<9;i++)for(const s of[-1,1])bulb(wp(M,i*11,s*11,42),1.1,.5)}
 {const f=(u,v)=>{const c=Math.cos(-.24),s=Math.sin(-.24);return V(3213+u*c-v*s,2,(-61+(u*s+v*c)*S)/S)};for(let i=-9;i<10;i++)for(const s of[-1,1]){const v=f(i*20,s*28);orb(v,1.7,[.72,.88,1]);light(v,10,.6,COOL)}}
 for(const[x,y,r]of[[1830,1965,85],[1780,1955,60],[1890,1955,60],[1905,1735,60],[2680,1090,70],[2620,1190,70],[2760,1170,70],[2655,1735,80],[2560,1700,60]])light(V(x,24,y/S),r,.55,LAMPC);
}
const SHD=(f,u={})=>new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:u,vertexShader:'attribute vec3 em;varying vec3 vN,vP,vE;varying vec2 vU;void main(){vN=normal;vU=uv;vE=em;vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:'varying vec3 vN,vP,vE;varying vec2 vU;uniform sampler2D t;void main(){'+f+'}'});
async function renderNight(k,TW,TH,D){const sn=pos.length;nightfall(D);
 const bg=new THREE.BufferGeometry();const A=(n,a)=>bg.setAttribute(n,new THREE.Float32BufferAttribute(a,3));A('position',pos);A('normal',nor);A('color',col);A('em',emi);
 const plane=new THREE.PlaneGeometry(W,H/S).rotateX(-Math.PI/2),tex=c=>{const t=new THREE.CanvasTexture(c);t.generateMipmaps=false;t.minFilter=THREE.LinearFilter;return t},tA=tex(cv),tE=tex(GND);
 const passes={moon:null,alb:[new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide}),new THREE.MeshBasicMaterial({map:tA})],emi:[SHD('gl_FragColor=vec4(vE,1.);'),SHD('gl_FragColor=vec4(texture2D(t,vU).rgb,1.);',{t:{value:tE}})],
  nrm:[SHD('gl_FragColor=vec4(normalize(vN)*.5+.5,1.);'),SHD('gl_FragColor=vec4(.5,1.,.5,1.);')],hgt:[SHD('float h=clamp((vP.y+10.)/520.,0.,.9999)*255.;gl_FragColor=vec4(floor(h)/255.,fract(h),1.,1.);'),SHD('float h=(10./520.)*255.;gl_FragColor=vec4(floor(h)/255.,fract(h),0.,1.);')]};
 const cam=new THREE.OrthographicCamera(-W/2,W/2,H/2,-H/2,1,8000),c=V(W/2+OX,0,MZ);cam.position.copy(c).add(V(0,S,CO).multiplyScalar(3500));cam.lookAt(c);const out={};
 for(const[aa,names]of[[true,['moon','alb','emi']],[false,['nrm','hgt']]]){const r=new THREE.WebGLRenderer({antialias:aa,preserveDrawingBuffer:true});r.outputColorSpace=THREE.LinearSRGBColorSpace;r.setSize(TW,TH);r.setClearColor('#000');
  for(const n of names){const sc=new THREE.Scene(),q=passes[n]||[new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide}),new THREE.MeshBasicMaterial({map:tA,color:'#4c5c9c'})],m=new THREE.Mesh(bg,q[0]),gr=new THREE.Mesh(plane,q[1]);gr.position.set(W/2+OX,-.2,MZ);sc.add(m,gr);r.shadowMap.enabled=n=='moon';
   if(n=='moon'){r.shadowMap.type=THREE.PCFSoftShadowMap;m.castShadow=m.receiveShadow=true;const sh=new THREE.Mesh(plane,new THREE.ShadowMaterial({color:'#070a2a',opacity:.5}));sh.position.set(W/2+OX,.1,MZ);sh.receiveShadow=true;sc.add(sh);
    // moonlight comes from the other side of the sky, low and blue
    sc.add(new THREE.HemisphereLight('#5a6cb4','#23204a',Math.PI*.55));const d=new THREE.DirectionalLight('#a9bdf5',Math.PI*.42);d.position.set(W/2+OX+1100,1350,MZ+420);d.target.position.copy(c);sc.add(d,d.target);d.castShadow=true;d.shadow.mapSize.set(8192,8192);Object.assign(d.shadow.camera,{left:-W/2-500,right:W/2+500,top:H/S/2+312,bottom:-H/S/2-312,near:100,far:6400});d.shadow.bias=-.0006;d.shadow.normalBias=1.2}
   for(let y=0,i=0;y<H*k;y+=TH)for(let x=0;x<W*k;x+=TW,i++){cam.setViewOffset(W*k,H*k,x,y,TW,TH);r.render(sc,cam);r.shadowMap.autoUpdate=false;await window.keep(n,i,x,y,r.domElement.toDataURL('image/png'))}r.shadowMap.autoUpdate=true}r.dispose()}
 return LM.length}
