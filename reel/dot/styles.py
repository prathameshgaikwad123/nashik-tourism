"""Three modern scores for the same film (100 BPM, 50 beats): funk, afro, hiphop.  python3 dot/styles.py funk|afro|hiphop
All synthesised, original, no samples; fixed seed. Film marks: drop at beat 16, silence at 36, last hit at 44."""
import sys,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
ST=sys.argv[1];SR=48000;B=.6;N=SR*30;rg=np.random.default_rng(5)
t=lambda d:np.arange(int(d*SR))/SR
flt=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
lp=lambda x,f,o=2:flt(x,f,'low',o);hp=lambda x,f,o=2:flt(x,f,'high',o);bp=lambda x,a,b,o=2:flt(x,[a,b],'band',o)
nz=lambda n:rg.standard_normal(n);norm=lambda x:x/(np.abs(x).max()+1e-9);nf=lambda m:440*2**((m-69)/12)
def fade(x,a=.002,r=.012):
    n=len(x);i=np.arange(n);return x*np.minimum(1,i/(a*SR))*np.minimum(1,(n-1-i)/(r*SR))
saw=lambda f,T,p=0:2*((f*T+p)%1)-1
def sweep(x,cs,T,tau):            # a filter that closes: blend from bright to dark copies
    y=[lp(x,c) for c in cs];u=np.clip((1-np.exp(-T/tau))*(len(cs)-1),0,len(cs)-1.001);i=u.astype(int);w=u-i;Y=np.stack(y);k=np.arange(len(T));return Y[i,k]*(1-w)+Y[i+1,k]*w
# ---------------- drums
def kick(p=50,d=.34,cl=.35):
    T=t(d);ph=2*np.pi*np.cumsum(p+210*np.exp(-T/.012)+55*np.exp(-T/.05))/SR;return fade(norm(np.tanh(2.4*np.sin(ph)*np.exp(-T/.13))+cl*bp(nz(len(T)),1800,8000)*np.exp(-T/.0035)),.0004)
def snare(d=.26,b=.12):
    T=t(d);return fade(norm(.7*np.sin(2*np.pi*(188+70*np.exp(-T/.01))*T)*np.exp(-T/.055)+.35*np.sin(2*np.pi*332*T)*np.exp(-T/.04)+.9*bp(nz(len(T)),1300,10000)*np.exp(-T/b)*(.55+.45*np.exp(-T/.01))),.0004)
def clap(d=.3):
    T=t(d);e=sum(np.where(T>=o,np.exp(-(T-o)/(.005 if k<3 else .07)),0) for k,o in enumerate((0,.010,.021,.030)));return fade(norm(bp(nz(len(T)),950,5200)*e),.0004)
def snap():T=t(.16);return fade(norm(bp(nz(len(T)),1700,3600)*np.exp(-T/.018)+.5*np.sin(2*np.pi*2350*T)*np.exp(-T/.008)),.0004)
def hat(d=.05,c=.018):T=t(d);x=sum(np.sign(np.sin(2*np.pi*f*T)) for f in(3170,4210,5380,6740,8120))*.18+nz(len(T))*.8;return fade(norm(hp(x,7800,4)*np.exp(-T/c)),.0004)
def shk(d=.09):T=t(d);return fade(norm(bp(nz(len(T)),5200,12500)*np.minimum(1,T/.022)*np.exp(-np.maximum(0,T-.022)/.02)))
def rim():T=t(.07);return fade(norm(np.sin(2*np.pi*1720*T)*np.exp(-T/.008)+.8*np.sin(2*np.pi*640*T)*np.exp(-T/.014)+.3*bp(nz(len(T)),2000,7000)*np.exp(-T/.004)),.0003)
def conga(f):T=t(.24);return fade(norm(np.sin(2*np.pi*np.cumsum(f*(1+.18*np.exp(-T/.012)))/SR)*np.exp(-T/.075)+.4*np.sin(2*np.pi*f*1.9*T)*np.exp(-T/.03)+.25*bp(nz(len(T)),900,4000)*np.exp(-T/.005)),.0004)
def crash(d=1.6):T=t(d);x=sum(np.sin(2*np.pi*f*T+p) for f,p in zip(rg.uniform(3200,13500,60),rg.uniform(0,6,60)))/8+nz(len(T))*.7;return fade(norm(hp(x,3800)*np.exp(-T/.42)),.001,.1)
# ---------------- tuned
def bassf(f,d):                   # finger-funk synth bass
    T=t(d);x=.7*saw(f,T)+.5*np.sign(np.sin(2*np.pi*f*T))+.9*np.sin(2*np.pi*f*T);return fade(norm(np.tanh(1.7*sweep(x,(2600,1500,800,420),T,.055))*np.exp(-T/(d*1.6))),.003,.018)
def b808(f,d,g=0):                # long, driven sub that still speaks on a phone
    T=t(d);F=f*(1+1.6*np.exp(-T/.013))*2**(g*np.clip((T-d*.45)/(d*.3),0,1)/12);s=np.sin(2*np.pi*np.cumsum(F)/SR);return fade(norm(np.tanh(3.1*s*np.exp(-T/(d*.75)))+.18*np.tanh(9*s)*np.exp(-T/.12)),.001,.03)
def log(f,d=.42):                 # hollow wooden bass drum of amapiano
    T=t(d);F=f*(1+.55*np.exp(-T/.02));ph=2*np.pi*np.cumsum(F)/SR;return fade(norm(np.tanh(2.1*np.sin(ph+1.5*np.exp(-T/.05)*np.sin(2*ph))*np.exp(-T/.17))),.001,.03)
def rhodes(f,d=1.5):
    T=t(d);return fade(norm(np.sin(2*np.pi*f*T+1.5*np.exp(-T/.35)*np.sin(2*np.pi*f*T))*np.exp(-T/.8)+.22*np.sin(2*np.pi*f*T+.9*np.sin(2*np.pi*14*f*T))*np.exp(-T/.05)),.002,.05)
def brass(f,d):
    T=t(d);x=sum(saw(f*(1+q)*(1-.018*np.exp(-T/.018)),T,p) for q,p in((-.007,0),(-.0025,.3),(.003,.6),(.0075,.8)));a=np.minimum(1,T/.014);y=lp(x,900)*(1-a)+sweep(x,(4600,3000,2100),T,.10)*a;return fade(norm(np.tanh(.5*y)),.006,.045)
def chick(f):
    P=int(SR/f);n=int(.09*SR);x=np.zeros(n);x[:P]=nz(P);a=np.zeros(P+2);a[0]=1;a[P]=-.47;a[P+1]=-.47;return fade(norm(bp(lfilter([1],a,x),700,5200)*np.exp(-np.arange(n)/SR/.026)),.0005,.01)
def kal(f,d=.8):T=t(d);return fade(norm(np.sin(2*np.pi*f*T)*np.exp(-T/.26)+.3*np.sin(2*np.pi*2*f*T)*np.exp(-T/.10)+.22*np.sin(2*np.pi*5.42*f*T)*np.exp(-T/.03)+.12*bp(nz(len(T)),1500,6000)*np.exp(-T/.003)),.0006,.05)
def fbell(f,d=1.4):T=t(d);return fade(norm(np.sin(2*np.pi*f*T+2.2*np.exp(-T/.16)*np.sin(2*np.pi*3.5*f*T))*np.exp(-T/.42)+.35*np.sin(2*np.pi*2*f*T)*np.exp(-T/.2)),.0008,.1)
def vox(f,d):                     # a sung "ah" cut short, the way pop producers chop a voice
    T=t(d);F=f*(1-.06*np.exp(-T/.03))*(1+.006*np.sin(2*np.pi*5.5*T)*np.clip((T-.1)/.1,0,1));ph=np.cumsum(F)/SR;x=sum((2*((ph*(1+q)+p)%1)-1) for q,p in((0,0),(.004,.4),(-.005,.7)));y=1.*bp(x,620,900)+.8*bp(x,1050,1350)+.38*bp(x,2500,3100)+.15*bp(x,3400,4200)+.25*lp(x,350);return fade(norm(y),.014,.05)
def pad(f,d):T=t(d);x=sum(saw(f*(1+q),T,rg.uniform()) for q in(-.009,-.004,0,.0045,.010));return fade(norm(lp(x,1500)),.10,.18)
# ---------------- desk
Z=N+SR*4;bus={k:np.zeros((Z,2)) for k in('dr','bs','mu','pd')};send=np.zeros((Z,2));KS=[]
def put(b,x,beat,g,pan=0,rev=.1,ms=0):
    s=max(0,int(round(beat*B*SR+ms*48)));e=min(Z,s+len(x));y=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)[:e-s]*g*1.414;bus[b][s:e]+=y;send[s:e]+=y*rev
memo={}
def one(k,fn,n=4):
    if k not in memo:memo[k]=[fn() for _ in range(n)]
    return memo[k][rg.integers(n)]
hum=lambda a=3:rg.uniform(0,a)
def Kk(b,g=1.):put('dr',one('k',lambda:kick(),1),b,.80*g,0,.0);KS.append(b)
def Sn(b,g=1.):put('dr',one('s',snare),b,.62*g,.03,.14);put('dr',one('c',clap),b,.34*g,-.1,.2,4)
def Cp(b,g=1.):put('dr',one('c',clap),b,.46*g,-.2,.22);put('dr',one('c',clap),b,.40*g,.25,.22,7)
def Sp(b,g=1.):put('dr',one('sn',snap),b,.62*g,-.15,.3);put('dr',one('sn',snap),b,.3*g,.3,.3,9)
def Hh(b,g=1.,p=.25):put('dr',one('h',hat),b,.40*g*rg.uniform(.85,1.1),p,.03,hum())
def Oh(b,g=1.):put('dr',one('o',lambda:hat(.26,.09)),b,.34*g,.3,.06)
def Sh(b,g=1.):put('dr',one('sh',shk),b,.46*g*rg.uniform(.85,1.1),-.35,.05,hum())
def Rm(b,g=1.):put('dr',one('r',rim,2),b,.55*g,.2,.22)
def Cg(b,f,g=1.):put('dr',one(f'cg{f}',lambda:conga(f),2),b,.34*g,-.3 if f>250 else .35,.15,hum(4))
def Cr(b,g=1.):put('dr',one('cr',crash,2),b,.24*g,0,.2)
def fill(a,b,g0=.4,g1=1.,s=.125):
    k=np.arange(a,b-1e-6,s);[put('dr',one('s',snare),x,(.18+.26*(g0+(g1-g0)*i/len(k))),(-.2,.2)[i%2],.12) for i,x in enumerate(k)]
def riser(a,b,g=1.):T=t((b-a)*B);u=T/T[-1];x=bp(nz(len(T)),700,11000)*u**2.4+.25*np.sin(2*np.pi*np.cumsum(300*8**u)/SR)*u**2;put('pd',fade(norm(x),.02,.004),a,.16*g,0,.15)
def down(b,g=1.):T=t(.7);put('dr',fade(np.sin(2*np.pi*np.cumsum(38+120*np.exp(-T/.09))/SR)*np.exp(-T/.25)),b,.6*g,0,.1)
CH={'funk':[(41,(57,60,64,67)),(43,(59,62,65,69)),(40,(55,59,62,67)),(45,(55,60,64,67))],                 # Fmaj7 G9 Em7 Am7
    'afro':[(45,(60,64,67,71)),(41,(60,64,67,69)),(48,(59,64,67,74)),(43,(59,62,67,69))],               # Am9 Fmaj9 Cmaj9 G6
    'hiphop':[(41,(56,60,63,67)),(37,(56,60,63,65)),(44,(55,60,63,67)),(39,(55,58,62,65))]}[ST]          # Fm9 Dbmaj9 Abmaj7 Eb9
HK={'funk':[[(0,76),(3,79),(6,76),(8,81),(11,79),(14,76)],[(0,79),(3,74),(6,79),(8,83),(11,81),(14,79)],[(0,76),(3,79),(6,76),(8,83),(11,81),(14,79)],[(0,81),(2,81),(4,84),(8,81),(11,79),(14,76)]],
    'afro':[[(0,76),(2,79),(5,76),(7,74),(10,76),(13,72)],[(0,74),(2,76),(5,72),(7,69),(10,72),(13,74)],[(0,76),(2,79),(5,81),(7,79),(10,76),(13,74)],[(0,74),(2,76),(5,74),(7,71),(10,74),(13,79)]],
    'hiphop':[[(0,80),(3,79),(6,75),(10,80),(12,79)],[(0,77),(3,75),(6,72),(10,77),(12,80)],[(0,80),(3,79),(6,75),(10,84),(12,82)],[(0,79),(3,77),(6,74),(10,77),(12,75)]]}[ST]
def comp(b,i,g=1.,full=1):
    r,ch=CH[i%4]
    if ST=='funk':
        for s in(2,3,6,10,11,14):[put('mu',one(f'ch{m}',lambda m=m:chick(nf(m+12)),2),b+s/4,.17*g,-.45,.08,k*4) for k,m in enumerate(ch[1:])]
        for s,L in((0,.5),(6,.3),(10,.5)):[put('mu',rhodes(nf(m),L*B+.25),b+s/4,.15*g,(-.2,.1,.25,-.05)[k],.14,k*3) for k,m in enumerate(ch)]
    elif ST=='afro':
        for s in(0,3,8,11):[put('mu',rhodes(nf(m),.55),b+s/4,.15*g,(-.3,.0,.3,.1)[k],.2,k*6) for k,m in enumerate(ch)]
        if full:[put('pd',pad(nf(m),4*B),b,.055*g,(-.6,.6,-.2,.3)[k],.35) for k,m in enumerate(ch)]
    else:
        [put('mu',rhodes(nf(m),2.),b,.17*g,(-.3,.1,.3,0)[k],.3,k*12) for k,m in enumerate(ch)]
        if full:[put('pd',pad(nf(m),4*B),b,.05*g,(-.6,.6,-.2,.3)[k],.35) for k,m in enumerate(ch)]
def low(b,i,g=1.,n=16):
    r=CH[i%4][0]
    if ST=='funk':P=[(0,0,.42),(3,0,.2),(4,12,.18),(6,7,.25),(7,10,.2),(8,0,.42),(11,12,.2),(12,7,.25),(14,10,.2),(15,11,.18)];[put('bs',bassf(nf(r+o-0),L*B*1.5),b+s/4,.50*g) for s,o,L in P if s<n]
    elif ST=='afro':P=[(0,0),(3,0),(6,7),(7,12),(10,0),(12,-2),(14,7)];[put('bs',log(nf(r+o)),b+s/4,.62*g,0,.05) for s,o in P if s<n]
    else:P=[(0,0,1.9,0),(6,0,.8,0),(10,0,1.,0),(14,12,.5,-12)];[put('bs',b808(nf(r-0),L*B,q) if o==0 else b808(nf(r+o),L*B,q),b+s/4,.62*g) for s,o,L,q in P if s<n]
def beat(b,g=1.,full=1,n=16):
    for s in range(n):
        x=b+s/4
        if ST=='funk':
            if s in(0,6,8,10) and full or s in(0,8):Kk(x,g)
            if s in(4,12):Sn(x,g)
            if s in(7,15) and full:put('dr',one('s',snare),x,.10*g,.05,.05)
            Hh(x,g*(1. if s%4==2 else .55 if s%2==0 else .38))
            if s in(2,10) and full:Oh(x+.0,g*.8)
        elif ST=='afro':
            if s in(0,4,8,12):Kk(x,g*.85)
            if s in(3,6,12):Rm(x,g)
            if s in(6,14):Sp(x,g*.8)
            Sh(x,g*(1. if s%4==2 else .6 if s%2==0 else .42))
            if full and s in(2,5,9,13,15):Cg(x,{2:310,5:310,9:205,13:310,15:205}[s],g*.8)
        else:
            if s in(0,6,10):Kk(x,g)
            if s in(4,12):Cp(x,g);put('dr',one('s',snare),x,.36*g,0,.12)
            if s%2==0 or s in(7,15):Hh(x,g*(.95 if s%4==0 else .7))
            if full and s in(11,):[Hh(x+k/12,g*.6,.35) for k in range(3)]
            if full and s==14:[Hh(x+k/16,g*(.4+.12*k),-.3) for k in range(4)]
def note(b,m,L=.3,g=1.):
    if ST=='funk':put('mu',brass(nf(m-12),L*B),b,.24*g,-.2,.13);put('mu',brass(nf(m),L*B),b,.15*g,.25,.16,5);put('mu',rhodes(nf(m),.6),b,.09*g,0,.15)
    elif ST=='afro':put('mu',vox(nf(m-12),L*B*1.1),b,.21*g,.12,.25);put('mu',kal(nf(m)),b,.27*g,-.2,.22);put('mu',kal(nf(m+12),.4),b,.07*g,.35,.3)
    else:put('mu',fbell(nf(m)),b,.24*g,-.15,.28);put('mu',fbell(nf(m-12)),b,.12*g,.25,.28,6);put('mu',kal(nf(m),.5),b,.10*g,0,.2)
hook=lambda b,i,g=1.,n=16:[note(b+s/4,m,.42 if s%4==0 else .28,g) for s,m in HK[i%4] if s<n]
def stab(b,i,g=1.,L=.35):
    r,ch=CH[i%4];Kk(b,g);down(b,.5*g);Cr(b,.7*g);(Sn if ST=='funk' else Cp)(b,.9*g)
    for k,m in enumerate(ch):
        x=brass(nf(m),L*B) if ST=='funk' else vox(nf(m),L*B+.06) if ST=='afro' else fbell(nf(m+12),.9);put('mu',x,b,.17*g,(-.5,.2,.5,-.1)[k],.25)
        put('mu',rhodes(nf(m),.8),b,.12*g,(.3,-.3,.1,-.1)[k],.2)
    put('bs',{'funk':lambda:bassf(nf(r),L*B*1.5),'afro':lambda:log(nf(r)),'hiphop':lambda:b808(nf(r),max(.35,L*B*1.6))}[ST](),b,.6*g)
# ---------------- score (beats of the film)
TOPS=[m for _,m in HK[0]]
# 0-4 the question: snaps and a small phrase that ends upwards
Kk(0,.9);down(0,.4);[Sp(b,1.) for b in(1,2)];[(note(b,m,.24,.95)) for b,m in zip((0,.5,1,1.5,2,2.5),{'funk':(76,76,79,76,81,83),'afro':(76,76,79,76,81,83),'hiphop':(75,75,79,75,80,82)}[ST])];comp(0,0,.7,0);[(Hh if ST!='afro' else Sh)(b,.7) for b in np.arange(.5,3,.5)]
put('bs',{'funk':lambda:bassf(nf(CH[0][0]),.5),'afro':lambda:log(nf(CH[0][0])),'hiphop':lambda:b808(nf(CH[0][0]),1.)}[ST](),0,.5);T=t(.3);put('mu',fade(np.sin(2*np.pi*np.cumsum(1500*np.exp(-T/.13)+160)/SR)*np.exp(-T/.2)),3,.16,0,.2);Kk(3.5,.9);riser(2.6,4,.8)
# 4-12 four pictures
for i,b in enumerate((4,8)):beat(b,.86,0 if i==0 else 1);low(b,i,.86);comp(b,i,.8,0)
[Cr(b,.6) for b in(4,8)];[note(b,m,.28,.85) for b,m in((4.5,TOPS[0]),(5,TOPS[1]),(5.5,TOPS[3]))]
[put('mu',kal(nf(m)),6.5+k*.125,.2,-.5+k*.14,.25) for k,m in enumerate({'hiphop':(68,72,75,79,80,84,87)}.get(ST,(69,72,76,79,81,84,88)))]
[(note(8+k*.5,m,.3,1.1),(Cp if ST!='funk' else Sn)(8+k*.5,.35)) for k,m in enumerate({'hiphop':(72,75,79,84)}.get(ST,(72,76,79,84)))]
[put('mu',rhodes(nf(m),1.2),10+k*.125,.13,-.6+k*.15,.4) for k,m in enumerate({'hiphop':(60,63,67,70,72,75,79,82)}.get(ST,(60,64,67,71,72,76,79,83)))]
# 12-16 all in one place, three calls, a breath
stab(12.5,2,.85);stab(13,2,.8);beat(12,.6,0,8);riser(12.8,14,.9);[stab(b,i,1.05,.34) for b,i in((14,0),(14.5,1),(15,3))];fill(15.25,15.75,.4,1.);riser(14.6,15.94,1.)
# 16-24 the drop
down(16,1.);Cr(16,1.2)
for i,b in enumerate((16,20)):beat(b);low(b,i);comp(b,i);hook(b,i)
Cr(20,.8);fill(23.5,24,.4,1.)
# 24-28 three taps, then everything again
Cr(24,.8);[(note(b,m,.3,1.1),Kk(b,.8),Sp(b,.9)) for b,m in((24,TOPS[0]),(24.5,TOPS[1]),(25,TOPS[3]))];[(Hh if ST!='afro' else Sh)(b,.8) for b in np.arange(24.25,26,.25)];comp(24,2,.9,1);low(24,2,.8,5);fill(25.5,26,.4,.9)
Cr(26,.8);beat(26,1.,1,8);low(26,3,1.,8);comp(26,3,.9,0);[note(26+s/4,m,.28) for s,m in HK[3] if s<8]
# 28-32 one, two, three, and two it is
[stab(b,i,1.,.34) for b,i in((28,0),(28.5,1),(29,3),(29.5,1))];beat(30,1.,1,8);low(30,1,1.,8);comp(30,1,.9,0);[note(b,m,.24,.9) for b,m in((30,TOPS[1]),(30.5,TOPS[3]),(31,TOPS[1]))];fill(31.5,32,.4,1.)
# 32-36 the ghat: half as many drums, twice as wide
Cr(32,1.1);down(32,1.);comp(32,2,1.25,1);[(put('pd',pad(nf(m),4*B),32,.07,p,.5)) for m,p in((CH[2][1][0]+12,-.7),(CH[2][1][2]+12,.7))];Kk(32);Kk(33.5,.8);Kk(34);(Sn if ST=='funk' else Cp)(33);(Sn if ST=='funk' else Cp)(35);low(32,2,1.,3);low(34,3,1.,3);[note(b,m,.7,1.15) for b,m in zip((32,32.75,33,34,34.75),[m for _,m in HK[2]][:5])];[(Hh if ST!='afro' else Sh)(b,.6) for b in np.arange(32.5,35.5,.5)];riser(34.4,35.95,1.1);fill(35.25,35.9,.3,1.)
# 36-40 stop
stab(36,0,1.25,.22);[Sp(b,.9) for b in(37,37.5,38)];[note(b,m,.2,.75) for b,m in((37,TOPS[0]),(37.5,TOPS[0]),(38,TOPS[1]))];Cp(38.5,.9);Kk(39,.8);Kk(39.5,.9);fill(39,39.9,.3,1.);riser(38.6,39.94,1.)
# 40-44 home
Cr(40,1.);down(40,.8);beat(40,1.06);low(40,0,1.05);comp(40,0);hook(40,0,1.05,12);fill(43,43.75,.4,1.);[Kk(b,.9) for b in(41,43)]
stab(44,2,1.35,.55);Cr(44,1.2);down(44,1.1);[put('mu',rhodes(nf(m),2.6),44,.15,p,.5) for m,p in zip(CH[2][1],(-.5,.5,-.2,.2))];note(44,{'funk':84,'afro':84,'hiphop':84}[ST],.8,1.2);[put('mu',kal(nf(m),1.),44.5+k*.25,.13,-.4+k*.3,.5) for k,m in enumerate({'hiphop':(80,84,87)}.get(ST,(79,83,88)))]
# ---------------- glue
L=int(1.3*SR);T=np.arange(L)/SR;ir=np.stack([hp(lp(nz(L),8500,1),260,1)*np.exp(-T/.22) for _ in'LR'],1);ir/=np.sqrt((ir**2).sum(0));wet=np.stack([hp(fftconvolve(send[:,c],ir[:,c])[:Z],240) for c in(0,1)],1)
dk=np.ones(Z)
for b in KS:
    s=int(b*B*SR);T=t(.26);e=min(Z,s+len(T));dk[s:e]=np.minimum(dk[s:e],1-.62*np.exp(-T[:e-s]/.085))
dk=dk[:,None];mu=np.stack([hp(bus['mu'][:,c],190) for c in(0,1)],1);pd_=np.stack([hp(bus['pd'][:,c],230) for c in(0,1)],1);bs=bus['bs'];gr=np.stack([bp(bs[:,c],180,1400) for c in(0,1)],1)
mix=1.05*bus['dr']+(.62*bs+.75*np.tanh(2.2*gr))*(.35+.65*dk)+1.5*mu*(.62+.38*dk)+1.6*pd_*(.2+.8*dk)+.85*wet*(.4+.6*dk);mix=mix[:N]
bt=np.arange(N)/SR/B;mix*=np.interp(bt,[0,4,12,15.95,16,35.95,36,40,50],[.80,.76,.80,.84,1.06,1.06,1.04,1.10,1.10])[:,None];mix=np.stack([hp(mix[:,c],30) for c in(0,1)],1)
# tone: bring the five bands to the balance of a modern pop master, at most 9 dB either way, one smooth curve
EDGE=[30,150,400,1500,5000,14000];MID=[70,245,775,2740,8370];GOAL=[-4.2,-7.5,-6.2,-10.5,-14.5];a,b_=int(9.6*SR),int(21.6*SR);G=np.zeros(5)
for _ in range(3):
    F=np.abs(np.fft.rfft(mix[a:b_].mean(1)))**2;f=np.fft.rfftfreq(b_-a,1/SR);P=np.array([F[(f>=p)&(f<q)].sum() for p,q in zip(EDGE,EDGE[1:])]);P=10*np.log10(P/P.sum());g=np.clip(np.array(GOAL)-P,-9,9);g=np.clip(G+g,-9,9)-G;G+=g
    X=np.fft.rfft(mix,axis=0);fx=np.maximum(1,np.fft.rfftfreq(len(mix),1/SR));mix=np.fft.irfft(X*10**(np.interp(np.log(fx),np.log(MID),g)/20)[:,None],len(mix),axis=0)
print('tone dB',G.round(1));mix/=np.percentile(np.abs(mix),99.85);mix=np.tanh(1.12*mix)*.82;mix[-SR//2:]*=np.linspace(1,0,SR//2)[:,None]
w=wave.open(f'renders/score-{ST}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes());w.close()
m=mix.mean(1);F=np.abs(np.fft.rfft(m[int(9.6*SR):int(14.4*SR)]))**2;f=np.fft.rfftfreq(int(14.4*SR)-int(9.6*SR),1/SR);db=lambda x:round(float(10*np.log10(x+1e-12)),1)
print(ST,'balance',{k:db(F[(f>=a)&(f<b)].sum()/F.sum()) for k,(a,b) in dict(low=(30,150),lowmid=(150,400),mid=(400,1500),pres=(1500,5000),air=(5000,14000)).items()},'rms: intro',db((m[:int(2.4*SR)]**2).mean()),'before',db((m[int(3*SR):int(8*SR)]**2).mean()),'drop',db((m[int(9.6*SR):int(14.4*SR)]**2).mean()),'stop',db((m[int(21.95*SR):int(22.15*SR)]**2).mean()))
