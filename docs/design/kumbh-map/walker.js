// The pilgrim who shows where you are. He is sculpted from smooth distance fields (no polygons), posed with real leg joints,
// shaded softly and then inked, so that he belongs to the painted map.
// node walker.js [test]  ->  frames in tw/, then walker.py makes site/img/walker.webp and pilgrim.webp
// Sheet: 24 columns, 9 rows. Rows 0-7 face E, SE, S, SW, W, NW, N, NE: columns 0-11 walk, 12-23 run. Row 8 stands and waves.
const {chromium}=require('playwright'),fs=require('fs');
const FRAG=`#version 300 es
precision highp float;out vec4 o;const float HS=1.17;uniform vec2 res;uniform vec2 org;uniform float px,yaw,ph,blink,sway,run;uniform vec3 J[14];uniform mat3 TB,HB;uniform vec3 fl;uniform int pass,who;
// J: 0 pelvis 1 chest 2 head 3,4 hips 5,6 knees 7,8 ankles 9,10 elbows 11,12 hands 13 staff top
uniform vec3 SH[2];uniform vec2 toe;uniform vec3 SB;
float cap(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 ba=b-a;float l2=dot(ba,ba),rr=r1-r2,a2=l2-rr*rr,il2=1./l2;vec3 pa=p-a;float y=dot(pa,ba),z=y-l2;vec3 xx=pa*l2-ba*y;float x2=dot(xx,xx),y2=y*y*l2,z2=z*z*l2,k=sign(rr)*rr*rr*x2;if(sign(z)*a2*z2>k)return sqrt(x2+z2)*il2-r2;if(sign(y)*a2*y2<k)return sqrt(x2+y2)*il2-r1;return(sqrt(x2*a2*il2)+y*rr)*il2-r1;}
float ell(vec3 p,vec3 r){float k0=length(p/r),k1=length(p/(r*r));return k0*(k0-1.)/k1;}
float sm(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float bx(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
vec2 mn(vec2 a,vec2 b){return a.x<b.x?a:b;}
float sari(vec3 p){vec3 q=TB*(p-J[0]);q.z/=.88;float d=cap(q,vec3(0,.33,.008),vec3(0,.10,0),.146,.118);d=sm(d,cap(q,vec3(-.108,.41,-.005),vec3(.108,.41,-.005),.064,.064),.09);d=sm(d,min(ell(q-vec3(.058,.30,.085),vec3(.07,.068,.07)),ell(q-vec3(-.058,.30,.085),vec3(.07,.068,.07))),.05);
 vec3 w=p-J[0];float dn=clamp(-w.y/.66,0.,1.);vec3 an=(J[7]+J[8])*.5-J[0];vec3 c=w-vec3(an.x,0,an.z*.6)*dn*dn-vec3(sway*.03*dn,0,-.015*dn);c.z/=.9;float a=atan(c.x,c.z);
 float s=cap(c,vec3(0,.05,0),vec3(0,-.62,0),.142,.178);s=sm(s,min(cap(p,J[3],J[5],.095,.09),cap(p,J[4],J[6],.095,.09)),.12);s=sm(s,min(cap(p,J[5],mix(J[5],J[7],.9),.088,.10),cap(p,J[6],mix(J[6],J[8],.9),.088,.10)),.14);
 s+=(.0075*sin(a*13.)*smoothstep(1.3,.2,abs(a))+.005*sin(a*7.+w.y*6.))*smoothstep(.05,.5,dn);d=sm(d,s,.05);return max(d,.052-p.y+.008*sin(a*3.+ph));}
float kurta(vec3 p){ if(who==1)return sari(p);
 vec3 q=TB*(p-J[0]);q.z/=.86;float d=cap(q,vec3(0,.33,.005),vec3(0,.08,.0),.158,.142);d=sm(d,cap(q,vec3(-.125,.415,-.005),vec3(.125,.415,-.005),.072,.072),.1);
 vec3 w=p-J[0];vec3 kn=(J[5]+J[6])*.5-J[0];float dn=clamp(-w.y/.42,0.,1.);vec3 c=w-vec3(kn.x,0,kn.z*.55)*dn*dn-vec3(sway*.05*dn,0,-.02*dn);c.z/=.84;
 float a=atan(c.x,c.z);float s=cap(c,vec3(0,.06,0),vec3(0,-.31,0),.143,.222);s=sm(s,min(cap(p,J[3],mix(J[3],J[5],.86),.085,.098),cap(p,J[4],mix(J[4],J[6],.86),.085,.098)),.1);
 s+=(.0085*sin(a*9.+w.y*5.+.6)+.004*sin(a*17.-1.))*smoothstep(.1,.7,dn);d=sm(d,s,.05);
 d+=.0035*sin(q.y*34.+q.x*22.)*smoothstep(.03,.0,abs(q.y-.09)-.05);
 return max(d,-(w.y+.325+.012*sin(a*3.+ph)+.02*c.z));}
float gK;
vec2 map(vec3 p){vec2 r=vec2(1e3,0);
 if(p.y<J[0].y+.05){for(int i=0;i<2;i++){vec3 k=J[5+i],a=J[7+i],h=J[3+i];float d=sm(cap(p,h,k,.085,.064),cap(p,k,a,.062,.041),.03);d+=.0035*sin((p.y-a.y)*95.)*smoothstep(.2,.04,p.y-a.y);r=mn(r,vec2(d,3));
  float t=toe[i];vec3 f=p-a;f.yz=mat2(cos(t),sin(t),-sin(t),cos(t))*f.yz;float s=sm(ell(f-vec3(0,-.028,.052),vec3(.044,.034,.098)),ell(f-vec3(0,-.014,-.012),vec3(.041,.042,.05)),.03);s=sm(s,ell(f-vec3(0,.0,.142),vec3(.012,.022,.018)),.03);r=mn(r,vec2(s,6));}}
 gK=kurta(p);vec3 q=TB*(p-J[0]);
 for(int i=0;i<2;i++){float g=i==0?-1.:1.;vec3 e=J[9+i],h=J[11+i],w=mix(e,h,.80);if(who==1){vec3 m=mix(SH[i],e,.66);gK=sm(gK,cap(p,SH[i],m,.064,.056),.04);vec3 d1=normalize(h-e);float sk=sm(cap(p,mix(SH[i],e,.5),e,.045,.041),cap(p,e,h,.041,.029),.02);sk=sm(sk,ell(p-h-d1*.026,vec3(.034,.037,.033)),.02);
   if(i==1&&run<.5&&fl.z>.5){vec3 u=h+d1*.04;for(int k=0;k<4;k++){float a=(float(k)-1.5)*.23;vec3 v=normalize(d1+vec3(a*1.25,0,0));sk=sm(sk,cap(p,u+vec3(a*.05,0,0),u+v*(.062-abs(a)*.03),.0115,.0095),.007);}sk=sm(sk,cap(p,h+d1*.02,h+d1*.042+vec3(-.048,.012,.01),.012,.010),.012);}r=mn(r,vec2(sk,1));
   float bz=dot(p-h,d1);vec3 bp=p-h-d1*bz;float bg=length(vec2(length(bp)-.036,max(abs(bz+.055)-.02,0.)))-.0075-.0025*sin(bz*420.);r=mn(r,vec2(bg,13));continue;}
  float s=sm(cap(p,SH[i],e,.071,.058),cap(p,e,w,.057,.052),.025);s+=.0035*sin(dot(p-e,normalize(h-e))*80.);gK=sm(gK,s,.045);
  vec3 dir=normalize(h-e);float hd=sm(cap(p,w,h,.031,.03),ell(p-h-dir*.026,vec3(.038,.04,.036)),.02);
  if(i==1&&run<.5&&fl.z>.5){vec3 u=h+dir*.045;for(int k=0;k<4;k++){float a=(float(k)-1.5)*.23;vec3 v=normalize(dir+vec3(a*1.25,0,0));hd=sm(hd,cap(p,u+vec3(a*.05,0,0),u+v*(.066-abs(a)*.03),.0125,.0105),.007);}hd=sm(hd,cap(p,h+dir*.02,h+dir*.045+vec3(-.052,.012,.01),.013,.011),.012);}
  r=mn(r,vec2(hd,1));}
 r=mn(r,vec2(gK,2));
 if(who==1){float dg=dot(q-vec3(.02,.27,0),normalize(vec3(.62,-.78,0)));float s=max(abs(gK-.012)-.011+.003*sin(dg*150.),max(abs(dg)-.088,max(.02-q.y,q.y-.50)));r=mn(r,vec2(s,5));}else{// scarf: lies on the cloth, crosses the neck, two ends hang in front
  float fr=smoothstep(-.02,.03,q.z);float lo=q.x>0.?.055:-.035;float e1=max(abs(abs(q.x)-.078-.05*(.4-q.y))-.034,max(lo-q.y,q.y-.47));float s=max(abs(gK-.012)-.011+.004*sin(q.x*150.),max(e1,.02-q.z));
  vec3 n=q-vec3(0,.455,-.004);n.z/=.92;n.y+=n.z*.42;float t=length(vec2(length(n.xz)-.097,n.y))-.036+.006*sin(atan(n.x,n.z)*4.+n.y*150.);s=sm(s,t,.03);r=mn(r,vec2(s,5));
  // bag strap and bag
  float st=max(abs(gK-.007)-.007,abs(dot(q-vec3(.03,.23,0),normalize(vec3(.80,.60,0))))-.017);st=max(st,q.y-.47);r=mn(r,vec2(st,7));
  vec3 b=q-vec3(.212,-.075+.01*sin(ph*2.),-.03);float z=.12*sin(ph)*step(.5,1.-fl.z);b.yz=mat2(cos(z),sin(z),-sin(z),cos(z))*b.yz;float g=bx(b,vec3(.036,.098,.092),.03)+.004*sin(b.y*40.+b.z*20.);r=mn(r,vec2(g,7));
 }
 {// head
  vec3 h=HB*(p-J[2])/HS;if(length(h)<.55){vec2 r0=r;r.x/=HS;float f=ell(h-vec3(0,.02,0),vec3(.158,.172,.162));f=sm(f,ell(h-vec3(0,-.075,.028),vec3(.118,.098,.118)),.09);f=sm(f,min(ell(h-vec3(.074,-.045,.098),vec3(.05,.045,.045)),ell(h-vec3(-.074,-.045,.098),vec3(.05,.045,.045))),.045);
  f=sm(f,cap(h,vec3(0,.02,.158),vec3(0,-.028,.184),.013,.021),.022);f=sm(f,min(ell(h-vec3(.16,-.012,-.006),vec3(.02,.042,.03)),ell(h-vec3(-.16,-.012,-.006),vec3(.02,.042,.03))),.015);
  f=sm(f,cap(p,J[2]+vec3(0,-.1,0),mix(J[1],J[2],.3),.062,.072)/HS,.04);r=mn(r,vec2(f,1));
  vec3 g=vec3(abs(h.x),h.yz);if(who==1){r=mn(r,vec2(length(g-vec3(.168,-.062,.008))-.0155,12));vec3 nn=h-vec3(.028,-.036,.178);r=mn(r,vec2(length(vec2(length(nn.xy)-.0155,nn.z))-.0035,12));float hr=max(ell(h-vec3(0,.018,-.012),vec3(.168,.168,.170)),-(h.y-.052-pow(abs(h.x),1.5)*.55+(.17-h.z)*.55));r=mn(r,vec2(hr,10));
   vec3 v=h-vec3(0,.018,-.018);float ve=ell(v,vec3(.186,.194,.190))+.005*sin(v.x*46.+v.y*18.)*smoothstep(.1,-.1,v.z);ve=abs(ve)-.008;ve=max(ve,h.z*.93+h.y*-.36-.078);ve=max(ve,-h.y-.17);
   vec3 k=h-vec3(0,-.06,-.165);float sw=clamp(-k.y/.52,0.,1.);k.z+=(.045+run*.2)*sw+.025*sin(ph+sw*3.)*sw;float tl=bx(k-vec3(0,-.23,0),vec3(.115+.05*sw,.28,.012),.012)+.007*sin(k.x*62.+sw*2.);ve=sm(ve,tl*.8,.05);r=mn(r,vec2(ve,14));}else{float mo=sm(cap(g,vec3(.007,-.053,.18),vec3(.043,-.061,.167),.013,.0125),cap(g,vec3(.043,-.061,.167),vec3(.08,-.041,.14),.0115,.0035),.012);r=mn(r,vec2(mo,10));
  float hr=max(ell(h-vec3(0,.012,-.028),vec3(.166,.165,.158)),h.z-.035);hr=max(hr,-h.y-.085);r=mn(r,vec2(hr,10));
  // turban: a rolled brim that dips at the side, wound cloth above, a tail behind
  vec3 t=h-vec3(0,.146,-.012);t.xy=mat2(cos(.1),sin(.1),-sin(.1),cos(.1))*t.xy;float ta=atan(t.x,t.z);vec3 u=t;u.y+=u.z*.16;float br=length(vec2(length(u.xz)-.142,(u.y-.0)*.92))-.054-.0075*sin(ta*5.+u.y*46.+1.);
  float cr=ell(t-vec3(0,.058,-.012),vec3(.158,.112,.158));cr+=.0075*sin(dot(t,normalize(vec3(.55,.8,.25)))*92.)+.003*sin(dot(t,vec3(-.6,.7,.3))*60.);float tu=sm(br,cr,.025);
  vec3 k=h-vec3(.03,.06,-.165);float sw=clamp(-k.y/.34,0.,1.);k.z+=(.05+run*.16)*sw+.03*sin(ph+sw*3.)*sw;k.x+=.02*sin(ph*2.+sw*4.)*sw;float tl=bx(k-vec3(0,-.15,0),vec3(.045+.016*sw,.17,.012),.012)+.004*sin(k.x*140.);tu=min(tu,tl*.8);r=mn(r,vec2(tu,4));
  r=mn(r,vec2(length(h-vec3(0,.176,.186))-.02,12));}r.x*=HS;}}
 {// staff and flag
  float s=cap(p,SB,J[13],.0125,.0115);r=mn(r,vec2(s,8));vec3 ax=normalize(J[13]-SB);r=mn(r,vec2(length(p-J[13]-ax*.012)-.024,12));
  vec3 f=p-(J[13]-ax*.035);vec3 dx=normalize(vec3(fl.x,0,fl.y));float U=dot(f,dx),Y=dot(f,ax);vec3 nz=cross(ax,dx);float D=dot(f,nz);float w=U/.46;D+=(.034*sin(w*6.5-ph*2.)+.012*sin(w*12.-ph*4.))*clamp(w,0.,1.);Y+=.05*w*w;float hh=.125*(1.-w);float t=max(abs(Y+.13)-hh,max(-U,U-.46));t=max(t,abs(D)-.006);r=mn(r,vec2(t*.72,9));}
 return r;}
float n21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(n21(i),n21(i+vec2(1,0)),f.x),mix(n21(i+vec2(0,1)),n21(i+vec2(1,1)),f.x),f.y);}
vec3 paint(float m,vec3 p){vec3 q=TB*(p-J[0]);
 if(m<1.5){vec3 c=vec3(.70,.43,.27);vec3 h=HB*(p-J[2])/HS;if(h.z>.02&&length(h)<.32){float ax=abs(h.x);c=mix(c,vec3(.80,.40,.29),.55*exp(-pow(length(vec2(ax-.092,h.y+.045))/.036,2.)));
   vec2 e=vec2(ax-.062,h.y-.004);float op=mix(1.,.12,blink);e.y+=e.x*.12;float w=length(e/vec2(.0275,(e.y>0.?.0225:.0235)*op));c=mix(c,vec3(.99,.97,.93),smoothstep(1.06,.94,w));vec2 i=vec2(h.x-sign(h.x)*.0605,h.y-.0045);if(w<1.)c=mix(c,vec3(.13,.075,.06),smoothstep(.0215,.019,length(i/vec2(1.,op))));if(op>.5)c=mix(c,vec3(1),smoothstep(.0068,.005,length(i-vec2(.0065,.0085))));
   float li=abs(length(e/vec2(.0305,.0255*op))-1.)*.026;c=mix(c,vec3(.15,.08,.07),smoothstep(.0062,.0036,li)*smoothstep(-.004,.006,e.y));
   vec2 b=vec2(ax-.064,h.y-.052+pow((ax-.058)/.05,2.)*.011);c=mix(c,vec3(.16,.09,.08),smoothstep(.0088,.006,abs(b.y)+abs(b.x)*.06)*smoothstep(.04,.034,abs(b.x)));
   float sy=h.y+.094-ax*ax*5.;c=mix(c,vec3(.52,.15,.13),smoothstep(.0085,.0055,abs(sy))*smoothstep(.05,.042,ax));
   if(who==1){c=mix(c,vec3(.80,.10,.12),smoothstep(.0125,.0105,length(vec2(h.x,h.y-.058))));c=mix(c,vec3(.74,.19,.19),smoothstep(.0135,.0105,abs(h.y+.088-ax*ax*4.5))*smoothstep(.04,.03,ax));}else{c=mix(c,vec3(.83,.16,.10),smoothstep(.0085,.0065,abs(h.x))*smoothstep(.026,.022,abs(h.y-.066)));c=mix(c,vec3(.98,.80,.35),(smoothstep(.0055,.004,abs(ax-.018)))*smoothstep(.022,.018,abs(h.y-.066)));}}return c;}
 vec3 PU=vec3(.50,.10,.44),GO=vec3(.98,.74,.26),GN=vec3(.05,.47,.38);
 if(who==1&&m<2.5){vec3 w=p-J[0];float a=atan(w.x,w.z);if(q.y>.155)return GN*(abs(q.y-.40)<0.?1.:1.);vec3 c=PU;vec2 g=fract(vec2(a*4.,p.y*9.+step(.5,fract(a*2.))*.5))-.5;if(p.y>.2)c=mix(c,GO,smoothstep(.10,.07,length(g*vec2(.55,1.))));if(p.y<.165)c=GN;if(abs(p.y-.165)<.011||abs(p.y-.075)<.009)c=GO;if(p.y<.15&&p.y>.09&&fract(a*7.)<.42)c=GO;return c;}
 if(who==1&&m>4.5&&m<5.5){float dg=dot(q-vec3(.02,.27,0),normalize(vec3(.62,-.78,0)));vec3 c=PU;if(abs(dg)>.052)c=GN;if(abs(abs(dg)-.052)<.007||abs(dg)>.079)c=GO;return c;}
 if(m>12.5&&m<13.5)return mix(vec3(.08,.55,.40),GO,step(.72,fract(dot(p-J[12],vec3(1,1,1))*60.)));
 if(m>13.5){vec3 h=HB*(p-J[2])/HS;float ed=h.z*.93+h.y*-.36-.078;vec3 c=PU;if(h.y>-.17&&ed>-.05)c=GN;if(h.y>-.17&&(ed>-.012||abs(ed+.05)<.006))c=GO;if(h.y<-.42)c=GN;if(abs(h.y+.42)<.012||h.y<-.545)c=GO;return c;}
 if(m<2.5){vec3 c=vec3(.985,.95,.875);float y=p.y-J[0].y;float b=smoothstep(.0,.006,y+.302)*smoothstep(-.262,-.268,y);c=mix(c,vec3(.86,.40,.10),b*step(-.325,y));if(q.z>0.&&q.y>.12&&q.y<.42)c=mix(c,vec3(.86,.62,.30),smoothstep(.006,.004,abs(abs(q.x)-.018)));
  for(int i=0;i<2;i++){vec3 e=J[9+i],h=J[11+i];float s=dot(p-e,h-e)/dot(h-e,h-e);if(length(p-mix(e,h,clamp(s,0.,1.)))<.075&&s>.68&&s<.76)c=vec3(.86,.40,.10);}return c;}
 if(m<3.5)return vec3(.955,.915,.84);if(m<4.5){vec3 h=HB*(p-J[2])/HS-vec3(0,.146,-.01);vec3 c=vec3(.96,.47,.07);c=mix(c,vec3(.99,.66,.16),.5+.5*sin(dot(h,normalize(vec3(.55,.8,.25)))*92.+1.));if(h.z<-.12&&h.y<-.31)c=vec3(.99,.80,.36);return c;}
 if(m<5.5){vec3 c=vec3(.70,.10,.16);float lo=q.x>0.?.055:-.035,b=q.y-lo;if(q.z>0.&&b<.2){if(b<.052&&b>.036)c=vec3(.97,.73,.27);if(b<.026&&b>.018)c=vec3(.97,.73,.27);if(b<.012)c=vec3(.93,.60,.2);}return c;}
 if(m<6.5)return vec3(.44,.23,.13);
 if(m<7.5){vec3 b=q-vec3(.212,-.075,-.03);vec3 c=vec3(.17,.33,.55);if(b.x>-.06&&b.y<.12){float y=b.y+.02;if(abs(y)<.026)c=vec3(.97,.76,.30);if(abs(abs(y)-.026)<.006)c=vec3(.86,.30,.12);if(abs(y)<.016&&fract((b.z+.5)*26.)<.45)c=vec3(.80,.24,.14);}return c;}
 if(m<8.5)return vec3(.50,.30,.15);if(m<9.5)return vec3(.95,.41,.06);if(m<10.5)return vec3(.14,.095,.09);if(m<11.5)return vec3(.47,.20,.10);return vec3(.96,.70,.18);}
void main(){vec2 uv=(vec2(gl_FragCoord.x,gl_FragCoord.y)-org)*px;float E=.46,cy=cos(yaw),sy=sin(yaw);vec3 F=vec3(0,-sin(E),-cos(E)),U=vec3(0,cos(E),-sin(E)),R=vec3(1,0,0);vec3 ro=R*uv.x+U*uv.y-F*4.;mat3 M=mat3(cy,0,-sy,0,1,0,sy,0,cy);ro=M*ro;vec3 rd=M*F;
 float t=2.2;vec2 h=vec2(1,0);bool hit=false;for(int i=0;i<150;i++){h=map(ro+rd*t);if(h.x<.0009){hit=true;break;}t+=h.x*.78;if(t>6.)break;}
 if(!hit){o=vec4(0);return;}vec3 p=ro+rd*t;if(pass==1){o=vec4(h.y/16.,fract((t-2.)/4.*255.),(t-2.)/4.,1);return;}
 vec2 e=vec2(.0012,-.0012);vec3 n=normalize(e.xyy*map(p+e.xyy).x+e.yyx*map(p+e.yyx).x+e.yxy*map(p+e.yxy).x+e.xxx*map(p+e.xxx).x);
 vec3 L=M*normalize(vec3(-.55,.82,.62));float d=dot(n,L),sh=1.;float s=.03;for(int i=0;i<26;i++){float k=map(p+n*.006+L*s).x;sh=min(sh,12.*k/s);s+=clamp(k,.015,.09);if(sh<.02||s>1.4)break;}sh=clamp(sh,0.,1.);if(h.y<1.5||h.y>9.5&&h.y<10.5)sh=max(sh,.45);
 float ao=0.;for(int i=1;i<5;i++){float r=.022*float(i*i)*.5;ao+=(r-map(p+n*r).x)/pow(1.7,float(i));}ao=clamp(1.-ao*5.5,0.,1.);
 vec3 a=paint(h.y,p);float br=vn(uv*vec2(38.,120.))*.6+vn(uv*230.)*.4;float li=smoothstep(-.08,.42,d+(br-.5)*.16)*mix(.0,1.,smoothstep(.15,.6,sh));
 vec3 shade=a*mix(vec3(.60,.52,.68),vec3(.80,.74,.84),.5+.5*n.y);shade=mix(shade,shade*vec3(.72,.62,.72),1.-ao);vec3 lit=a*vec3(1.06,1.02,.95)+.03;vec3 c=mix(shade,lit,li);c*=.965+.07*br;
 float rim=pow(1.-max(dot(n,-rd),0.),3.);c+=rim*.10*vec3(1.,.9,.75)*smoothstep(0.,.5,n.y+.3);if(h.y<1.5||h.y>11.5)c+=.10*pow(max(dot(reflect(rd,n),L),0.),14.)*sh;
 o=vec4(clamp(c,0.,1.),1);}`;
const inPage=FRAG=>{
 const V=(x,y,z)=>[x,y,z],ad=(a,b,s=1)=>a.map((v,i)=>v+b[i]*s),len=a=>Math.hypot(...a),nm=a=>a.map(v=>v/len(a)),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 // two bones reach from a to b, bending towards the pole
 const ik=(a,b,l1,l2,pole)=>{let d=ad(b,a,-1),L=Math.min(len(d),(l1+l2)*.9995);d=nm(d);const x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x));let p=ad(pole,d,-dot(pole,d));p=nm(p);return[ad(ad(a,d,x),p,h),ad(a,d,L)]};
 const rot=(yw,pt,rl)=>{const[c,s,C,S,k,l]=[Math.cos(yw),Math.sin(yw),Math.cos(pt),Math.sin(pt),Math.cos(rl),Math.sin(rl)];const Y=[[c,0,s],[0,1,0],[-s,0,c]],X=[[1,0,0],[0,C,-S],[0,S,C]],Z=[[k,-l,0],[l,k,0],[0,0,1]],m=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((t,v,i)=>t+v*B[i][j],0)));return m(m(Y,X),Z)};
 const ap=(M,v)=>M.map(r=>dot(r,v)),inv=M=>new Float32Array(M.flat()); // rows given as columns = the inverse of a rotation
 function pose(mode,u){const T=2*Math.PI,S=Math.sin,run=mode=='run',idle=mode=='idle',P={ph:u*T,run:run?1:0};
  const st=run?.36:.6,A=run?.33:.225,lift=run?.27:.105,bob=idle?.006*S(u*T):run?.045*Math.cos(2*T*(u-.43)):-.018*Math.cos(2*T*(u-.05));
  const lean=idle?0:run?.23:.055,yawP=idle?0:(run?.16:.1)*Math.cos(u*T),yawC=-yawP*1.25,hipY=(run?.735:.768)+bob,sx=idle?.018:-(run?.008:.02)*S(u*T);
  const pel=V(sx,hipY,0),TBm=rot(yawC*.75,lean,idle?-.025:.03*S(u*T)*(run?.6:1)),W=v=>ad(pel,ap(TBm,v));
  const PB=rot(yawP,0,0),hips=[-1,1].map(g=>ad(pel,ap(PB,V(g*.083,-.02,0)))),kn=[],an=[],toe=[];
  [-1,1].forEach((g,i)=>{if(idle){an.push(V(g*.098,.062,i?.035:-.02));toe.push(0);const r=ik(hips[i],an[i],.36,.37,V(g*.12,0,1));kn.push(r[0]);an[i]=r[1];return}
   const w=(u+(i?.5:0))%1;let z,y=.062,t=0;if(w<st){const s=w/st;z=A*(1-2*s);t=s<.2?-.32*(1-s/.2)*(run?.4:1):s>.62?Math.pow((s-.62)/.38,1.4)*.78:0;y+=s>.62?Math.pow((s-.62)/.38,1.4)*.075:0}else{const s=(w-st)/(1-st),e=s*s*(3-2*s);z=-A+2*A*e;y+=.075*(1-s)*(1-s)+lift*Math.pow(S(Math.PI*Math.min(1,s*1.02)),run?1.1:1.2)*(run?1.25-s*.75:1);t=.78*(1-s)*(1-s)*(run?1.5:1)-.32*s*s*(run?.4:1)}
   const r=ik(hips[i],V(g*.075+sx*.4,y,z-(run?.03:0)),.36,.37,V(g*.06,.1,1));kn.push(r[0]);an.push(r[1]);toe.push(t)});
  const chest=W(V(0,.33,0)),neck=W(V(0,.47,-.005)),head=ad(neck,V(0,.225,(run?.035:.012)));P.HB=inv(rot(yawC*-.1+(idle?.1*S(u*T):0),run?.02:-.02,idle?.05*S(u*T+1):.02*S(u*T)));
  const SH=[W(V(-.178,.40,-.005)),W(V(.178,.40,-.005))],arm=idle?0:-Math.cos(u*T); // the left arm goes with the right leg
  let hR=idle?V(-.335,1.0,.12):run?W(V(-.27,.27+.02*S(2*u*T),.2-.05*arm)):V(-.315+sx,1.02+bob,.15+.055*Math.cos(u*T)),hL,pL=V(.55,-.2,-1);
  if(idle){const a=.33*S(2*u*T);hL=ad(SH[1],V(.225+a*.42,.31-Math.abs(a)*.05,.12));pL=V(1,-.9,.1)}else{const a=(run?.8:.5)*arm*-1,fx=run?1.5:.42+.2*Math.max(0,a);const el=ap(TBm,V(.055,-.27*Math.cos(a),.27*S(a)));const e=ad(SH[1],el),f=a+fx;hL=ad(e,ap(TBm,V(run?-.055:-.01,-.25*Math.cos(f),.25*S(f))))}
  const eR=ik(SH[0],hR,.275,.265,V(-.7,-.5,-.8)),eL=ik(SH[1],hL,.275,.265,pL);hR=eR[1];hL=eL[1];
  const ax=run?nm(V(-.05,1,.42)):nm(V(-.03,1,idle?.03:.05-.09*Math.cos(u*T))),g=run?.62:(hR[1]-.02)/ax[1];P.SB=ad(hR,ax,-g);P.top=ad(hR,ax,run?1.12:idle?1.08:1.2);
  P.J=[pel,chest,head,hips[0],hips[1],kn[0],kn[1],an[0],an[1],eR[0],eL[0],hR,hL,P.top];P.TB=inv(TBm);P.SH=SH;P.toe=toe;P.fl=idle?[-.94,-.34,1]:[-.55,-.84,0];P.sway=S(u*T);P.blink=idle&&u>.86&&u<.94?1:0;return P}
 const c=document.createElement('canvas'),gl=c.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false,premultipliedAlpha:false}),sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));return x},pr=gl.createProgram();
 gl.attachShader(pr,sh(gl.VERTEX_SHADER,'#version 300 es\nvoid main(){vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1)*4.-1.;gl_Position=vec4(p,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FRAG));gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pr));gl.useProgram(pr);const U=n=>gl.getUniformLocation(pr,n);
 window.shot=(mode,u,yaw,k,who=0)=>{const P=pose(mode,u);c.width=96*k;c.height=128*k;gl.viewport(0,0,c.width,c.height);gl.uniform2f(U('org'),48*k,17*k);gl.uniform1f(U('px'),1/(52*k));gl.uniform1f(U('yaw'),yaw);gl.uniform1i(U('who'),who);for(const n of['ph','blink','sway','run'])gl.uniform1f(U(n),P[n]);gl.uniform3fv(U('J'),new Float32Array(P.J.flat()));gl.uniform3fv(U('SH'),new Float32Array(P.SH.flat()));gl.uniform2fv(U('toe'),new Float32Array(P.toe));gl.uniform3fv(U('SB'),new Float32Array(P.SB));gl.uniform3fv(U('fl'),new Float32Array(P.fl));gl.uniformMatrix3fv(U('TB'),false,P.TB);gl.uniformMatrix3fv(U('HB'),false,P.HB);
  const out=[];for(const p of[0,1]){gl.uniform1i(U('pass'),p);gl.drawArrays(gl.TRIANGLES,0,3);out.push(c.toDataURL('image/png'))}return out}};
(async()=>{const test=process.argv[2]=='test',b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
fs.mkdirSync('tw',{recursive:true});await p.evaluate(`(${inPage})(${JSON.stringify(FRAG)})`);const t0=Date.now(),dir=r=>-(Math.PI/2-r*Math.PI/4),L=[];
for(const who of[0,1]){const N=who?'w':'m';if(test){for(const[m,u,r,n]of[['idle',.1,2,'a'],['walk',.05,1,'b'],['walk',.3,0,'c'],['run',.12,0,'d'],['walk',.05,6,'e'],['run',.4,3,'f']])L.push([m,u,dir(r),4,who,N+'-test-'+n]);L.push(['idle',.1,-.12,10,who,N+'-big'])}
else{for(let r=0;r<8;r++)for(let c=0;c<24;c++)L.push([c<12?'walk':'run',(c%12)/12,dir(r),4,who,`${N}-${r}-${c}`]);for(let c=0;c<24;c++)L.push(['idle',c/24,0,4,who,`${N}-8-${c}`]);L.push(['idle',.1,-.12,16,who,N+'-big'])}}
for(const l of L){if(!test&&process.argv[2]!='new'&&fs.existsSync(`tw/${l[5]}-1.png`))continue;const q=await p.evaluate(a=>shot(...a),l.slice(0,5));q.forEach((s,i)=>fs.writeFileSync(`tw/${l[5]}-${i}.png`,Buffer.from(s.split(',')[1],'base64')))}console.log(L.length,'frames',Date.now()-t0,'ms');await b.close()})()
