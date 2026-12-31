// नदी एक, गोष्टी अनेक : NashikTourism.com reel 2, 30.0 s, 1080x1920. Everything is a pure function of time: draw(t).
const W=1080,H=1920,END=30,cv=document.getElementById('c'),g=cv.getContext('2d',{willReadFrequently:true});
const INK='#301634',PLUM='#471746',CREAM='#fffcf6',GOLD='#ffbf52',AMBER='#ff9d1e',RUST='#b84a0c',BLUE='#6fd0ff';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lp=(a,b,u)=>a+(b-a)*u,ss=u=>{u=cl(u);return u*u*u*(u*(6*u-15)+10)},seg=(t,a,b)=>cl((t-a)/(b-a)),S=(t,a,b)=>ss(seg(t,a,b));
const out=u=>1-Math.pow(1-cl(u),4),back=u=>{u=cl(u);const c=1.25;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const hash=n=>{const x=Math.sin(n*127.1+11.7)*43758.5453;return x-Math.floor(x)};
// ---- voice slots (seconds): the film is cut to these, tools/voice.py puts each phrase here
const V=[.55,1.6,3.35,5.85,7.45,9.6,11.5,13.6,16.75,18.4,20.0,23.05,27.1];
// ---- smooth keys: monotone cubic, so the camera glides and never overshoots
function keys(K){const n=K.length,x=K.map(k=>k[0]),y=K.map(k=>k[1]),d=[],m=[];for(let i=0;i<n-1;i++)d[i]=(y[i+1]-y[i])/(x[i+1]-x[i]);m[0]=0;m[n-1]=0;
 for(let i=1;i<n-1;i++){if(d[i-1]*d[i]<=0)m[i]=0;else{const h0=x[i]-x[i-1],h1=x[i+1]-x[i],a=2*h1+h0,b=h1+2*h0;m[i]=(a+b)/(a/d[i-1]+b/d[i])}}
 return t=>{if(t<=x[0])return y[0];if(t>=x[n-1])return y[n-1];let i=0;while(t>x[i+1])i++;const h=x[i+1]-x[i],u=(t-x[i])/h,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*y[i]+(u3-2*u2+u)*h*m[i]+(3*u2-2*u3)*y[i+1]+(u3-u2)*h*m[i+1]}}
const smooth=(f,w)=>t=>{let s=0,q=0;for(let i=-6;i<=6;i++){const k=Math.exp(-i*i/9);s+=k*f(t+i*w/6);q+=k}return s/q};
let G,L,IM={},RV=[],SL=[],ST,cam;
// ---- load
const img=u=>new Promise((r,j)=>{const i=new Image;i.onload=()=>r(i);i.onerror=()=>j(u);i.src=u});
async function load(){G=await(await fetch('data/geo.json')).json();L=await(await fetch('data/layers.json')).json();ST=G.stops;
 await Promise.all([...Object.keys(L).map(async n=>IM[n]=await createImageBitmap(await img('map/'+n+'.webp'))),img('data/logo.png').then(i=>IM.logo=i),img('data/ghats.webp').then(i=>IM.ghats=i)]);
 for(const w of[700,800,900])for(const s of['नाशिक','Nashik'])await document.fonts.load(w+' 40px Poppins',s);await document.fonts.load('500 19px Poppins','A');await document.fonts.load('900 40px Ank','२');
 RV=G.river;SL=[0];for(let i=1;i<RV.length;i++)SL[i]=SL[i-1]+Math.hypot(RV[i][0]-RV[i-1][0],RV[i][1]-RV[i-1][1]);
 G.nk=G.nashik.sort((a,b)=>b.length-a.length)[0];G.nkL=[0];for(let i=1;i<G.nk.length;i++)G.nkL[i]=G.nkL[i-1]+Math.hypot(G.nk[i][0]-G.nk[i-1][0],G.nk[i][1]-G.nk[i-1][1]);
 const b=G.nk.reduce((a,p)=>[Math.min(a[0],p[0]),Math.max(a[1],p[0]),Math.min(a[2],p[1]),Math.max(a[3],p[1])],[1e9,-1e9,1e9,-1e9]);G.nc=[(b[0]+b[1])/2,(b[2]+b[3])/2];
 const a=ST.brahma,k=ST.kusha,r=ST.ram,n=ST.nandur,c=G.nc,q=[8200300,2274300];
 // t, focus x, focus y, where the focus sits on screen, metres per pixel
 const C=[[0,r.x,r.y,372,1000,4200],[1.55,r.x,r.y,380,985,3850],[2.7,r.x,r.y,455,850,1250],[4.0,c[0],c[1],540,735,232],[4.5,c[0],c[1],540,735,212],[5.35,lp(c[0],a.x,.93),lp(c[1],a.y,.93),540,755,40],[6.05,a.x+150,a.y+350,540,770,8.6],[7.0,a.x+250,a.y+650,540,770,6.6],[7.7,k.x,k.y,540,780,6.1],[8.55,k.x+500,k.y+500,540,800,6.6],[9.2,8192500,2271000,540,810,29],[9.95,q[0],q[1],540,790,17.5],[10.8,q[0]+1200,q[1]+500,540,790,16.5],[11.35,8209500,2275000,540,800,20],[12.0,r.x,r.y,540,820,8.4],[13.0,r.x+300,r.y-100,540,820,7.4],[13.85,8236000,2272800,540,800,36],[14.7,n.x-2500,n.y,540,810,23],[16.2,n.x-800,n.y+300,540,810,20],[17.7,c[0],c[1],540,735,212],[19.6,c[0],c[1],540,735,202],[21.2,lp(c[0],r.x,.5),lp(c[1],r.y,.5),540,850,165],[23.3,r.x,r.y,540,1010,92],[26.8,r.x,r.y,540,1010,58],[27.8,r.x,r.y,540,1010,44],[30,r.x,r.y,540,1010,40]];
 const ch=i=>smooth(keys(C.map(z=>[z[0],i==5?Math.log(z[5]):z[i]])),.24),f=[0,1,2,3,4,5].map(ch);
 cam=t=>{const r=Math.exp(f[5](t));return{r,x:f[1](t)+(540-f[3](t))*r,y:f[2](t)-(960-f[4](t))*r}};
 clouds();return true}
let Z;const X=x=>540+(x-Z.x)/Z.r,Y=y=>960-(y-Z.y)/Z.r;
const riverS=keys([[5.7,0],[6.2,250],[7.2,1500],[8.3,3600],[9.25,26500],[10.2,34500],[10.9,41200],[11.75,55407],[12.9,59200],[14.15,112905],[16.3,115500],[17.9,247000]]);
function rp(s){if(s<=0)return RV[0];let a=0,b=SL.length-1;if(s>=SL[b])return RV[b];while(b-a>1){const m=a+b>>1;SL[m]<=s?a=m:b=m}const u=(s-SL[a])/(SL[b]-SL[a]);return[lp(RV[a][0],RV[b][0],u),lp(RV[a][1],RV[b][1],u)]}
// ---- paths in screen space; points closer than a pixel or so are skipped, so lines stay calm at every zoom
function trace(c,P,s0,s1,len,min=1.6){let px=1e9,py=1e9,on=0;c.beginPath();for(let i=0;i<P.length;i++){if(len){if(len[i]<s0)continue;if(len[i]>s1)break}const x=X(P[i][0]),y=Y(P[i][1]);if(on&&Math.abs(x-px)+Math.abs(y-py)<min)continue;on?c.lineTo(x,y):c.moveTo(x,y);on=1;px=x;py=y}}
function river(c,s0,s1){trace(c,RV,s0,s1,SL,Z.r>100?2.6:1.6);const e=rp(s1);c.lineTo(X(e[0]),Y(e[1]))}
// ---- glow: light is drawn small and soft, then laid over the picture
const gl=document.createElement('canvas');gl.width=W/4;gl.height=H/4;const q=gl.getContext('2d'),gb=document.createElement('canvas');gb.width=W/4;gb.height=H/4;const qb=gb.getContext('2d');
function glow(f,blur,a=1){q.setTransform(1,0,0,1,0,0);q.clearRect(0,0,W,H);q.setTransform(.25,0,0,.25,0,0);q.lineJoin=q.lineCap='round';f(q);qb.clearRect(0,0,W,H);qb.filter=`blur(${blur/4}px)`;qb.drawImage(gl,0,0);qb.filter='none';g.save();g.globalCompositeOperation='screen';g.globalAlpha=a;g.imageSmoothingQuality='high';g.drawImage(gb,0,0,W,H);g.restore()}
// ---- clouds: seeded noise, so every render is the same
let CL=[];function clouds(){const N=384;const V2=(x,y,s)=>hash(x*57+y*131+s*17),ns=(x,y,s)=>{const i=Math.floor(x),j=Math.floor(y),u=ss(x-i),v=ss(y-j);return lp(lp(V2(i,j,s),V2(i+1,j,s),u),lp(V2(i,j+1,s),V2(i+1,j+1,s),u),v)};
 for(let k=0;k<4;k++){const c=document.createElement('canvas');c.width=c.height=N;const x=c.getContext('2d'),d=x.createImageData(N,N);for(let j=0;j<N;j++)for(let i=0;i<N;i++){let v=0,a=.5,f=2.4/N;for(let o=0;o<6;o++){v+=a*ns(i*f+k*9,j*f+k*5,o+k*7);a*=.47;f*=2.05}const r=Math.hypot(i/N-.5,j/N-.5)*2,al=cl((v-.36-.42*r*r)*2.3)*cl((1-r)*1.7),o=(j*N+i)*4,sh=cl(.72+(v-.5)*1.1,.55,1);d.data[o]=250*sh;d.data[o+1]=240*sh;d.data[o+2]=236*sh;d.data[o+3]=255*ss(al)*.94}x.putImageData(d,0,0);CL.push(c)}}
function drawClouds(t){const a=S(t,1.5,2.3)*(1-S(t,3.7,4.7)),b=S(t,4.45,4.9)*(1-S(t,5.5,6.0)),c=S(t,16.35,16.8)*(1-S(t,17.1,17.8));
 const set=(A,r0,n,seed)=>{if(A<.004)return;for(let i=0;i<n;i++){const h=k=>hash(seed+i*7.3+k),z=Math.pow(r0/Z.r,.92)*(1+.5*h(1)),sz=lp(1150,2300,h(2))*z,an=h(3)*6.283,ds=lp(420,1250,h(4))*Math.pow(z,.9),x=540+Math.cos(an)*ds+Math.sin(t*.25+i)*16,y=850+Math.sin(an)*ds*1.25;if(sz<200||sz>9000)continue;const al=A*cl((9000-sz)/6000)*cl((sz-200)/500)*lp(.35,.72,h(5));if(x+sz/2<0||x-sz/2>W||y+sz/2<0||y-sz/2>H)continue;g.save();g.globalAlpha=al;g.translate(x,y);g.rotate(h(6)*6.283);g.drawImage(CL[i%4],-sz/2,-sz/2,sz,sz);g.restore()}};
 set(a,900,12,10);set(b,70,12,200);set(c,95,9,400)}
// ---- type
const F=(w,s)=>`${w} ${s}px Ank,Poppins`;
const tc=document.createElement('canvas');tc.width=W;tc.height=700;const tx=tc.getContext('2d');
function text(s,x,y,f,col,o={}){const al=o.a??1;if(al<=0)return;const put=c=>{c.font=f;c.textAlign=o.al||'center';c.textBaseline='alphabetic';if(o.sh!==0){c.shadowColor=o.shc||'rgba(20,6,24,.75)';c.shadowBlur=o.sh??22;c.shadowOffsetY=o.sy??6}c.fillStyle=col;c.fillText(s,x,y)};
 g.save();if(al*g.globalAlpha>.995)put(g);else{tx.setTransform(1,0,0,1,0,0);tx.clearRect(0,0,W,700);const m=g.getTransform(),oy=Math.round(m.b*x+m.d*y+m.f-430);tx.save();tx.setTransform(m.a,m.b,m.c,m.d,m.e,m.f-oy);put(tx);tx.restore();g.globalAlpha*=al;g.setTransform(1,0,0,1,0,0);g.drawImage(tc,0,oy)}g.restore()}
const goldFill=(y0,y1)=>{const l=g.createLinearGradient(0,y0,0,y1);l.addColorStop(0,'#ffd27c');l.addColorStop(1,'#ffab2e');return l};
// the wave under each caption is the river from the logo
function wave(x,y,w,u,a){if(u<=0||a<=0)return;g.save();g.globalAlpha*=a;g.lineCap='round';const n=48,m=Math.floor(n*u);for(let i=0;i<m;i++){const p=i/n,k=(i+1)/n,yy=z=>y+Math.sin(z*Math.PI*2-.5)*7;g.strokeStyle=GOLD;g.lineWidth=1.5+6.5*Math.sin(Math.PI*cl(p+.01));g.beginPath();g.moveTo(x-w/2+w*p,yy(p));g.lineTo(x-w/2+w*k,yy(k));g.stroke()}g.restore()}
// caption: [word, gold?, second it is spoken]
function caption(t,t1,words,size=78,y=1190,sp=20,wv=1){const t0=words[0][2]-.1,a=1-S(t,t1-.22,t1);if(t<t0||a<=0)return;g.save();g.font=F(800,size);const fz=k=>F(800,size*(/[०-९]/.test(k[0])?1.28:1)),w=words.map(k=>{g.font=fz(k);return g.measureText(k[0]).width}),tot=w.reduce((p,c)=>p+c,0)+sp*(words.length-1);let x=540-tot/2;words.forEach((k,i)=>{const u=seg(t,k[2]-.1,k[2]+.3),e=out(u);if(u>0)text(k[0],x,y+(1-e)*44,fz(k),k[1]?goldFill(y-size*.8,y+10):CREAM,{al:'left',a:cl(u*2.4)*a});x+=w[i]+sp});if(wv)wave(540,y+size*.52+8,Math.min(230,tot*.6),out(seg(t,t0+.2,t0+.8)),a);g.restore()}
function pill(x,y,s,u,o={}){if(u<=0)return;const z=back(u),a=cl(u*2.5)*(o.a??1),f=o.f||38;g.save();g.translate(x,y);g.scale(z,z);g.globalAlpha=a;g.font=F(700,f);const w=g.measureText(s).width+f*1.35,h=f*1.75;g.shadowColor='rgba(15,4,18,.6)';g.shadowBlur=20;g.shadowOffsetY=7;g.beginPath();g.roundRect(-w/2,-h/2,w,h,h*.5);if(o.on){const l=g.createLinearGradient(0,-h/2,0,h/2);l.addColorStop(0,'#ffd078');l.addColorStop(1,AMBER);g.fillStyle=l}else g.fillStyle='rgba(48,22,52,.94)';g.fill();g.shadowColor='transparent';g.lineWidth=2.5;g.strokeStyle=o.on?'#fff1db':GOLD;g.stroke();g.fillStyle=o.on?INK:CREAM;g.textAlign='center';g.textBaseline='alphabetic';g.fillText(s,0,f*.30);g.restore()}
function dot(x,y,u,R=13,a=1){if(u<=0)return;const z=back(u)*R;g.save();g.globalAlpha=a;g.fillStyle=AMBER;g.beginPath();g.arc(x,y,z*1.45,0,7);g.fill();g.fillStyle=CREAM;g.beginPath();g.arc(x,y,z,0,7);g.fill();g.restore()}
function ring(x,y,R,a,col=CREAM,w=3,sq=1){if(a<=0||R<=0)return;g.save();g.globalAlpha=a;g.strokeStyle=col;g.lineWidth=w;g.beginPath();g.ellipse(x,y,R,R*sq,0,0,7);g.stroke();g.restore()}
const ripples=(t,t0,x,y,R,n=3,gap=.28,d=1.3,col=CREAM,w=4)=>{for(let i=0;i<n;i++){const u=seg(t,t0+i*gap,t0+i*gap+d);if(u>0&&u<1)ring(x,y,R*out(u*.8),(1-u)*(1-u)*.95,col,w*(1-u*.6))}};
// ---- the map
function map(t){g.fillStyle='#120716';g.fillRect(0,0,W,H);g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';const r=Z.r,lr=Math.log(r),ramp=(a,b)=>1-ss((lr-Math.log(b))/(Math.log(a)-Math.log(b)));
 const lay=(n,a)=>{if(a<=.003)return;const m=L[n],x0=X(m.x0),y0=Y(m.y1),k=m.res/r;let sx=Math.max(0,-x0/k),sy=Math.max(0,-y0/k),ex=Math.min(m.w,(W-x0)/k),ey=Math.min(m.h,(H-y0)/k);if(ex<=sx||ey<=sy)return;g.globalAlpha=a;g.drawImage(IM[n],sx,sy,ex-sx,ey-sy,x0+sx*k,y0+sy*k,(ex-sx)*k,(ey-sy)*k);g.globalAlpha=1};
 if(r>250)lay('b6',1);if(r>90)lay('b8',ramp(2600,1500));if(r>24)lay('dist',ramp(760,400));lay('river',ramp(120,70));lay('trim',ramp(24,15));lay('ram',ramp(24,15))}
function poly(R,a,w,col){if(a<=.004)return;g.save();g.globalAlpha=a;g.strokeStyle=col;g.lineWidth=w;g.lineJoin='round';for(const p of R){trace(g,p);g.stroke()}g.restore()}
function lines(t){const r=Z.r,far=S(Math.log(r),Math.log(420),Math.log(1100));
 poly(G.states,.20*S(Math.log(r),Math.log(1800),Math.log(3000)),1.5,CREAM);
 if(far>0){glow(c=>{c.strokeStyle='rgba(255,240,220,.55)';c.lineWidth=9;for(const p of G.india){trace(c,p);c.stroke()}},14,.8*far);poly(G.india,.92*far,3,CREAM)}
 const mh=S(Math.log(r),Math.log(60),Math.log(190))*S(t,.5,1.4)*(t>5?.6:1);if(mh>0){glow(c=>{c.strokeStyle='rgba(255,205,130,.5)';c.lineWidth=10;for(const p of G.mh){trace(c,p);c.stroke()}},14,.7*mh);poly(G.mh,.85*mh,3,'#fff1db')}}
function district(t){const d=S(t,2.55,4.1);if(d<=0)return;const vis=S(Math.log(Z.r),Math.log(45),Math.log(130));if(vis<=.003)return;const T=G.nkL[G.nkL.length-1],lum=1+.8*Math.exp(-Math.pow((t-4.15)/.18,2)),dim=1-.45*S(t,19.9,20.5);
 // the world outside Nashik falls into the site's plum; Nashik keeps its colour and gets the marigold wash
 const o=S(t,3.5,4.4)*vis;if(o>0){g.save();trace(g,G.nk);g.closePath();g.rect(0,0,W,H);g.globalCompositeOperation='color';g.globalAlpha=.55*o;g.fillStyle='#4a1a4a';g.fill('evenodd');g.globalCompositeOperation='multiply';g.globalAlpha=.62*o;g.fillStyle='#4b2650';g.fill('evenodd');g.restore();
  g.save();trace(g,G.nk);g.closePath();g.globalCompositeOperation='overlay';g.globalAlpha=.55*o*dim;g.fillStyle='#ffb347';g.fill();g.globalCompositeOperation='source-over';g.globalAlpha=.24*o*dim*Math.min(1.7,lum);g.fillStyle='#d9801c';g.fill();
  g.clip();g.globalCompositeOperation='screen';g.globalAlpha=.30*o*dim;g.strokeStyle='#ff9d1e';g.lineJoin='round';for(const w of[46,28,14]){g.lineWidth=w;g.globalAlpha=.09*o*dim;trace(g,G.nk);g.stroke()}g.restore()}
 const a=T*.62,span=T*d,part=c=>{if(d>=1){trace(c,G.nk,0,T,G.nkL);c.closePath();c.stroke();return}const e=a+span;trace(c,G.nk,a,Math.min(T,e),G.nkL);c.stroke();if(e>T){trace(c,G.nk,0,e-T,G.nkL);c.stroke()}};
 glow(c=>{c.strokeStyle='#ff9a1c';c.lineWidth=16*Math.min(1.6,lum);part(c)},20,vis*dim*.95);
 g.save();g.globalAlpha=vis*dim;g.lineJoin=g.lineCap='round';g.strokeStyle=GOLD;g.lineWidth=5;part(g);g.restore();
 if(d<1){let e=(a+span)%T,i=0;while(G.nkL[i+1]<e)i++;const p=G.nk[i],x=X(p[0]),y=Y(p[1]);glow(c=>{c.fillStyle='#fff';c.beginPath();c.arc(x,y,22,0,7);c.fill()},26,1);g.fillStyle='#fff';g.beginPath();g.arc(x,y,8,0,7);g.fill()}}
function lake(t){const a=S(t,9.55,9.9)*S(Math.log(Z.r),Math.log(9),Math.log(13))*(1-S(Math.log(Z.r),Math.log(34),Math.log(52)));if(a<=0)return;const u=out(seg(t,9.6,10.7)),x=X(8196500),y=Y(2272500);g.save();trace(g,G.gang);g.closePath();g.clip();g.beginPath();g.arc(x,y,u*1000,0,7);g.globalAlpha=.72*a;const l=g.createLinearGradient(0,400,0,1200);l.addColorStop(0,'#3fb4ee');l.addColorStop(1,'#1b6fb8');g.fillStyle=l;g.fill();g.globalAlpha=a*.5;for(let i=0;i<7;i++)ring(x,y,((t*150+i*150)%1050),a*.35*u,'#d8f3ff',3);g.restore();glow(c=>{c.strokeStyle='#4fc0ff';c.lineWidth=9;trace(c,G.gang);c.closePath();c.stroke()},16,a*u);g.save();g.globalAlpha=a*u*.9;g.strokeStyle='#bfeaff';g.lineWidth=2.5;trace(g,G.gang);g.closePath();g.stroke();g.restore()}
function drawRiver(t){const s1=riverS(t);if(t<5.7)return;const far=S(Math.log(Z.r),Math.log(30),Math.log(180)),k=lp(1,.62,far),dim=1-.35*S(t,20,20.6)+.35*S(t,22.8,23.6),br=1+.12*Math.sin(t*3.1);
 glow(c=>{c.strokeStyle='#1f8fe8';c.lineWidth=34*k*br;river(c,0,s1);c.stroke()},30,.95*dim);
 g.save();g.lineJoin=g.lineCap='round';g.globalAlpha=dim;g.strokeStyle='#2f9df0';g.lineWidth=11*k;river(g,0,s1);g.stroke();g.strokeStyle=BLUE;g.lineWidth=7*k;river(g,0,s1);g.stroke();
 g.strokeStyle='#eefaff';g.lineWidth=2.8*k;river(g,0,s1);g.stroke();
 g.globalAlpha=dim*.95;g.strokeStyle='#fff';g.lineWidth=4.4*k;g.setLineDash([26*k,150*k]);g.lineDashOffset=-t*230*k;river(g,0,s1);g.stroke();g.restore();
 const e=rp(s1),x=X(e[0]),y=Y(e[1]);if(t<17.95&&x>-60&&x<W+60&&y>-60&&y<H+60){glow(c=>{c.fillStyle='#d5f2ff';c.beginPath();c.arc(x,y,30,0,7);c.fill()},30,1);g.fillStyle='#fff';g.beginPath();g.arc(x,y,9*k+2,0,7);g.fill()}}
// ---- stories on the way
function stop(t,id,name,t0,t1,dy=-74,on=1){const p=ST[id],x=X(p.x),y=Y(p.y),a=1-S(t,t1-.3,t1);if(t<t0||a<=0)return;dot(x,y,seg(t,t0,t0+.35),13,a);pill(x,y+dy,name,seg(t,t0+.06,t0+.5),{on,a,f:44})}
function spring(t){const p=ST.brahma,x=X(p.x),y=Y(p.y);for(let k=0;k<3;k++)ripples(t,V[3]+.05+k*.5,x,y,250,2,.2,1.1,'#bfeaff',5);for(let i=0;i<14;i++){const u=seg(t,V[3]+.02+hash(i)*.25,V[3]+.75+hash(i)*.3);if(u<=0||u>=1)continue;const an=-Math.PI*(.12+.76*hash(i+30)),v=lp(80,190,hash(i+60));g.fillStyle='rgba(205,240,255,'+(1-u)+')';g.beginPath();g.arc(x+Math.cos(an)*v*u,y+Math.sin(an)*v*u*1.3+210*u*u,lp(8,3,u),0,7);g.fill()}}
function kund(t){const p=ST.kusha,x=X(p.x),y=Y(p.y);for(let i=0;i<4;i++){const u=seg(t,V[4]+.1+i*.3,V[4]+1.45+i*.3);if(u<=0||u>=1)continue;const R=30+190*out(u*.85);g.save();g.translate(x,y);g.rotate(.12);g.globalAlpha=(1-u)*(1-u);g.strokeStyle=i%2?GOLD:'#bfeaff';g.lineWidth=5*(1-u*.5);g.strokeRect(-R,-R,2*R,2*R);g.restore()}}
function flame(x,y,s,t,k,a){const f=1+.16*Math.sin(t*13+k*5)+.08*Math.sin(t*23+k*3);g.save();g.translate(x,y);g.globalAlpha=a;g.fillStyle='#a5480f';g.beginPath();g.ellipse(0,2*s,9*s,4.2*s,0,0,Math.PI);g.fill();g.fillStyle='#ffb02e';g.beginPath();g.moveTo(-4.2*s,0);g.quadraticCurveTo(-4.5*s,-7*s*f,0,-15*s*f);g.quadraticCurveTo(4.5*s,-7*s*f,4.2*s,0);g.closePath();g.fill();g.fillStyle='#fff6d8';g.beginPath();g.ellipse(0,-3.6*s,1.9*s,4.6*s*f,0,0,7);g.fill();g.restore()}
function lamps(t){const a=S(t,V[6]+.15,V[6]+.6)*(1-S(t,13.25,13.75));if(a<=0)return;const Q=[];for(let i=0;i<30;i++){const s=ST.ram.s-1700+i/30*4300+hash(i+5)*160+(t-V[6])*lp(120,260,hash(i+9)),p=rp(s),n=rp(s+60),dx=n[0]-p[0],dy=n[1]-p[1],l=Math.hypot(dx,dy)||1,o=(i%2?1:-1)*lp(110,620,hash(i+77));const yy=0;Q.push([X(p[0]-dy/l*o),Y(p[1]+dx/l*o),lp(1.7,2.9,hash(i+3)),i,cl(seg(t,V[6]+.1+hash(i+40)*.8,V[6]+.45+hash(i+40)*.8))])}
 glow(c=>{for(const p of Q){c.globalAlpha=p[4];c.fillStyle='#ff9320';c.beginPath();c.arc(p[0],p[1]-8,24*p[2],0,7);c.fill()}},30,.75*a);for(const p of Q)flame(p[0],p[1],p[2],t,p[3],a*p[4])}
// waterbirds seen from above, as the map is
function bird(c,x,y,s,ph,an,col,tip){const f=.62+.38*Math.cos(ph),sp=40*f,sw=-7+9*Math.sin(ph);c.save();c.translate(x,y);c.rotate(an);c.scale(s,s);c.fillStyle=col;for(const k of[1,-1]){c.beginPath();c.moveTo(9,k*2);c.quadraticCurveTo(12+sw*.3,k*sp*.5,-1+sw,k*sp);c.quadraticCurveTo(-8+sw,k*sp*.78,-8,k*sp*.42);c.quadraticCurveTo(-11,k*sp*.2,-9,k*2);c.closePath();c.fill();if(tip){c.fillStyle=tip;c.beginPath();c.moveTo(-1+sw,k*sp);c.quadraticCurveTo(-8+sw,k*sp*.86,-7+sw*.6,k*sp*.62);c.lineTo(3+sw*.7,k*sp*.72);c.closePath();c.fill();c.fillStyle=col}}
 c.beginPath();c.ellipse(0,0,14,4.4,0,0,7);c.fill();c.strokeStyle=col;c.lineCap='round';c.lineWidth=2.6;c.beginPath();c.moveTo(11,0);c.lineTo(27,0);c.stroke();c.lineWidth=1.8;c.beginPath();c.moveTo(-12,1);c.lineTo(-26,1.5);c.stroke();if(tip){c.fillStyle='#ff9d1e';c.beginPath();c.moveTo(26,-1.6);c.lineTo(34,0);c.lineTo(26,1.6);c.fill()}c.restore()}
function flock(t,t0,t1){const u=(t-t0)/(t1-t0);if(u<0||u>1)return;const x0=-260,y0=1080,x1=1700,y1=330,an=Math.atan2(y1-y0,x1-x0),B=[];for(let i=0;i<15;i++){const k=i-7,row=Math.abs(k),f=-row*62+hash(i)*20,l=k*56+Math.sin(t*1.7+i)*7,cx=lp(x0,x1,u),cy=lp(y0,y1,u)-60*Math.sin(u*Math.PI);B.push([cx+f*Math.cos(an)-l*Math.sin(an),cy+f*Math.sin(an)+l*Math.cos(an),lp(1.15,1.5,hash(i+4)),t*9.5+row*.8+hash(i)])}
 for(const b of B)bird(g,b[0]+60,b[1]+120,b[2]*.9,b[3],an,'rgba(10,2,12,.38)');for(const b of B)bird(g,b[0],b[1],b[2],b[3],an,CREAM,'#3a2440')}
// people come from everywhere to Ramkund
function pilgrims(t){const a=S(t,20.9,21.5)*(1-S(t,26.6,27));if(a<=0)return;const x1=X(ST.ram.x),y1=Y(ST.ram.y),Q=[];for(let i=0;i<190;i++){const h=k=>hash(i*3.7+k),d=lp(1.7,2.9,h(1)),t0=20.75+h(2)*5.2,u=(t-t0)/d;if(u<=0||u>=1)continue;const an=h(3)*6.283,R=lp(700,1250,h(4)),e=u*u*(3-2*u),x0=x1+Math.cos(an)*R,y0=y1+Math.sin(an)*R,cx=(x0+x1)/2+Math.cos(an+1.57)*R*.32*(h(5)-.5)*2,cy=(y0+y1)/2+Math.sin(an+1.57)*R*.32*(h(5)-.5)*2,B=e=>[(1-e)*(1-e)*x0+2*e*(1-e)*cx+e*e*x1,(1-e)*(1-e)*y0+2*e*(1-e)*cy+e*e*y1],b=Math.max(0,e-.045);Q.push([B(e),B(b),Math.min(1,u*5,(1-u)*7),lp(3,5.5,h(6))])}
 glow(c=>{c.lineCap='round';for(const p of Q){c.globalAlpha=p[2];c.strokeStyle='#ff9a20';c.lineWidth=p[3]*4;c.beginPath();c.moveTo(...p[1]);c.lineTo(...p[0]);c.stroke()}const k=S(t,22,24);c.globalAlpha=k*.9;c.fillStyle='#ff9d28';c.beginPath();c.arc(x1,y1,lp(20,58,k)*(1+.06*Math.sin(t*6)),0,7);c.fill()},24,a);
 g.save();g.lineCap='round';for(const p of Q){g.globalAlpha=a*p[2]*.6;g.strokeStyle=GOLD;g.lineWidth=p[3]*.8;g.beginPath();g.moveTo(...p[1]);g.lineTo(...p[0]);g.stroke();g.globalAlpha=a*p[2];g.fillStyle='#fff3d6';g.beginPath();g.arc(...p[0],p[3],0,7);g.fill()}g.restore()}
const DV='०१२३४५६७८९';
function counter(t){const a=S(t,20,20.3)*(1-S(t,26.75,27));if(a<=0)return;const u=S(t,20.4,21.7),v=lp(15,27,u),mv=S(t,22.95,23.6),pu=t>25.55?Math.exp(-(t-25.55)*4)*cl((t-25.55)*14):0,y=lp(640,872,mv)+pu*10,sz=lp(300,178,mv)*(1+.13*pu),f=F(900,sz);g.save();g.globalAlpha=a;g.font=f;const w=Math.max(...[...DV].map(c=>g.measureText(c).width)),tot=w*4;
 g.beginPath();g.rect(0,y-sz*1.02,W,sz*1.42);g.save();g.clip();
 const col=goldFill(y-sz*.8,y+sz*.1),cell=(i,val)=>{const n=Math.floor(val+1e-6),fr=val-n,e=ss(fr);[[n,-e],[n+1,1-e]].forEach(([d,o])=>{if(Math.abs(o)<.985)text(DV[(d%10+10)%10],540-tot/2+w*(i+.5),y+o*sz*1.25,f,col,{a:1-Math.abs(o)*.85})})};
 cell(0,2);cell(1,0);const tens=v<19?1:v<20?1+(v-19):2;cell(2,tens);cell(3,v);g.restore();g.restore()}
function kumbh(t){caption(t,23.1,[['१२',1,20.15],['वर्षांनी',0,20.42],['पुन्हा...',0,20.92]],70,810);caption(t,23.1,[['सिंहस्थ',0,21.6],['कुंभमेळा!',1,22.22]],96,1200);
 caption(t,27,[['पहिलं',0,23.08],['अमृत',0,23.52],['स्नान',0,23.92]],90,398,22,0);const b=1-S(t,26.75,27),e=seg(t,24.5,24.95);if(e>0&&b>0){const z=lp(1.4,1,out(e));g.save();g.globalAlpha=b;g.translate(540,664);g.scale(z,z);const o={al:'left',a:cl(e*2.5)},fl=goldFill(-160,20);g.font=F(900,250);const w1=g.measureText('२').width;g.font=F(900,196);const w2=g.measureText('ऑगस्ट').width,x0=-(w1+44+w2)/2;text('२',x0,4,F(900,250),fl,o);text('ऑगस्ट',x0+w1+44,0,F(900,196),fl,o);g.restore()}}
// ---- opening: one drop falls on Nashik
function opening(t){const x=X(ST.ram.x),y=Y(ST.ram.y);if(t<.5){const u=t/.5,yy=lp(-140,y,Math.pow(u,1.7)),s=1.25;glow(c=>{c.fillStyle='#46b4ff';c.beginPath();c.arc(x,yy,44,0,7);c.fill()},34,.95);g.save();g.translate(x,yy);g.scale(s*.92,s*1.16);g.fillStyle='#8fdcff';g.beginPath();g.moveTo(0,-48);g.bezierCurveTo(9,-22,25,-7,25,12);g.arc(0,12,25,0,Math.PI);g.bezierCurveTo(-25,-7,-9,-22,0,-48);g.fill();g.fillStyle='rgba(255,255,255,.9)';g.beginPath();g.ellipse(-9,10,4.5,9,.35,0,7);g.fill();g.restore()}
 if(t>.5){const f=1-S(t,2.6,3.3);ripples(t,.5,x,y,820,4,.16,1.5,'#d6f3ff',9);const k=seg(t,.5,.95);if(k<1)glow(c=>{c.fillStyle='#bfe9ff';c.beginPath();c.arc(x,y,120*out(k),0,7);c.fill()},50,1-k);dot(x,y,seg(t,.5,.8),11,f);const p=(t*1.1)%1;ring(x,y,16+42*p,(1-p)*.9*f,GOLD,3)}
 const a=1-S(t,1.45,1.75);if(t>.52&&a>0){const u=seg(t,.52,.86),z=lp(.72,1,back(u))+.035*seg(t,.86,1.75);g.save();g.translate(540,640);g.scale(z,z);text('नाशिक!',0,0,F(900,240),CREAM,{a:cl(u*3)*a,sh:46,sy:14});g.restore()}}
// ---- closing: the river leaves the map and becomes the wave in the logo
const LG={x:215,y:262,w:650};LG.k=LG.w/1008;LG.h=850*LG.k;
const SW=u=>{const P=[[443,597],[500,578],[560,566],[625,567],[690,583],[755,597],[830,588],[930,572],[990,566]];const i=Math.min(P.length-2,Math.floor(u*(P.length-1))),f=u*(P.length-1)-i,a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(P.length-1,i+2)],h=k=>.5*(2*b[k]+(c[k]-a[k])*f+(2*a[k]-5*b[k]+4*c[k]-d[k])*f*f+(3*b[k]-a[k]-3*c[k]+d[k])*f*f*f);return[LG.x+h(0)*LG.k,LG.y+h(1)*LG.k]};
function closing(t){const T=26.8;if(t<T)return;const x=X(ST.ram.x),y=Y(ST.ram.y),u=seg(t,T,T+.85),R=lp(0,1500,ss(u)*.55+u*u*.45);
 for(let i=0;i<3;i++){const q=R+40+i*46;if(R>2&&R<1480)ring(x,y,q,.75-.22*i,'#ffe9c4',10-i*3)}
 g.save();g.beginPath();g.arc(x,y,R,0,7);g.clip();g.fillStyle=CREAM;g.fillRect(0,0,W,H);
 const gh=IM.ghats,hh=590,sc=hh/gh.height,off=lp(40,0,S(t,T+.2,END)),up=(1-out(seg(t,T+.25,T+1.25)))*150;g.save();g.globalAlpha=S(t,T+.25,T+.9);const gw=gh.width*sc,gx=W-gw-0+off;g.drawImage(gh,gx-20,H-hh+up,gw+60,hh+26);const m=g.createLinearGradient(0,H-hh+up-2,0,H-hh+up+240);m.addColorStop(0,'rgba(255,252,246,1)');m.addColorStop(1,'rgba(255,252,246,0)');g.globalAlpha=1;g.fillStyle=m;g.fillRect(0,H-hh-10+up,W,252);g.restore();
 const la=S(t,T+.75,T+1.2);if(la>0){g.save();g.globalCompositeOperation='multiply';g.globalAlpha=la;g.drawImage(IM.logo,LG.x,LG.y+(1-out(seg(t,T+.75,T+1.35)))*16,LG.w,LG.h);g.restore()}
 g.restore();
 // the line
 const k=ss(seg(t,T+.1,T+1.05)),la2=1-S(t,T+1.05,T+1.3);if(la2>0){const N=90,A=[];for(let i=0;i<=N;i++){const p=rp(lp(ST.ram.s-26000,ST.ram.s+34000,i/N)),b=SW(i/N),e=cl(k*1.0);A.push([lp(X(p[0]),b[0],e),lp(Y(p[1]),b[1],e)])}const mixc=(a,b,u)=>`rgb(${a.map((v,i)=>Math.round(lp(v,b[i],u))).join()})`;g.save();g.lineCap='round';g.globalAlpha=la2;g.strokeStyle=mixc([80,185,250],[250,158,27],S(k,.25,.85));for(let i=0;i<N;i++){g.lineWidth=lp(8,1.5+7*Math.sin(Math.PI*(i+.5)/N),k);g.beginPath();g.moveTo(...A[i]);g.lineTo(...A[i+1]);g.stroke()}g.restore()}
 const o={sh:0};let e=seg(t,27.3,27.7);text('गोदेच्या काठी,',540,938+(1-out(e))*40,F(800,78),INK,{...o,a:cl(e*2)});e=seg(t,28.2,28.6);text('नाशिकच्या गोष्टी!',540,1042+(1-out(e))*40,F(900,92),RUST,{...o,a:cl(e*2)});
 e=seg(t,28.5,28.95);if(e>0){const z=back(e);g.save();g.translate(540,1150);g.scale(z,z);g.globalAlpha=cl(e*2.5);const s='NashikTourism.com';g.font=F(700,48);const w=g.measureText(s).width+88;g.fillStyle=PLUM;g.beginPath();g.roundRect(-w/2,-48,w,96,26);g.fill();g.fillStyle=CREAM;g.textAlign='center';g.fillText(s,0,17);g.restore()}
 e=seg(t,28.7,29.1);text('Follow @nashiktrvl',540,1250,F(700,38),INK,{...o,a:cl(e*2)})}
function all18(t){ // five stories on one river
 const a=S(t,17.55,17.9)*(1-S(t,19.95,20.25));if(a<=0)return;const P=[['brahma','ब्रह्मगिरी',-150,72],['kusha','कुशावर्त',-150,-66],['gang','गंगापूर धरण',-10,-190],['ram','रामकुंड',20,118],['nandur','नांदूर मध्यमेश्वर',120,-105]];P.forEach(([id,s,dx,dy],i)=>{const p=ST[id],x=X(p.x),y=Y(p.y),u=seg(t,17.6+i*.1,18.05+i*.1),px=cl(x+dx,150,890),py=y+dy;if(u<=0)return;g.save();g.globalAlpha=a*cl(u*2)*.8;g.strokeStyle='#ffe2ae';g.lineWidth=2.5;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(lp(x,px,.15),lp(y,py,.7),lp(x,px,out(u)),lp(y,py,out(u)));g.stroke();g.restore();dot(x,y,u,8,a)});P.forEach(([id,s,dx,dy],i)=>{const p=ST[id];pill(cl(X(p.x)+dx,150,890),Y(p.y)+dy,s,seg(t,17.68+i*.1,18.12+i*.1),{f:34,a,on:id=='ram'})})}
function shade(t){const v=g.createRadialGradient(540,800,380,540,900,1260);v.addColorStop(0,'rgba(18,6,22,0)');v.addColorStop(1,'rgba(18,6,22,.72)');g.fillStyle=v;g.fillRect(0,0,W,H);const l=g.createLinearGradient(0,980,0,1920);l.addColorStop(0,'rgba(26,9,30,0)');l.addColorStop(.35,'rgba(26,9,30,.36)');l.addColorStop(1,'rgba(26,9,30,.66)');g.fillStyle=l;g.fillRect(0,980,W,940);const d=.52*S(t,20,20.5)-.02*S(t,23,23.6);if(d>0){g.fillStyle=`rgba(30,10,34,${d})`;g.fillRect(0,0,W,H)}}
function mark(t){const a=S(t,.9,1.4)*(1-S(t,26.7,26.95));if(a<=0)return;g.save();g.globalAlpha=a*.8;g.font=F(700,27);g.textAlign='center';g.shadowColor='rgba(15,4,18,.8)';g.shadowBlur=10;g.fillStyle=CREAM;g.fillText('NashikTourism.com',540,262);g.restore();
 g.save();g.globalAlpha=(1-S(t,26.7,26.95))*.62;g.font='500 19px Poppins';g.textAlign='center';g.fillStyle=CREAM;g.shadowColor='rgba(15,4,18,.9)';g.shadowBlur=6;g.fillText('Contains modified Copernicus Sentinel data 2026 · NASA Blue Marble',540,1462);g.fillText('© OpenStreetMap contributors · Borders: DataMeet (CC BY 4.0)',540,1490);g.restore()}
function draw(t){Z=cam(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';
 if(t<27.75){map(t);lines(t);district(t);shade(t);lake(t);drawRiver(t);drawClouds(t);
 if(t<3.5)opening(t);
 caption(t,3.3,[['नदी',0,1.72],['एक...',1,2.16]],104);caption(t,5.0,[['गोष्टी',0,3.46],['अनेक!',1,3.92]],104);
 if(t>4.1&&t<5.4)['brahma','kusha','gang','ram','nandur'].forEach((k,i)=>{const p=ST[k],a=1-S(t,5.05,5.4),t0=4.1+i*.09;ripples(t,t0,X(p.x),Y(p.y),70,1,.2,.8,GOLD,4);dot(X(p.x),Y(p.y),seg(t,t0,t0+.3),8,a)});
 spring(t);stop(t,'brahma','ब्रह्मगिरी',5.85,8.0,-82);caption(t,7.7,[['उगम',1,6.82]],130);
 kund(t);stop(t,'kusha','कुशावर्त',7.48,9.05,-82);caption(t,9.2,[['तीर्थ',1,8.28]],130);
 stop(t,'gang','गंगापूर धरण',9.72,11.4,-82);caption(t,11.45,[['धरण',1,10.48]],130);
 lamps(t);stop(t,'ram','रामकुंड',11.6,13.6,-92);caption(t,13.6,[['श्रद्धा',1,12.45]],130);
 flock(t,14.55,17.3);stop(t,'nandur','नांदूर मध्यमेश्वर',13.95,16.75,-82);caption(t,16.65,[['पक्ष्यांचं',0,15.34],['घर',1,15.95]],112);
 caption(t,18.4,[['ही',0,16.8],['फक्त नदी',0,17.05],['नाही...',0,17.62]],84);all18(t);caption(t,20.05,[['ही',0,18.44],['नाशिकची',1,18.64],['ओळख!',1,19.24]],96);
 pilgrims(t);counter(t);kumbh(t);mark(t)}
 closing(t)}
// one film frame: fast moments are the average of many instants inside the open shutter (half a frame), slow ones are a single picture
const FPS=30;function pace(t){const a=cam(t),b=cam(t+1/FPS),r=Math.sqrt(a.r*b.r);let v=Math.hypot((b.x-a.x)/r,(b.y-a.y)/r,Math.log(b.r/a.r)*960);if(t<.52)v=Math.max(v,110);if(t>26.8&&t<27.75)v=Math.max(v,60);return v}
function frame(i){const t=i/FPS,n=Math.max(1,Math.min(18,Math.round(pace(t)/2/4.5)));if(n<2){draw(t);return n}const A=new Uint16Array(W*H*4);for(let k=0;k<n;k++){draw(Math.max(0,t+(k/n-.5)*.5/FPS));const d=g.getImageData(0,0,W,H).data;for(let j=0;j<d.length;j++)A[j]+=d[j]}const o=g.createImageData(W,H),q=o.data;for(let j=0;j<q.length;j++)q[j]=A[j]/n+.5;g.setTransform(1,0,0,1,0,0);g.putImageData(o,0,0);return n}
window.ready=load();
