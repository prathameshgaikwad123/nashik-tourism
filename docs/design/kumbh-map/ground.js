/* Shared by the city and district paintings: the ground canvas, brushes, lettering and the final render. */
const inside=(P,x,y)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>y)!=(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
// distance on the ground from a point to a line, measured to the pieces between its points
const near=(X,Y,l)=>{let m=1e9;const d=l.length>60?2:1,n=l.length-1;for(let i=0;i<n;i+=d){const a=l[i],b=l[Math.min(n,i+d)],px=X-a[0],py=(Y-a[1])/S,vx=b[0]-a[0],vy=(b[1]-a[1])/S,q=vx*vx+vy*vy,t=q?Math.max(0,Math.min(1,(px*vx+py*vy)/q)):0;m=Math.min(m,Math.hypot(px-vx*t,py-vy*t))}return m};
const K=2,cv=document.createElement('canvas');cv.width=W*K;cv.height=H*K;const g=cv.getContext('2d');g.scale(K,K);g.translate(-OX,-OY);
const PAPER='#f1eee6';g.fillStyle=PAPER;g.fillRect(OX,OY,W,H);
const path=l=>{g.beginPath();l.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]))};
const blob=(pts)=>{const l=new THREE.CatmullRomCurve3(pts.map(q=>V(q[0],0,q[1])),true,'catmullrom',.6).getPoints(pts.length*24);path(l.map(v=>[v.x,v.z]));g.closePath()};
function dabs(c,n,x0,y0,x1,y1,a=.12,r=26){g.save();g.clip();for(let i=0;i<n;i++){g.globalAlpha=a*R();g.fillStyle=pick(c);g.beginPath();g.ellipse(rr(x0,x1),rr(y0,y1),rr(r*.4,r*1.6),rr(r*.12,r*.45),rr(-.5,.1),0,7);g.fill()}g.restore();g.globalAlpha=1}
const OF=(l,x,y)=>l.map(p=>[p[0]+x,p[1]+y,...p.slice(2)]);
function field(X,Y,a,b,rot,c1,c2,n=9){g.save();g.translate(X,Y);g.scale(1,S);g.rotate(rot*Math.PI/180);g.fillStyle=c1;g.fillRect(-a/2,-b/2,a,b);g.fillStyle=c2;for(let i=0;i<n;i++)g.fillRect(-a/2,-b/2+(i+.25)*b/n,a,b/n*.45);g.restore()}
function water(draw,w){draw();g.strokeStyle='#e8dcbb';g.lineWidth=w+15;g.stroke();draw();g.strokeStyle='#4f9bc9';g.lineWidth=w+2;g.stroke();draw();g.strokeStyle='#69b3da';g.lineWidth=w-8;g.stroke()}
const ripple=(x,y,w,a=.75)=>{g.globalAlpha=a;g.strokeStyle=R()<.7?'#cfe9f3':'#3f8abb';g.lineWidth=1.7;g.beginPath();g.moveTo(x-w,y);g.quadraticCurveTo(x-w/2,y-3.5,x,y);g.quadraticCurveTo(x+w/2,y+3.5,x+w,y);g.stroke();g.globalAlpha=1};
function txt(s,X,Y,rot,sz=26,c='#5f5953'){g.save();g.translate(X,Y);g.rotate(rot*Math.PI/180);g.transform(1,0,-.18,1,0,0);g.font=`600 ${sz}px "Patrick Hand SC"`;g.textAlign='center';g.letterSpacing='2.5px';g.fillStyle=c;g.fillText(s,0,0);g.restore()}
// ---------- render
const MZ=(H/2+OY)/S; // the middle of the picture, on the ground
async function render(k,TW,TH){await document.fonts.load('600 20px "Patrick Hand SC"');
 const sc=new THREE.Scene(),bg=new THREE.BufferGeometry();bg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));bg.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));bg.setAttribute('color',new THREE.Float32BufferAttribute(col,3));
 const m=new THREE.Mesh(bg,new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide}));m.castShadow=m.receiveShadow=true;sc.add(m);
 const tx=new THREE.CanvasTexture(cv);tx.generateMipmaps=false;tx.minFilter=THREE.LinearFilter;const gr=new THREE.Mesh(new THREE.PlaneGeometry(W,H/S).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({map:tx}));gr.position.set(W/2+OX,-.2,MZ);sc.add(gr);
 const sh=new THREE.Mesh(new THREE.PlaneGeometry(W,H/S).rotateX(-Math.PI/2),new THREE.ShadowMaterial({color:'#4b4a63',opacity:.24}));sh.position.set(W/2+OX,.1,MZ);sh.receiveShadow=true;sc.add(sh);
 sc.add(new THREE.HemisphereLight('#ffffff','#cfc8d8',Math.PI*.74));const d=new THREE.DirectionalLight('#fff3dc',Math.PI*.42);d.position.set(W/2+OX-900,1500,MZ+520);d.target.position.set(W/2+OX,0,MZ);sc.add(d,d.target);d.castShadow=true;d.shadow.mapSize.set(8192,8192);Object.assign(d.shadow.camera,{left:-W/2-500,right:W/2+500,top:H/S/2+312,bottom:-H/S/2-312,near:100,far:6400});d.shadow.bias=-.0006;d.shadow.normalBias=1.2;d.shadow.radius=2;
 const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.outputColorSpace=THREE.LinearSRGBColorSpace;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.setSize(TW,TH);r.setClearColor(PAPER);
 const cam=new THREE.OrthographicCamera(-W/2,W/2,H/2,-H/2,1,8000),c=V(W/2+OX,0,MZ);cam.position.copy(c).add(V(0,S,CO).multiplyScalar(3500));cam.lookAt(c);
 const out=[];for(let y=0;y<H*k;y+=TH)for(let x=0;x<W*k;x+=TW){cam.setViewOffset(W*k,H*k,x,y,TW,TH);r.render(sc,cam);r.shadowMap.autoUpdate=false;out.push([x,y,r.domElement.toDataURL('image/png')])}
 return{out,tris:pos.length/9}}
