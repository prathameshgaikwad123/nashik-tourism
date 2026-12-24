// The site's painted map as a camera-ready world. Coordinates are the map page's own city coordinates.
(()=>{const IMG='../nashiktourism/kumbh-mela-2027/map/img/';
const el=(t,c,p,s='')=>{const e=document.createElement(t);if(c)e.className=c;e.style.cssText=s;p&&p.append(e);return e};window.el=el;
const SCX=9623.2/1880.46,SCY=10184.4/1992.6,SBX=2239+9623.2*(73.249-73.8)-250*SCX,SBY=1694+10184.4*(19.95-20.885)-190*SCY;
// each painting: file letter, where it lies in city coordinates, its size in pixels
const SET={d:[SBX,SBY,3600*SCX,2900*SCY,900,725],h:[-1200,-300,5000,3000,1250,750],p:[0,0,3600,2900,900,725]};SET.e=SET.d;SET.n=SET.h;SET.q=SET.p;
const VS='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const FS=`#extension GL_OES_standard_derivatives:enable
precision highp float;uniform mat3 H;uniform vec4 rA,rB;uniform sampler2D A,B,An,Bn;uniform float night,t,hasB,sweep,fogA,fogB,gold;uniform vec3 fogC;
float hash(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5453);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);}
void main(){vec3 q=H*vec3(gl_FragCoord.x,1920.-gl_FragCoord.y,1.);if(q.z<=0.){gl_FragColor=vec4(0.);return;}vec2 w=q.xy/q.z;
 vec2 ua=(w-rA.xy)/rA.zw,ub=(w-rB.xy)/rB.zw;vec4 a=texture2D(A,ua),an=texture2D(An,ua),b=texture2D(B,ub),bn=texture2D(Bn,ub);
 float ia=step(0.,ua.x)*step(ua.x,1.)*step(0.,ua.y)*step(ua.y,1.),ib=step(0.,ub.x)*step(ub.x,1.)*step(0.,ub.y)*step(ub.y,1.);
 vec3 day=mix(b.rgb*ib*hasB+(1.-ib*hasB)*vec3(.78,.83,.6),a.rgb,a.a*ia),nt=mix(bn.rgb*ib*hasB+(1.-ib*hasB)*vec3(.09,.1,.2),an.rgb,an.a*ia);
 // lamps breathe, water moves
 float warm=smoothstep(.12,.5,nt.r-nt.b),fl=.86+.28*ns(w/26.+vec2(0.,t*1.7));nt*=mix(1.,fl,warm);nt+=nt*warm*.28;
 float wat=smoothstep(.12,.3,day.b-day.r)*smoothstep(.0,.1,day.b-day.g);day+=wat*.10*smoothstep(.55,1.,sin(w.x*.09+t*2.2+sin(w.y*.21+t)*2.)*sin(w.y*.17-t*1.3));
 // film grade: the painting's green leans to a warm late-morning light
 float l=dot(day,vec3(.3,.59,.11));day=mix(vec3(l),day,.94);day=mix(day,day*vec3(1.07,.985,.87)+vec3(.012,.004,.0),gold);day=mix(day,day*day*(3.-2.*day),.22);
 // dawn arrives from the east
 float n=clamp(night-sweep*0.,0.,1.);if(sweep>0.)n=1.-smoothstep(-.35,.35,(w.x-1000.)/2600.+sweep*2.4-1.6);
 vec3 c=mix(day,nt,n);float z=1./q.z,dist=smoothstep(fogA,fogB,z);c=mix(c,fogC,dist*.75);float al=1.-smoothstep(fogB*.86,fogB*1.06,z);gl_FragColor=vec4(c*al,al);}`;
const texCache={};
window.World=class{constructor(parent,{night=0,main='h'}={}){this.root=el('div','world',parent);this.cv=el('canvas','abs',this.root,'left:0;top:0');this.cv.width=1080;this.cv.height=1920;this.over=el('div','over',this.root);
  this.main=main;this.u={night,t:0,sweep:0,fogA:1.25,fogB:2.1,fogC:[1,.8,.55],gold:1};}
 async load(){const g=this.g=this.cv.getContext('webgl',{premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:false});g.getExtension('OES_standard_derivatives');const an=g.getExtension('EXT_texture_filter_anisotropic');
  const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(o));g.attachShader(this.p,o)};this.p=g.createProgram();sh(g.VERTEX_SHADER,VS);sh(g.FRAGMENT_SHADER,FS);g.linkProgram(this.p);g.useProgram(this.p);
  g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(this.p,0,'a');g.vertexAttribPointer(g.getAttribLocation(this.p,'a'),2,g.FLOAT,false,0,0);
  const tex=async(k,u,name)=>{const[,,,,tw,th]=SET[k],c=new OffscreenCanvas(4096,k=='h'||k=='n'?2458:3300),x=c.getContext('2d');x.imageSmoothingQuality='high';await Promise.all([...Array(16)].map(async(_,i)=>{const r=i>>2,q=i%4,m=new Image;m.src=IMG+k+r+q+'.webp';await m.decode();const sx=c.width/(4*tw),sy=c.height/(4*th);x.drawImage(m,q*tw*sx,r*th*sy,tw*sx,th*sy)}));
   // power-of-two so that WebGL 1 gives mipmaps
   const P=new OffscreenCanvas(4096,4096),y=P.getContext('2d');y.imageSmoothingQuality='high';y.drawImage(c,0,0,4096,4096);
   const o=g.createTexture();g.activeTexture(g.TEXTURE0+u);g.bindTexture(g.TEXTURE_2D,o);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,P);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);if(an)g.texParameterf(g.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,8);g.uniform1i(g.getUniformLocation(this.p,name),u)};
  const pan=this.main=='p';await tex(this.main,0,'A');await tex(pan?'q':'n',1,'An');if(!pan){await tex('d',2,'B');await tex('e',3,'Bn')}this.U=n=>g.getUniformLocation(this.p,n);g.uniform1f(this.U('hasB'),pan?0:1);g.uniform4fv(this.U('rA'),SET[this.main].slice(0,4));g.uniform4fv(this.U('rB'),SET.d.slice(0,4));return this}
 cam({x,y,s=1,tilt=36,rot=0,fy=1120,fx=540,P=1500}){this.c={x,y,s};this.m=new DOMMatrix(`translate(${fx}px,${fy}px) perspective(${P}px) rotateX(${tilt}deg) rotateZ(${rot}deg) scale(${s}) translate(${-x}px,${-y}px)`);return this}
 at(x,y){const p=this.m.transformPoint(new DOMPoint(x,y,0,1));return{x:p.x/p.w,y:p.y/p.w,k:1/p.w}}
 draw(o={}){Object.assign(this.u,o);const g=this.g,m=this.m,a=[m.m11,m.m21,m.m41,m.m12,m.m22,m.m42,m.m14,m.m24,m.m44]; // plane -> screen, by rows
  const[A,B,C,D,E,F,G,H,I]=a,k=[E*I-F*H,C*H-B*I,B*F-C*E,F*G-D*I,A*I-C*G,C*D-A*F,D*H-E*G,B*G-A*H,A*E-B*D],d=A*k[0]+B*k[3]+C*k[6],v=k.map(q=>q/d);
  g.uniformMatrix3fv(this.U('H'),false,[v[0],v[3],v[6],v[1],v[4],v[7],v[2],v[5],v[8]]);for(const n in this.u){const q=this.u[n];n=='fogC'?g.uniform3fv(this.U(n),q):g.uniform1f(this.U(n),q)}
  g.drawArrays(g.TRIANGLES,0,3);return this}};
window.pin=(w,x,y,{name,svg,pc='#8f3a10',on=0,night=0,mr=0,z=1})=>{const p=w.at(x,y),e=el('div','pin'+(on?' on':'')+(night?' eve':'')+(mr?' mr':''),w.over);e.style.cssText=`--pc:${pc};left:${p.x}px;top:${p.y}px;transform:translate(-50%,calc(-100% - 14px)) scale(${z})`;e.innerHTML=svg+`<span>${name}</span>`;return e};
// text helpers
window.txt=(p,html,cls,y,s='')=>{const e=el('div','t '+cls,p,`top:${y}px;${s}`);e.innerHTML=html;return e};
// flat-topped Sahyadri hills, three depths, drawn from a fixed list (no randomness)
const RID=[[[0,150],[90,120],[150,60],[330,54],[372,104],[520,130],[600,84],[640,30],[760,26],[800,90],[930,118],[1080,92]],
 [[0,120],[130,132],[230,96],[270,46],[430,40],[470,92],[640,136],[790,120],[850,64],[1000,58],[1040,96],[1080,104]],
 [[0,96],[60,70],[200,66],[250,118],[420,150],[610,134],[700,96],[720,72],[900,70],[950,120],[1080,140]]];
window.hills=(p,y,cols,h=260,sp=52)=>{const s=`<svg viewBox="0 0 1080 420" width="1080" height="420" style="position:absolute;left:0;top:${y}px">`+RID.map((r,i)=>{let d=`M0 420L0 ${r[0][1]+i*sp}`;for(let j=1;j<r.length;j++){const[a,b]=r[j-1],[c,e]=r[j];d+=`C${a+(c-a)*.45} ${b+i*sp} ${c-(c-a)*.35} ${e+i*sp} ${c} ${e+i*sp}`}return`<path d="${d}L1080 420Z" fill="${cols[i]}"/>`}).join('')+'</svg>';const e=el('div','',p,'position:absolute;inset:0');e.innerHTML=s;return e};
})();
