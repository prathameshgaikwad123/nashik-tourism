"""Draws the illustrated Nashik-Trimbak map as SVG. Standard library, seeded, deterministic."""
import math, random, sys
R = random.Random(2027)
W, H, HZ = 2400, 1500, 250
INK='#231f45'; SKY='#cfe9f4'; LAND='#bfdc86'; LAND2='#a3cc68'; TREE='#2f9a5d'; TREE2='#58b56c'
YEL='#ffd34a'; ORG='#f47b2c'; RIV='#74c2e8'; RIVL='#b5e0f3'; WHT='#fffdf7'; CITY='#f1ebdd'; GRY='#d8d3cb'; EARTH='#c98d4e'
STN='#8d86a3'; STD='#5f587c'; STL='#b1abc2'; BLU='#3f8fd0'; PNK='#f7a8a0'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def P(pts,fill='none',sw=1.8,close=True,extra=''):
    return '<path d="M%s%s" fill="%s"%s%s/>'%('L'.join(f(x)+' '+f(y) for x,y in pts),'Z' if close else '',fill,'' if sw==1.8 else ' stroke-width="%s"'%sw,extra)
def D(d,fill='none',sw=1.8,extra=''): return '<path d="%s" fill="%s"%s%s/>'%(d,fill,'' if sw==1.8 else ' stroke-width="%s"'%sw,extra)
def C(x,y,r,fill='none',sw=1.8,ry=None): return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke-width="%s"/>'%(f(x),f(y),f(r),f(ry or r),fill,sw)
def T(x,y,s,size=17,fill=INK,w=700,anchor='middle',extra=''): return '<text x="%s" y="%s" font-size="%s" font-weight="%s" text-anchor="%s" fill="%s" stroke="none"%s>%s</text>'%(f(x),f(y),size,w,anchor,fill,extra,s)
def G(x,y,s,k=1,flip=False): return '<g transform="translate(%s %s)%s">%s</g>'%(f(x),f(y),(' scale(%s %s)'%(f(-k) if flip else k,k) if k!=1 or flip else ''),s)
def use(i,x,y,k=1,flip=False): return '<use href="#%s" transform="translate(%s %s)%s"/>'%(i,f(x),f(y),' scale(%s %s)'%(-k if flip else k,k) if k!=1 or flip else '')
def smooth(p,n=14):
    q=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for j in range(n):
            t=j/n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in(0,1)))
    return o+[p[-1]]
def dist(x,y,line): 
    m=1e9
    for (a,b),(c,d) in zip(line,line[1:]):
        l=(c-a)**2+(d-b)**2 or 1; t=max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/l)); m=min(m,math.hypot(x-a-t*(c-a),(y-b-t*(d-b))*1.5))
    return m
U=(.894,.447)
def iso(x,y,a,b): # centre of footprint -> N,E,S,W corners
    n=(x-U[0]*a/2+U[0]*b/2, y-U[1]*a/2-U[1]*b/2); e=(n[0]+U[0]*a,n[1]+U[1]*a); s=(e[0]-U[0]*b,e[1]+U[1]*b); w=(n[0]-U[0]*b,n[1]+U[1]*b); return n,e,s,w
up=lambda p,h:(p[0],p[1]-h)
lerp=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def box(x,y,a,b,h,l=WHT,r=GRY,t=WHT,z=0,sw=1.8):
    n,e,s,w=[up(q,z) for q in iso(x,y,a,b)]
    return P([w,s,up(s,h),up(w,h)],l,sw)+P([s,e,up(e,h),up(s,h)],r,sw)+P([up(n,h),up(e,h),up(s,h),up(w,h)],t,sw)
def face(p,q,u0,u1,z0,z1): a,b=lerp(p,q,u0),lerp(p,q,u1); return [up(a,z0),up(b,z0),up(b,z1),up(a,z1)]
def multi(ps,fill,sw=1.2): return '<path d="%s" fill="%s" stroke-width="%s"/>'%(''.join('M'+'L'.join(f(x)+' '+f(y) for x,y in p)+'Z' for p in ps),fill,sw)
def windows(x,y,a,b,h,fill=RIVL,door=True):
    n,e,s,w=iso(x,y,a,b); ps=[]; fl=max(1,int(h//27))
    for i in range(fl):
        z=9+i*(h-6)/fl
        for p,q,L in((w,s,a),(s,e,b)):
            k=max(1,int(L//22))
            for j in range(k):
                c=(j+.5)/k; hw=5.2/L
                if i==0 and door and j==k//2 and p is w: continue
                ps.append(face(p,q,c-hw,c+hw,z+2,z+13))
    o=multi(ps,fill)
    if door: 
        k=max(1,int(a//22)); c=(k//2+.5)/k; o+=multi([face(w,s,c-5.5/a,c+5.5/a,0,17)],ORG)
    return o
def house(x,y):
    a,b=R.choice([46,54,62,72]),R.choice([46,54,62]); t=R.random()
    wall=R.choice([WHT,WHT,WHT,'#fff1c4']); sh=R.choice([GRY,GRY,'#e6dfd2'])
    n,e,s,w=iso(x,y,a,b)
    if t<.5: # gable tiled roof
        h=R.choice([28,34,44]); rh=20; col=R.choice([YEL,YEL,ORG,'#ffe58c',YEL,'#e96a4a'])
        o=P([w,s,up(s,h),up(w,h)],wall)+P([s,e,up(e,h),lerp(up(e,h+rh),up(s,h+rh),.5),up(s,h)],sh)
        m1=lerp(up(s,h+rh),up(e,h+rh),.5); m0=lerp(up(w,h+rh),up(n,h+rh),.5)
        ov=5; A=(up(w,h-3)[0]-ov,up(w,h-3)[1]+1); B=(up(s,h-3)[0]-2,up(s,h-3)[1]+4)
        o+=P([m0,m1,up(e,h),up(n,h)],col)+P([A,B,m1,m0],col)
        ln=''.join('M%s %sL%s %s'%(f(p[0]),f(p[1]),f(q[0]),f(q[1])) for p,q in((lerp(A,B,i/6),lerp(m0,m1,i/6)) for i in range(1,6)))
        o+=D(ln,sw=1); return o+windows(x,y,a,b,h)
    h=R.choice([34,48,62,62,84,100]) ; top=R.choice([WHT,WHT,'#fff1c4',YEL,'#cfe6b0'])
    o=box(x,y,a,b,h,wall,sh,top)+P(iso(x,y-h+1,a-12,b-12),top,1)
    o+=windows(x,y,a,b,h)
    if t<.72: o+=box(x+R.choice([-8,8]),y-h-1,15,15,13,BLU,'#2f77b3',RIVL,sw=1.3) # water tank
    elif t<.86: # awning
        q=[up(w,22),up(s,22),(s[0]-9,s[1]-10),(w[0]-9,w[1]-10)]; o+=P(q,ORG)+multi([[lerp(q[0],q[1],i/6),lerp(q[0],q[1],(i+1)/6),lerp(q[3],q[2],(i+1)/6),lerp(q[3],q[2],i/6)] for i in(1,3,5)],WHT,1)
    else: # washing line
        o+=D('M%s %sq20 9 38 -2'%(f(x-18),f(y-h-14)),sw=1.1)+multi([[(x-10,y-h-11),(x-1,y-h-10),(x-1,y-h+1),(x-10,y-h)]],ORG)+multi([[(x+3,y-h-10),(x+12,y-h-12),(x+12,y-h-1),(x+3,y-h+1)]],TREE2)
    return o
def flag(x,y,h=40,c=ORG,k=1): return D('M%s %sV%s'%(f(x),f(y),f(y-h)),sw=1.8)+D('M%s %sl%s 7l%s 9z'%(f(x),f(y-h),24*k,-24*k),c,1.5)
def shik(x,y,w,h,L=STN,Rr=STD,n=7,gold=True,fl=True):
    """Nagara tower seen corner-on: light face, dark face, courses as chevrons."""
    wd=lambda t:w*(1-.8*t**1.9); lv=[i/n for i in range(n+1)]
    l=[(x-wd(t),y-h*t) for t in lv]; r=[(x+wd(t),y-h*t) for t in lv]; m=[(x,y-h*t+wd(t)*.5) for t in lv]
    o=P(l+m[::-1],L)+P(m+r[::-1],Rr)
    o+=D(''.join('M%s %sL%s %sL%s %s'%tuple(f(v) for v in l[i]+m[i]+r[i]) for i in range(1,n+1)),sw=1.3)
    o+=D(''.join('M%sL%s'%('L'.join(f(x+s*wd(t)*k)+' '+f(y-h*t+wd(t)*.5*(1-k)) for t in lv[:-1]),f(x+s*wd(1)*k)+' '+f(y-h+wd(1)*.5*(1-k))) for s in(-1,1) for k in(.5,)),sw=1)
    ty=y-h; o+=C(x,ty,w*.3,STL if L==STN else L,1.8,w*.13)
    if gold: o+=D('M%s %sc-%s -7 -4 -12 0 -20c4 8 %s 13 0 20z'%(f(x),f(ty-4),7,7),YEL,1.5)
    return o+(flag(x,ty-16,34) if fl else '')
def ishik(x,y,w,h,**k): return shik(x,y,w,h,**k)
def temple(x,y,s=1,L=STN,Rr=STD,tp=STL,porch=True):
    """Plinth, hall with stepped roof in front, sanctum tower behind."""
    o=box(0,12,170,120,12,tp,L,tp)
    o+=box(28,-16,74,74,44,L,Rr,tp,12)+shik(28,-60,58,128,L,Rr)
    for dx,dy in((-22,0),(80,2)): o+=''  
    o+=box(-24,18,72,72,34,L,Rr,tp,12)
    n,e,q,w=[up(p,12) for p in iso(-24,18,72,72)]
    o+=multi([face(w,q,.36,.64,0,25)],YEL)+multi([face(w,q,.1,.24,5,24),face(w,q,.76,.9,5,24),face(q,e,.15,.35,5,24),face(q,e,.6,.8,5,24)],INK)
    for i in range(4):
        d=74-i*17; o+=box(-24,18,d,d,8,L,Rr,tp,46+i*8,1.4)
    o+=D('M-24 -72c-6 -6 -3 -10 0 -17c3 7 6 11 0 17z',YEL,1.5)
    return G(x,y,o,s)
def smalltemple(x,y,L=WHT,Rr=GRY,s=1,fl=True):
    o=box(0,6,60,60,6,tp:=WHT,GRY,tp)+box(0,0,44,44,26,L,Rr,L,6)+shik(0,-32,34,66,L,Rr,5,True,fl)
    n,e,q,w=[up(p,6) for p in iso(0,0,44,44)]; return G(x,y,o+multi([face(w,q,.34,.66,0,19)],ORG),s)
def tank(x,y,w,steps=5,col=WHT):
    o=''
    for i in range(steps):
        ww=w-i*w*.085; yy=y+i*6
        o+=P([(x,yy-ww/2),(x+ww,yy),(x,yy+ww/2),(x-ww,yy)],[col,'#f4d9a4'][i%2],1.5)
    ww=w-steps*w*.085; yy=y+steps*6-2
    o+=P([(x,yy-ww/2),(x+ww,yy),(x,yy+ww/2),(x-ww,yy)],RIV)
    o+=D(''.join('M%s %sq8 -5 16 0t16 0'%(f(x+dx),f(yy+dy)) for dx,dy in((-ww*.5,2),(ww*.2,-ww*.12),(-ww*.1,ww*.24),(-ww*.12,-ww*.22),(ww*.4,4))),sw=1.3,extra=' stroke="#fff"')
    return o,ww,yy
def umbrella(x,y,c=ORG): return D('M%s %sV%s'%(f(x),f(y),f(y-26)))+D('M%s %sq20 -26 40 0q-7 -5 -13.300 0q-7 -5 -13.300 0q-7 -5 -13.400 0z'%(f(x-20),f(y-22)),c,1.6)
def tent(x,y,c=WHT,d='#e9dfcd',s=1,fl=True):
    o=P([(-34,0),(0,17),(0,-9),(-8,-40),(-34,-22)],c)+P([(0,17),(34,0),(34,-22),(-8,-40),(0,-9)],d)+P([(-22,5),(-10,12),(-13,-13)],ORG,1.4)
    return G(x,y,o+(flag(-8,-40,24,ORG,.7) if fl else ''),s)
def hill(x,y,w,h,layers=4,cap=LAND2,steep=.45):
    """Sahyadri mesa: stacked flat-topped terraces with a basalt cliff under each."""
    o=''; r=random.Random(int(x*7+w)); 
    for i in range(layers):
        t=i/layers; ww=w*(1-t*steep*1.45); yy=y-h*t; dh=h/layers
        top=[(x+math.cos(a)*ww*(1+r.uniform(-.06,.06)),yy-dh+math.sin(a)*ww*.3) for a in [k*math.pi/9 for k in range(18)]]
        bot=[(px+ (px-x)*.07,py+dh) for px,py in top[0:10]]
        o+=P(smooth(bot,3)+smooth(top[0:10],3)[::-1],EARTH if i%2==0 else '#b57740')+D(''.join('M%s %sl%s %s'%(f(px),f(py+4),f((px-x)*.03),f(dh*.55)) for px,py in top[1:9]),sw=1.1)
        o+=P(smooth(top+[top[0]],3),[LAND2,cap][i%2])
    return o,(x,y-h)
def vine(x,y,n=6,m=9):
    o=P(iso(x,y,m*21+16,n*24+10),'#d8b069')
    N=iso(x,y,m*21,n*24)[0]
    for i in range(n):
        for j in range(m):
            px=N[0]-U[0]*(i+.5)*24+U[0]*(j+.5)*21; py=N[1]+U[1]*(i+.5)*24+U[1]*(j+.5)*21
            o+=use('vn',px,py)
    return o
def field(x,y,a,b,c,ln): 
    n,e,s,w=iso(x,y,a,b); k=int(a//14)
    return P([n,e,s,w],c,1.5)+D(''.join('M%s %sL%s %s'%tuple(f(v) for v in lerp(n,e,i/k)+lerp(w,s,i/k)) for i in range(1,k)),sw=1.2,extra=' stroke="%s"'%ln)

# ---------- symbols
defs=[]
def sym(i,s): defs.append('<g id="%s">%s</g>'%(i,s))
def person(i,body,leg=INK,skin='#c98a5e',hair=INK,extra='',robe=False):
    b=(D('M-5.500 -20Q0 -24 5.500 -20L7.500 -1H-7.500z',body,1.4) if robe else D('M-3 -9L-4 0M3 -9L4.500 0',sw=2.6,extra=' stroke="%s"'%leg)+D('M-5.500 -20Q0 -24 5.500 -20L6 -8H-6z',body,1.4))
    sym(i,b+C(0,-26,4.8,skin,1.3)+D('M-4.900 -26.500a4.900 4.900 0 0 1 9.800 0q-5 -3 -9.800 0z',hair,1)+extra)
arm=lambda c:D('M5 -18l7 -8',sw=2.6,extra=' stroke="%s"'%c)
person('p0',WHT,BLU); person('p1',YEL,INK,extra=arm('#c98a5e')); person('p2',ORG,robe=True)
person('p3',TREE2,WHT); person('p4','#e4574c',robe=True,extra=C(0,-34,6,YEL,1.3,4)); person('p5',BLU,INK,extra=D('M7 -19h7v10h-7z',YEL,1.2))
person('p6',ORG,robe=True,hair='#f4f0e6',extra=D('M-3.500 -24q3.500 9 7 0z','#f4f0e6',1)+D('M11 0V-34',sw=1.8)+D('M7 -40v5h8v-5M11 -42v8',sw=1.4))
person('p11',ORG,robe=True,hair='#f4f0e6',extra=D('M-3.500 -24q3.500 9 7 0z','#f4f0e6',1)+D('M11 0V-34',sw=2.2)+D('M-1.500 -29v-3M1.500 -29v-3',sw=1,extra=' stroke="#e4574c"'))
person('p7',PNK,robe=True,hair=PNK); person('p8',WHT,WHT,extra=D('M-5 -29q5 -6 10 0z',ORG,1.2))
person('p9',ORG,robe=True,extra=D('M9 0V-52',sw=1.6)+D('M9 -52l22 7l-22 9z',ORG,1.4))
person('p10','#b7a4e0',INK,extra=arm('#c98a5e'))
sym('bather',D('M-8 1q8 -14 16 0z','#c98a5e',1.4)+C(0,-10,4.6,'#c98a5e',1.3)+D('M-4.700 -10.500a4.700 4.700 0 0 1 9.400 0z',INK,1)+D('M-13 2q6.500 4 13 0t13 0',sw=1.3,extra=' stroke="#fff"'))
sym('diya',C(0,2,9,TREE2,1.2,4.5)+D('M-5 0q5 7 10 0z',ORG,1.2)+D('M0 0q-3 -4 0 -8q3 4 0 8z',YEL,1))
for i,(c,c2) in enumerate(((TREE,TREE2),(TREE2,'#8acb7c'),(TREE,'#1f7f4b'))):
    sym('t%d'%i,D('M0 0V-18',sw=4)+D('M-17 -16c-12 -4 -9 -19 0 -20c0 -13 16 -17 22 -8c12 -3 17 11 10 18c5 9 -6 15 -13 11c-6 5 -14 4 -19 -1z',c)+D('M-9 -28q3 -5 7 -3M3 -35q5 -3 8 2M4 -20q5 1 7 -4',sw=1.5,extra=' stroke="%s"'%c2))
sym('palm',D('M0 0q5 -20 1 -44',sw=4)+D('M1 -44q-20 -9 -26 8q14 -9 26 -8q-10 -20 -24 -14q13 0 24 14q5 -21 22 -14q-15 2 -22 14q19 -8 25 9q-12 -11 -25 -9z',TREE,1.5))
sym('vn',D('M-8 2c-4 -9 1 -14 7 -13c7 -3 12 4 9 13z',TREE,1.3)+C(-1,-2,1.8,'#6b4bb0',.8)+C(3,-4,1.8,'#6b4bb0',.8))
def bus(c,l=74,n=5):
    o=box(0,0,l,26,27,c,c,WHT,5); nn,e,s,w=[up(p,5) for p in iso(0,0,l,26)]
    o+=multi([face(w,s,(i+.18)/n,(i+.85)/n,12,22) for i in range(n)]+[face(s,e,.12,.88,11,23)],RIVL)
    for t in(.2,.78): 
        p=lerp(w,s,t); o+=C(p[0],p[1]+5,5.5,INK,1,6)
    return o
sym('bus',bus(ORG)); sym('bus2',bus(BLU)); sym('car',bus(YEL,40,2)); sym('car2',bus(WHT,40,2)); sym('car3',bus('#e4574c',40,2))
sym('rick',box(0,0,30,20,10,YEL,YEL,YEL,4)+D('M-12 -14q2 -18 16 -14l12 8v10',TREE,1.5)+C(-6,4,4,INK)+C(9,4,4,INK))
sym('boat',D('M-30 -4q30 12 60 -4l-9 13h-42z',ORG)+D('M-14 0q14 5 28 0',sw=1.3))
sym('bird',D('M-14 0q7 -9 14 0q7 -9 14 0q-7 -3 -13 5q-6 -8 -15 -5z',WHT,1.4))
sym('cloud',D('M-60 10q-4 -14 14 -14q6 -18 28 -12q14 -14 32 -1q20 -6 26 10q22 0 18 17z',WHT))

# ---------- lines on the ground
river=smooth([(262,830),(400,745),(470,640),(600,560),(760,500),(930,520),(1040,585),(1200,560),(1330,600),(1420,720),(1470,870),(1620,965),(1830,985),(2030,1030),(2230,1100),(2420,1150)])
roads={
 'mumbai':[(700,1520),(820,1390),(960,1330),(1080,1190),(1190,1030),(1290,930)],
 'pune':[(2230,1520),(2010,1400),(1800,1300),(1620,1130),(1450,990),(1290,930)],
 'dhule':[(2420,590),(2190,640),(1960,660),(1780,770),(1640,800),(1500,800)],
 'sambhaji':[(2420,880),(2230,905),(2060,890),(1900,900),(1760,850),(1640,800)],
 'peth':[(1190,256),(1210,350),(1290,450),(1400,560),(1500,610),(1640,800)],
 'dindori':[(1590,256),(1560,350),(1600,450),(1500,610)],
 'gangapur':[(535,692),(640,690),(800,660),(960,690),(1100,720),(1200,820),(1290,930)],
 'trimbak':[(330,930),(520,900),(700,880),(900,890),(1080,940),(1290,930)],
 'ghoti':[(260,1520),(330,1370),(290,1200),(350,1060),(330,930)],
 'jawhar':[(-20,1010),(100,980),(210,950),(330,930)],
 'saputara':[(690,256),(610,350),(570,470),(530,700),(440,830),(330,930)],
}
S={k:smooth(v) for k,v in roads.items()}
rail=[(1380,1520),(2420,1000)]
LM=[ # x,y,rx,ry kept clear of town
 (330,690,200,150),(200,850,150,105),(250,400,330,190),(590,1120,190,150),(760,480,190,110),(830,790,240,115),(1030,630,115,130),
 (1450,750,290,185),(1690,625,170,130),(1850,520,110,75),(1270,740,80,65),(1980,825,235,160),(1130,850,140,85),(1935,1215,230,130),
 (1000,1180,0,0),(890,1190,190,150),(2110,420,290,120),(1535,1170,130,95),(1290,930,50,30)]
def free(x,y,pad=0,rp=0):
    if y<HZ+45 or dist(x,y,river)<62+pad or dist(x,y,rail)<44+pad: return False
    if any(dist(x,y,l)<44+rp for l in S.values()): return False
    return all(rx==0 or ((x-a)/(rx+pad))**2+((y-b)/(ry+pad))**2>1 for a,b,rx,ry in LM)
city=lambda x,y:((x-1500)/640)**2+((y-830)/400)**2
trim=lambda x,y:((x-330)/270)**2+((y-860)/215)**2
g=[]; items=[]; add=lambda y,s:items.append((y,s))
# sky, far hills
g.append('<rect x="-900" y="-900" width="4200" height="1500" fill="%s" stroke="none"/>'%SKY)
g.append(''.join(C(1040,175,r,c,0) for r,c in((92,'#ffe48a'),(66,YEL)))+''.join(D('M%s %sL%s %s'%tuple(f(v) for v in(1040+math.cos(a)*104,175+math.sin(a)*104,1040+math.cos(a)*(124+8*(i%2)),175+math.sin(a)*(124+8*(i%2)))),sw=3,extra=' stroke="%s"'%ORG) for i in range(24) for a in[i*math.pi/12]))
for k,(c,yy,amp) in enumerate((('#a9d0c0',205,52),('#93c79a',232,38))):
    pts=[(-900,420),(-900,yy)]; x=-900; r=random.Random(5+k)
    while x<3300: # flat-topped Deccan skyline
        up_=yy-r.uniform(.4,1)*amp; w=r.uniform(70,190); pts+=[(x+30,yy),(x+58,up_),(x+58+w,up_+r.uniform(-5,5)),(x+92+w,yy)]; x+=w+r.uniform(110,210)
    g.append(P(pts+[(3300,420)],c))
g.append('<rect x="-900" y="%d" width="4200" height="2200" fill="%s"/>'%(HZ,LAND))
for x,y,k in((560,110,1),(1420,95,.9),(1860,150,1.1),(2230,80,.8),(-200,140,1)): g.append(use('cloud',x,y,k))
for x,y in((1200,150),(1240,130),(1660,170),(1700,150),(780,190)): g.append(use('bird',x,y,.8))
# fields
for x,y,a,b,c,l in[(500,1330,170,120,'#e7d47a','#c5ab4c'),(700,1240,90,110,'#a3cc68','#6fae4e'),(150,1180,150,110,'#a3cc68','#6fae4e'),(130,1390,130,140,'#e7d47a','#c5ab4c'),(1130,1420,170,120,'#a3cc68','#6fae4e'),(2280,1330,160,150,'#e7d47a','#c5ab4c'),(2270,770,150,110,'#a3cc68','#6fae4e'),(940,370,140,100,'#e7d47a','#c5ab4c'),(1420,390,120,90,'#a3cc68','#6fae4e'),(1790,350,110,90,'#e7d47a','#c5ab4c'),(660,1000,0,0,'',''),(2100,1430,0,0,'','')]:
    if a: g.append(field(x,y,a,b,c,l)); LM.append((x,y,(a+b)*.46,(a+b)*.24))
blob=lambda cx,cy,rx,ry,s:smooth([(cx+math.cos(a)*rx*(1+.05*math.sin(5*a+s)),cy+math.sin(a)*ry*(1+.05*math.cos(4*a+s))) for a in[i*math.pi/14 for i in range(29)]],4)
g.append(P(blob(1500,830,690,430,1),CITY,1.8)); g.append(P(blob(330,860,290,225,2),CITY,1.8))
# river
line=lambda p:'M'+'L'.join(f(x)+' '+f(y) for x,y in p)
g.append(D(line(river),sw=66)); g.append(D(line(river),sw=62,extra=' stroke="#fff4d3"')); g.append(D(line(river),sw=48,extra=' stroke="%s"'%INK)); g.append(D(line(river),sw=44.5,extra=' stroke="%s"'%RIV))
lake=blob(750,480,165,78,4); g.append(P(lake,'#fff4d3')+P(blob(750,482,150,66,4),RIV)); g.append(D(line(river[60:75]),sw=44,extra=' stroke="%s"'%RIV))
rr=random.Random(3); g.append(D(''.join('M%s %sq7 -5 14 0t14 0'%(f(x+rr.uniform(-14,-2)),f(y+rr.uniform(-9,9))) for x,y in river[3::5]),sw=1.5,extra=' stroke="#fff"'))
# roads
for k,l in S.items():
    g.append(D(line(l),sw=32 if k not in('ghoti','jawhar','saputara') else 25))
for k,l in S.items():
    g.append(D(line(l),sw=28 if k not in('ghoti','jawhar','saputara') else 21.5,extra=' stroke="#fff"'))
for k,l in S.items(): g.append(D(line(l),sw=2,extra=' stroke="#e3a92f" stroke-dasharray="11 11"'))
g.append(C(1290,930,36,WHT,1.8,20)+C(1290,930,17,TREE2,1.8,9)); add(931,smalltemple(1290,928,YEL,'#e9b73a',.42))
# railway
g.append(D(line(rail),sw=26)+D(line(rail),sw=22.5,extra=' stroke="#d9c7a6"')+D(line(rail),sw=16,extra=' stroke-dasharray="4 8" stroke="#8a6a4a"')); 
for o in(-5,5): g.append(D(line([(a,b+o) for a,b in rail]),sw=1.8))
# ---------- landmarks
h,(hx,hy)=hill(250,455,250,190,5,steep=.42); add(300,h+flag(hx+10,hy-4,40)+''.join(use('t%d'%(i%3),hx-90+i*31,hy+26-(i%2)*17,.7) for i in range(7) if i not in(3,))+smalltemple(hx+66,hy+2,STN,STD,.45,False)
  +D('M196 452q26 -26 0 -44t26 -44t-8 -40t30 -38',sw=6)+D('M196 452q26 -26 0 -44t26 -44t-8 -40t30 -38',sw=3,extra=' stroke="#fff4d3"'))
add(740,temple(345,690,1.18))
o,ww,yy=tank(195,860,128,5); 
ar=''
for s in(-1,1): # arcade along the two back edges
    p,q=((195-134,858),(195,858-67)) if s<0 else ((195,858-67),(195+134,858))
    ar+=P([p,q,up(q,30),up(p,30)],[WHT,GRY][s>0])+multi([face(p,q,(i+.2)/6,(i+.8)/6,3,21) for i in range(6)],INK)
    d=(0,-12); ar+=P([up(p,28),up(q,28),(q[0],q[1]-44),(p[0]+s*0,p[1]-44)],YEL)
add(845,ar+o+smalltemple(195,yy-2,WHT,GRY,.5)+''.join(use('bather',195+a,yy+b,.85) for a,b in((-52,4),(-30,17),(38,14),(56,-2),(14,28),(-14,-24),(28,-20))))
h,(hx,hy)=hill(590,1190,165,130,4); add(1150,h+smalltemple(hx+14,hy-2,ORG,'#d8621c',.55)+use('t0',hx-45,hy+4,.8)+use('t1',hx+66,hy+5,.7))
# dam wall across the lake's lower end
def dam():
    o=''
    p,q=(880,560),(930,470); o+=P([p,q,up(q,30),up(p,30)],GRY)+P([up(p,30),up(q,30),(q[0]+16,q[1]-24),(p[0]+16,p[1]-24)],WHT)+P([(p[0]+16,p[1]-24),(q[0]+16,q[1]-24),(q[0]+40,q[1]+10),(p[0]+40,p[1]+12)],WHT)
    for i in range(4): a=lerp((896,536),(946,446),(i+.2)/4); b=lerp((896,536),(946,446),(i+.75)/4); c=lerp((920,572),(970,480),(i+.75)/4); d=lerp((920,572),(970,480),(i+.2)/4); o+=P([a,b,c,d],RIVL,1.4)
    return o
add(560,dam()); add(470,use('boat',720,478,.8)); add(500,use('boat',800,505,.6,True))
# Someshwar falls
fx,fy=1040,590; add(612,D('M%d %dl-22 -26l16 -18l34 8l30 -12l26 20l22 6l-6 26l-18 10v26l-28 16l-34 -8l-26 6z'%(fx-40,fy),EARTH)+D('M%d %dq26 -10 48 0l8 44q-32 14 -62 0z'%(fx-18,fy-20),WHT)+D('M%d %dl-3 40m16 -44v46m15 -45l4 44'%(fx-6,fy-22),sw=1.8,extra=' stroke="%s"'%RIV)+''.join(C(fx-30+i*13,fy+28+(i%2)*5,9,WHT,1.4,6) for i in range(7)))
add(790,vine(790,790,6,9)); add(800,box(955,745,74,50,34,YEL,'#eab83a',WHT)+windows(955,745,74,50,34)+G(948,712,D('M-12 0V-22q12 -12 24 0V0z',ORG)))
# Ramkund
o,ww,yy=tank(1440,705,205,6); add(690,o)
for a,b in((-88,6),(-60,24),(-34,-16),(-14,32),(10,8),(30,-26),(48,24),(74,4),(92,-6),(-6,-38),(20,46),(-40,46),(-112,-4),(62,-18),(-68,-14),(0,-10)): add(yy+b,use('bather',1440+a,yy+b,1,a%3==0))
for a,b in((-28,12),(40,2),(-78,-2),(12,24),(80,14),(-12,-22)): add(yy+b,use('diya',1440+a,yy+b,1))
for x,y,c in((1290,690,ORG),(1330,755,YEL),(1385,793,ORG),(1560,762,YEL),(1605,722,ORG),(1330,652,WHT),(1500,790,WHT)): add(y,umbrella(x,y,c))
add(620,smalltemple(1440,612,WHT,GRY,.95)); add(640,smalltemple(1360,642,ORG,'#d8621c',.7)); add(645,smalltemple(1525,648,STN,STD,.75))
add(700,temple(1700,665,1.02)); add(530,use('t0',1815,515,2)+use('t0',1893,520,2.1)+use('t1',1853,500,1.8)+smalltemple(1852,540,YEL,'#e9b73a',.72))
add(790,smalltemple(1262,775,STL,STN,1.1)+G(1206,800,D('M-14 0V-36h28V0M-14 -36L0 -46L14 -36z',WHT)+D('M-8 -10q0 -18 8 -18t8 18z',YEL)))
# Sadhugram
r=random.Random(9)
for j in range(4):
    for i in range(6):
        x=1980+(i-2.5)*64+(j%2)*30-15; y=722+j*46
        if ((x-1980)/215)**2+((y-790)/120)**2<1.05 and dist(x,y,S['sambhaji'])>38 and dist(x,y,S['dhule'])>46: add(y,tent(x,y,[WHT,YEL,WHT,'#ffb98a'][(i+j)%4],['#e9dfcd','#e9b73a','#e9dfcd',ORG][(i+j)%4],1,(i+j)%2==0))
add(858,P([(1880,866),(1880,806),(1892,806),(1892,866)],ORG)+P([(2006,866),(2006,806),(2018,806),(2018,866)],ORG)+D('M1870 806q79 -44 158 0v-16q-79 -44 -158 0z',YEL)+flag(1949,770,30))
# Mela bus stand
add(842,box(1130,838,150,70,8,GRY,GRY,WHT)+''.join(D('M%d %dv-34'%(x,y)) for x,y in((1072,842),(1130,872),(1188,842)))+P(iso(1130,796,150,70),YEL)+multi([[lerp(*iso(1130,796,150,70)[:2],i/8),lerp(*iso(1130,796,150,70)[:2],(i+1)/8),lerp(iso(1130,796,150,70)[3],iso(1130,796,150,70)[2],(i+1)/8),lerp(iso(1130,796,150,70)[3],iso(1130,796,150,70)[2],i/8)] for i in(1,3,5,7)],WHT,1.3)); add(890,use('bus',1068,888,.95)); add(905,use('bus2',1160,898,.95))
# Station: long hall facing the platform, train on the line
def train(x0,n,c):
    for i in range(n):
        x=x0+i*92; y=1520-.5*(x-1380)-2; q=box(x,y,24,98,30,c if i else ORG,c if i else ORG,WHT,5); nn,e,s,w=[up(p,5) for p in iso(x,y,24,98)]
        add(y+4,q+multi([face(s,e,(k+.2)/5,(k+.8)/5,13,24) for k in range(5)],RIVL))
train(1590,5,BLU); train(2210,2,BLU)
def station():
    o=box(0,0,64,210,44,WHT,GRY,YEL); n,e,s,w=iso(0,0,64,210)
    o+=multi([face(s,e,(k+.22)/9,(k+.78)/9,0 if k==5 else 8,28) for k in range(9)],RIVL)
    p=s; o+=box(p[0]+22,p[1]-12,44,44,58,'#f6b04a',ORG,YEL)
    return o
add(1200,G(1880,1185,station())); 
# Caves
h,(hx,hy)=hill(890,1240,170,125,4); cv=''.join(D('M%d %dv-20q9 -14 18 0v20z'%(x,y),INK,1.4) for x,y in((800,1236),(828,1244),(858,1249),(890,1251),(922,1249),(954,1243),(982,1234)))+''.join(D('M%d %dl-3 -16'%(x,y),sw=1.4) for x,y in((846,1246),(908,1250)))
add(1215,h+cv+use('t2',hx,hy+4,1)+use('t0',hx+60,hy+6,.8)+use('t1',hx-62,hy+8,.8))
add(1330,C(715,1322,46,WHT,1.8,17)+D('M680 1318a35 33 0 0 1 70 0z',WHT)+P([(706,1286),(724,1286),(724,1276),(706,1276)],YEL)+D('M715 1276v-20')); LM.append((715,1310,70,45))
# Airport
a=iso(2150,440,360,46); add(330,P(iso(2110,425,420,150),LAND2)+P(a,'#77728c')+D('M%s %sL%s %s'%tuple(f(v) for v in lerp(a[0],a[3],.5)+lerp(a[1],a[2],.5)),sw=3,extra=' stroke="#fff" stroke-dasharray="20 16"')
 +box(2020,470,130,44,28,WHT,GRY,RIVL)+windows(2020,470,130,44,28,door=False)+box(1950,425,20,20,60,WHT,GRY,WHT)+box(1950,365,30,30,14,RIVL,BLU,ORG))
add(420,G(2195,425,D('M-64 -22l-12 -26l12 -3l20 18z',ORG)+D('M-70 -24Q-60 -34 -40 -28L46 12q18 10 6 18q-10 5 -26 -2L-58 -14q-10 -4 -12 -10z',WHT)+D('M-10 -4l26 -40l12 4l-6 44zM-14 2l-44 26l6 8l58 -20z',WHT)+D('M20 6l22 10M-40 -20l46 20',sw=2.4,extra=' stroke="%s" stroke-dasharray="4 5"'%BLU)))
# Muktidham-ish bazaar block: market
for i,(x,y) in enumerate(((1470,1130),(1535,1160),(1600,1192),(1480,1195),(1545,1227))): add(y,box(x,y,48,34,14,EARTH,EARTH,[ORG,YEL,TREE2][i%3])+''.join(D('M%s %sv-28'%(f(p[0]),f(p[1]-14)),sw=1.5) for p in iso(x,y,48,34)[1:])+P(iso(x,y-40,58,44),[YEL,ORG,WHT,PNK,TREE2][i]))
# parking areas on the ground: inner lots
LOT={'mumbai':(1010,1052),'pune':(1760,1120),'dhule':(1850,628),'sambhaji':(2130,945),'peth':(1330,372),'gangapur':(930,610),'trimbak':(1130,1010)}
LOT={'mumbai':(1100,1040),'pune':(1690,1055),'dhule':(1870,585),'sambhaji':(2130,960)}
# town
STEP=78; cells=[]
for i in range(-30,60):
    for j in range(-30,60):
        x=1500+(i-j)*STEP*.5*1.06; y=830+(i+j)*STEP*.25*1.06
        cells.append((x,y,i,j))
nb=0
for x,y,i,j in cells:
    c,t=city(x,y),trim(x,y)
    if c>1 and t>1: 
        continue
    if not free(x,y,2,0): continue
    k=c if c<1 else t
    if R.random()<.10+.3*max(0,k-.55): add(y,use('t%d'%R.randrange(3),x,y+8,1.05)); continue
    if (i%2 and j%2 and R.random()<.55): 
        add(y,use('t%d'%R.randrange(3),x+R.uniform(-9,9),y+6,.85)); continue
    add(y,house(x,y)); nb+=1
for _ in range(2600): # countryside trees
    x,y=R.uniform(-60,2460),R.uniform(HZ+20,1520)
    if city(x,y)<1.12 or trim(x,y)<1.12 or not free(x,y,8,-4): continue
    if R.random()<.33: add(y,use(R.choice(['t0','t1','t2','t0','palm']),x,y,round(R.uniform(.8,1.25),2)))
# people on the roads, thickest near the two bathing places
def walkers(k,n,lo=0,hi=1,who=('p0','p1','p2','p3','p4','p5','p7','p8','p10'),spread=17):
    l=S[k]
    for _ in range(n):
        q=l[int(R.uniform(lo,hi)*(len(l)-1))]; x=q[0]+R.uniform(-spread,spread); y=q[1]+R.uniform(-9,14); add(y,use(R.choice(who),x,y,round(R.uniform(.92,1.12),2),R.random()<.5))
for k in('mumbai','pune','gangapur','trimbak'): walkers(k,34,.35,1); walkers(k,7,.05,.35)
for k in('peth','dindori','dhule','sambhaji'): walkers(k,26,.45,1); walkers(k,6,.08,.4)
for k in('ghoti','jawhar','saputara'): walkers(k,16,.3,1)
walkers('trimbak',22,0,.25)
l=S['sambhaji']; # akhada procession from the camp
for i in range(26): q=l[int(len(l)*.52+i*1.15)] if int(len(l)*.52+i*1.15)<len(l) else l[-1]; add(q[1]+(i%3)*9-6,use(['p11','p2','p9'][i%3],q[0]+(i%2)*8,q[1]+(i%3)*9-6,1.12,True))
for cx,cy,rx,ry,n in((1440,712,222,125,85),(195,870,158,92,38),(345,760,130,40,20),(1700,745,130,32,22),(1980,850,190,40,26),(1535,1180,110,60,24),(1840,1270,110,34,20),(1130,905,110,30,18),(890,1290,130,20,8)):
    for _ in range(n):
        a=R.uniform(0,2*math.pi); m=R.uniform(.96,1.14) if n in(85,38) else R.uniform(.2,1); x,y=cx+math.cos(a)*rx*m,cy+math.sin(a)*ry*m
        if n==85 and (abs(x-cx)/200+abs(y-cy)/100)<1.04: continue
        add(y,use('p%d'%R.choice([0,1,2,3,4,5,6 if x<650 else 11,7,8,10,2,4]),x,y,round(R.uniform(.95,1.15),2),R.random()<.5))
for k,s,t in(('mumbai','car',.12),('mumbai','bus',.42),('mumbai','car3',.62),('pune','bus2',.2),('pune','car2',.42),('pune','rick',.68),('trimbak','bus',.42),('trimbak','car',.6),('trimbak','car2',.3),('gangapur','car3',.3),('gangapur','rick',.6),('dhule','bus',.22),('dhule','car',.42),('sambhaji','bus2',.2),('peth','car2',.25),('dindori','car3',.4),('ghoti','bus',.4),('jawhar','car',.35),('saputara','car2',.45)):
    q=S[k][int(t*(len(S[k])-1))]; add(q[1]+7,use(s,q[0],q[1]+3,.85))
add(980,use('boat',1660,975)); add(1010,use('boat',1900,1000,1,True)); add(565,use('boat',1205,566,.8))
# outer edge: thick cut of earth, as on a relief model
items.sort(key=lambda t:t[0]); body=''.join(s for _,s in items)
def bubble(x,y,lines,tip=1):
    w=max(len(s) for s in lines)*9.1+30; h=len(lines)*21+18
    o='<rect x="%s" y="%s" width="%s" height="%s" rx="16" fill="%s"/>'%(f(x-w/2),f(y-h),f(w),f(h),WHT)+D('M%s %sl%s 17l%s -17'%(f(x-9),f(y-1),f(tip*5),f(18-tip*5)),WHT)
    return o+''.join(T(x,y-h+25+i*21,s,16.5,INK,700) for i,s in enumerate(lines))
bub=[(610,655,['The Godavari begins','up on Brahmagiri!']),(1375,912,['Snan first,','breakfast after.']),(2010,668,['Welcome to','our akhada!']),(1500,1085,['Misal? Two plates!']),(2090,1240,['Pick a meeting','point first!']),(1010,1105,['Caves next?']),(100,760,['Hold my hand','at the steps.']),(1690,905,['Godavari Mata','ki jai!']),(1120,772,['Bus is here!']),(930,850,['This way','to Trimbak'])]
g.append(body); g.append('<g id="bub">'+''.join(bubble(*b) for b in bub)+'</g>')
svg='<defs>%s</defs>'%''.join(defs)+''.join(g)
paths={k:line(v[::1]) for k,v in S.items()}
if __name__=='__main__':
    import json
    open('art.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" stroke="%s" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" font-family="Montserrat,sans-serif">%s</svg>'%(W,H,INK,svg))
    json.dump(paths,open('paths.json','w')); print(nb,'houses',len(items),'items',len(svg)//1024,'KB')
