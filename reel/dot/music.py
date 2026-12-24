"""Original score for "The Dot": a Nashik dhol-tasha groove, written hit by hit to the film. 100 BPM, 50 beats, 30 s.
Everything is synthesised here from drum, string and bell models; no samples, no loops. Fixed random seed: same output every time."""
import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
SR=48000;B=.6;N=int(SR*30);rg=np.random.default_rng(11)
def t(d):return np.arange(int(d*SR))/SR
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def hp(x,a,o=2):return sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def nz(n):return rg.standard_normal(n)
def norm(x):return x/np.abs(x).max()
# ---------------------------------------------------------------- instruments (mono one-shots)
def dhol_lo(f0=66,d=.62):                       # the deep skin of the big barrel, struck with a curved stick
    T=t(d);f=f0*(1+.85*np.exp(-T/.018)+.12*np.exp(-T/.09));ph=2*np.pi*np.cumsum(f)/SR
    x=np.sin(ph)*np.exp(-T/.20)+.55*np.sin(1.59*ph+.4)*np.exp(-T/.085)+.34*np.sin(2.14*ph+1)*np.exp(-T/.055)+.2*np.sin(2.92*ph)*np.exp(-T/.035)
    x+=.75*bp(nz(len(T)),700,3200)*np.exp(-T/.006)+.22*bp(nz(len(T)),180,700)*np.exp(-T/.04);return norm(np.tanh(1.9*x))
def dhol_hi(f0=215,d=.3):                       # the tight skin
    T=t(d);f=f0*(1+.22*np.exp(-T/.01));ph=2*np.pi*np.cumsum(f)/SR
    x=sum(a*np.sin(r*ph+q)*np.exp(-T/c) for r,a,c,q in((1,.8,.06,0),(1.59,.7,.05,.5),(2.14,.55,.04,1),(2.65,.4,.03,2),(3.5,.3,.022,1.2)))
    x+=.9*bp(nz(len(T)),1500,6500)*np.exp(-T/.007);return norm(np.tanh(1.6*x))
def tasha(f0=430,d=.2,ring=1.):                 # copper kettle drum with thin canes: dry, metallic, very fast
    T=t(d);ph=2*np.pi*f0*(1+.1*np.exp(-T/.006))*T
    x=sum(a*np.sin(r*ph+q)*np.exp(-T/(c*ring)) for r,a,c,q in((1,.55,.034,0),(1.59,.6,.03,.7),(2.3,.5,.028,1.4),(2.92,.45,.024,.2),(4.1,.35,.018,2.2),(5.4,.25,.014,.9)))
    x+=1.1*bp(nz(len(T)),2300,9500)*np.exp(-T/.016)+.5*bp(nz(len(T)),5000,14000)*np.exp(-T/.004);return norm(np.tanh(1.5*x))
def zanj(d=1.1,dec=.34):                        # brass cymbals
    T=t(d);fr=rg.uniform(2600,11500,46);x=sum(np.sin(2*np.pi*f*T+rg.uniform(0,6))*np.exp(-T/(dec*rg.uniform(.5,1.3))) for f in fr)/9
    x+=.8*hp(nz(len(T)),4200)*np.exp(-T/(dec*.6));x*=1-np.exp(-T/.0015);return norm(x)
def clap(d=.35):
    T=t(d);e=np.zeros_like(T)
    for k,o in enumerate((0,.009,.019,.028)):e+=np.where(T>=o,np.exp(-(T-o)/(.006 if k<3 else .075)),0)*(.8 if k<3 else 1)
    return norm(bp(nz(len(T)),850,3600)*e)
def kick(d=.4):
    T=t(d);ph=2*np.pi*np.cumsum(47+150*np.exp(-T/.021)+40*np.exp(-T/.07))/SR;return norm(np.tanh(2.2*np.sin(ph)*np.exp(-T/.13))+.25*bp(nz(len(T)),2000,7000)*np.exp(-T/.003))
def pluck(f,d=.9,br=.5,dec=.996):               # one-string tuntuna: Karplus-Strong with a small gourd body
    P=SR/f;n=int(d*SR);D=int(P-.5);fr=P-.5-D;ex=nz(D+2);ex=lp(ex,1800+br*9000,1);ex-=ex.mean();x=np.zeros(n);x[:len(ex)]=ex
    a=np.zeros(D+3);a[0]=1;k=dec;a[D]=-k*.5*(1-fr);a[D+1]=-k*.5;a[D+2]=-k*.5*fr;y=lfilter([1],a,x)
    y=y+.5*bp(y,280,520)+.4*bp(y,900,1500);return norm(y*np.minimum(1,(n-np.arange(n))/(.03*SR)))
def mar(f,d=.7):                                # wooden bar, soft mallet
    T=t(d);return norm(np.sin(2*np.pi*f*T)*np.exp(-T/.20)+.35*np.sin(2*np.pi*3.93*f*T)*np.exp(-T/.05)+.12*np.sin(2*np.pi*9.2*f*T)*np.exp(-T/.018)+.1*bp(nz(len(T)),900,4000)*np.exp(-T/.004))
def lead(f,d,cut=3800):                         # warm, reedy stab: three detuned voices with a small scoop into the note
    T=t(d+.12);x=0
    for dt,am in((-.006,.8),(0,1),(.0065,.8)):
        ph=np.cumsum(f*(1+dt)*(1-.035*np.exp(-T/.022))*(1+.004*np.sin(2*np.pi*5.6*T)*np.clip((T-.12)/.1,0,1)))/SR;s=2*(ph%1)-1;x=x+am*(.65*s+.35*np.sign(np.sin(2*np.pi*ph)))
    x=lp(x,cut,2)+.55*bp(x,1050,1500)+.35*bp(x,2300,3100);e=np.minimum(1,T/.008)*np.where(T<d,.72+.28*np.exp(-T/.09),np.exp(-(T-d)/.035)*.72);return norm(x*e)
def bass(f,d):
    T=t(d);ph=2*np.pi*f*T;x=np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph)+.16*np.sin(4*ph);return norm(np.tanh(1.8*x)*np.minimum(1,T/.006)*np.exp(-T/(d*.9))*np.minimum(1,(d-T)/.02))
def bell(f=587,d=3.4):
    T=t(d);return norm(sum(a*np.sin(2*np.pi*f*r*T+q)*np.exp(-T/c) for r,a,c,q in((.5,.5,1.6,0),(1,1,1.25,.2),(1.002,.5,1.2,1),(1.19,.4,.8,.6),(1.5,.35,.7,2),(2,.55,.6,.1),(2.74,.35,.35,1),(3.76,.25,.2,2),(5.2,.18,.11,1)))+.12*bp(nz(len(T)),2500,8000)*np.exp(-T/.005))
# ---------------------------------------------------------------- mixing desk
bus={k:np.zeros((N+SR*4,2)) for k in('drum','perc','bass','mel','fx')};send=np.zeros((N+SR*4,2))
def put(b,x,beat,g=1.,pan=0.,rev=.15,ms=0):
    s=int(round(beat*B*SR+ms*SR/1000));x=x if x.ndim==1 else x
    if s<0:x=x[-s:];s=0
    L=np.cos((pan+1)*np.pi/4)*1.414;R=np.sin((pan+1)*np.pi/4)*1.414;y=np.stack([x*L,x*R],1)*g;e=min(len(bus[b]),s+len(y));bus[b][s:e]+=y[:e-s];send[s:e]+=y[:e-s]*rev
DL=[dhol_lo(rg.uniform(62,71)) for _ in range(7)];DH=[dhol_hi(rg.uniform(195,235)) for _ in range(6)];TA=[tasha(rg.uniform(395,470)) for _ in range(8)];Z=[zanj() for _ in range(3)];ZS=[zanj(.3,.07) for _ in range(3)];CL=[clap() for _ in range(4)];KI=kick()
# a pathak: several players, never quite together, spread across the street
def Dl(b,g=1.):
    for i in range(4):put('drum',DL[rg.integers(7)],b,g*(.52 if i else .74),(-.45,.45,-.15,.2)[i],.16,0 if i==0 else rg.uniform(1,11))
def Dh(b,g=1.):
    for i in range(3):put('drum',DH[rg.integers(6)],b,g*(.30 if i else .4),(.3,-.4,.55)[i],.16,0 if i==0 else rg.uniform(1,9))
def Ta(b,g=1.):
    for i in range(3):put('perc',TA[rg.integers(8)],b,g*(.17 if i else .26),(-.3,.5,-.6)[i],.14,0 if i==0 else rg.uniform(1,7))
def roll(a,b,g0=.35,g1=1.,step=.125):
    k=np.arange(a,b-1e-6,step)
    for i,x in enumerate(k):Ta(x,(g0+(g1-g0)*(i/max(1,len(k)-1))**1.3)*(1 if i%2==0 else .72))
def Zj(b,g=1.,s=0):put('perc',(ZS if s else Z)[rg.integers(3)],b,g*.24,rg.uniform(-.4,.4),.3)
def Cl(b,g=1.):put('perc',CL[rg.integers(4)],b,g*.42,-.12,.25);put('perc',CL[rg.integers(4)],b,g*.3,.25,.25,6)
def Ki(b,g=1.):put('drum',KI,b,g*.85,0,.03);KICKS.append(b*B)
KICKS=[]
def hit(b,g=1.):Ki(b,g);Dl(b,g*1.05);Dh(b,g*.7);Zj(b,g);Ta(b,g*1.1)
nf=lambda m:440*2**((m-69)/12);D4,E4,F4,A4,B4,D5,E5,F5,A5,B5,D6,E6,F6=62,64,66,69,71,74,76,78,81,83,86,88,90
def Pl(b,m,g=1.,d=.8,oct_=1):
    put('mel',pluck(nf(m),d,.7),b,g*.34,-.22,.24);put('mel',pluck(nf(m)*1.003,d,.4),b,g*.22,.3,.24,7)
    if oct_:put('mel',mar(nf(m)),b,g*.2,.08,.22)
def Le(b,m,L=.22,g=1.):put('mel',lead(nf(m),L*B),b,g*.155,-.18,.2);put('mel',lead(nf(m-12),L*B,2400),b,g*.10,.22,.2)
def Ba(b,m,L=.7,g=1.):put('bass',bass(nf(m),L*B),b,g*.42,0,0)
def chord(b,ms,g=1.,L=.35):
    for i,m in enumerate(ms):Le(b,m,L,g*.62);put('mel',pluck(nf(m),1.4,.8),b,g*.2,(-.5,.0,.5,.25)[i%4],.35)
# one bar of the Nashik groove, in sixteenths: deep skin 3-3-2, tight skin between, canes running over the top
def groove(b0,b1,g=1.,full=1,four=1):
    b=b0
    while b<b1-1e-6:
        s=int(round((b-b0)*4))%16
        if s in(0,3,6,8,11,14):Dl(b,g*(1. if s in(0,8) else .78))
        if s in(2,5,10,13,15) and full:Dh(b,g*.75)
        Ta(b,g*({0:1,3:.95,6:.95,8:1,11:.95,14:.9}.get(s,.42 if s%2 else .55)))
        if four and s%4==0:Ki(b,g*.9)
        if s in(4,12):Cl(b,g)
        if full and s%4==2:Zj(b,g*.42,1)
        b+=.25
CH=[(38,(D5,F5,A5)),(35,(B4,D5,F5)),(43,(B4,D5,71+8)),(45,(A4,76,78+3))]
RF=[[(0,A4),(3,B4),(6,D5),(8,E5),(10,D5),(12,B4),(14,A4)],[(0,F5),(3,E5),(6,D5),(8,B4),(11,D5),(14,E5)],[(0,D5),(3,E5),(6,F5),(8,A5),(10,F5),(12,E5),(14,D5)],[(0,E5),(3,D5),(6,E5),(8,F5),(10,E5),(12,D5),(14,B4)]]
def low(b,root,g=1.):
    for s,L in((0,.6),(3,.5),(6,.4),(8,.6),(11,.5),(14,.4)):Ba(b+s/4,root,L,g*(1 if s in(0,8) else .8))
def riff(b,i,g=1.,ld=1):
    for s,m in RF[i%4]:
        Pl(b+s/4,m,g,.6)
        if ld:Le(b+s/4,m,.24 if s%2 else .3,g)
# ---------------------------------------------------------------- the score, in beats
# 0-4 "रविवारी कुठे जायचं?" spoken by the string, answered by one drum
hit(0,.9);[Pl(b,m,1.15,.9) for b,m in((0,D5),(.25,D5),(.5,E5),(1,D5),(1.5,F5),(2,E5),(2.5,A5),(3,B5))]
for b in np.arange(.25,3,.25):Ta(b,.55 if (b*4)%2==0 else .34)
Dl(1.5,.8);Dl(2.5,.8);Cl(1,.8);Cl(2,.8);Dl(2,.6);Ba(0,38,.9);Ba(1.5,38,.6);Ba(2.5,45,.6)
T=t(.36);put('fx',np.sin(2*np.pi*np.cumsum(1250*np.exp(-T/.22)+130)/SR)*np.minimum(1,T/.01)*np.exp(-T/.25),3,.16,0,.3);Dl(3.5,.9);roll(3.5,4,.4,.95)
# 4-12 four words, four little pictures
groove(4,12,.86,1,1);low(4,38,.9);low(8,43,.9)
for b in(4,6,8,10):hit(b,.95)
T=t(.9);put('fx',hp(nz(len(T)),5200)*np.exp(-T/.35)*(.6+.4*np.sin(2*np.pi*17*T)),4.5,.05,.2,.2);[Pl(b,m,.95,.5) for b,m in((4.5,A4),(4.75,B4),(5,D5),(5.25,B4),(5.5,D5),(5.75,E5))]
[Pl(6.25+i*.125,m,.8,.5) for i,m in enumerate((A4,B4,D5,E5,F5,A5,B5,D6))];Pl(7.5,B5,.9);Pl(7.75,A5,.9)
[(Pl(8+i*.5,m,1.25,.7),Le(8+i*.5,m,.3,.9)) for i,m in enumerate((D5,F5,A5,D6))]
for i,m in enumerate((50,54,57,59,62,64,66,69,71,74,76,78,81,83,86,88)):put('mel',pluck(nf(m),1.8,.9,.998),10+i*.0625,.17,-.7+i*.09,.5)
for i,m in enumerate((86,83,81,78,76,74,71,69)):put('mel',pluck(nf(m),1.6,.9,.998),11+i*.09,.15,.6-i*.12,.5)
# 12-16 everything into one place, then three calls: Nashik / Tourism / .com
hit(12);chord(12,(D5,F5,A5),1.1);Ba(12,38,.9);hit(12.75,.75);chord(12.75,(E5,F5+3,B5),.9);Ba(12.75,43,.6);roll(13,13.75,.3,.8)
T=t(.42);sw=bp(nz(len(T)),500,7000)*(T/T[-1])**2.2;put('fx',sw,13.3,.16,0,.2)
for b,ms,r in((14,(D5,F5,A5),38),(14.5,(E5,A5,B5),43),(15,(F5,A5,D6),45)):hit(b,1.05);chord(b,ms,1.25);Ba(b,r,.45,1.1)
roll(15.25,15.875,.4,1.15,.0625*2);Cl(15.5,.9)
T=t(.6*1.6);put('fx',bp(nz(len(T)),900,9000)*(T/T[-1])**2.6,14.4,.10,0,.2)
# 16-24 the drop: the whole pathak
hit(16,1.2);[groove(b,b+4,1.) for b in(16,20)];[(low(b,CH[i][0]),riff(b,i)) for i,b in enumerate((16,20))]
[Zj(b,.9) for b in(18,20,22)];roll(19.5,20,.5,1.);roll(23.25,24,.45,1.15);hit(20,1.05)
# 24-28 tap a place: thinner, three taps, then Marathi brings it back
hit(24,1.);[Ta(b,.5 if (b*4)%2==0 else .3) for b in np.arange(24.25,26,.25)];[Cl(b,.8) for b in(25,)];[(Pl(b,m,1.35),Le(b,m,.3,.9),Dl(b,.95)) for b,m in((24,D5),(24.5,F5),(25,A5))];Dh(25.5,.8);Dh(25.75,.9);Ba(24,43,1.4);Ba(25,43,.8)
hit(26,1.1);groove(26,28,1.);[Ba(26+s/4,45,.5) for s in(0,3,6)];[(Pl(26+s/4,m),Le(26+s/4,m,.25)) for s,m in((0,E5),(1,F5),(2,A5),(3,B5),(4,A5),(6,F5))];roll(27.5,28,.5,1.1)
# 28-32 one, two, three
[(hit(b,1.05),chord(b,ms,1.15),Ba(b,r,.4,1.1)) for b,ms,r in((28,(D5,F5,A5),38),(28.5,(E5,A5,B5),40),(29,(F5,A5,D6),42),(29.5,(E5,A5,B5),40))]
groove(30,32,.95);[Ba(30+s/4,43,.5) for s in(0,3,6)];[(Pl(30+i*.5,m,1.1),Le(30+i*.5,m,.22,.8)) for i,m in enumerate((B4,D5,E5))];roll(31.5,32,.5,1.1)
# 32-36 the ghat: slow, wide, bells
hit(32,1.25);put('mel',bell(nf(D5)),32,.34,0,.6);[(Dl(b,g),Ki(b,g*.8)) for b,g in((32.75,.7),(33,1.05),(33.75,.75),(34,1.15),(34.75,.7),(35,1.05))];[Cl(b,1.) for b in(33,35)];[Zj(b,.9) for b in(33,34,35)]
[Ta(b,.6 if (b*4)%4==0 else .36) for b in np.arange(32.25,35,.25)];[(Le(b,m,L,1.15),Pl(b,m,1.2,1.2)) for b,m,L in((32,D5,.65),(32.75,E5,.2),(33,F5,.65),(33.75,A5,.2),(34,B5,.65),(34.75,A5,.2),(35,F5,.4),(35.5,E5,.4))];put('mel',bell(nf(A5)),34,.18,.2,.6);[Ba(b,m,.8) for b,m in((32,43),(33,43),(34,45),(35,45))];roll(35,35.95,.4,1.2)
# 36-40 "थांबा!" and the street stops with it
hit(36,1.35);put('drum',dhol_lo(48,1.3),36,.8,0,.5)
def tick(b,f=1250,g=1.):T=t(.08);put('perc',np.sin(2*np.pi*f*T)*np.exp(-T/.014),b,.24*g,0,.35)
[tick(b,1250 if b%1==0 else 940,.9) for b in(36.5,37,37.5,38,38.5)];[(Pl(b,m,1.15),Dh(b,.7)) for b,m in((37,A4),(37.5,B4),(38,D5))];[Cl(b,.8) for b in(38.5,)];Dl(38.75,.7);Dl(39,.95);Dl(39.25,.8);roll(39,39.95,.4,1.25)
# 40-44 down the steps and home
hit(40,1.2);groove(40,43,1.08);low(40,38);riff(40,2,1.05);[hit(b,.9) for b in(41,42,43)];roll(43,43.9,.55,1.2);[Dl(b,1.) for b in(43.5,43.75)]
hit(44,1.45);put('drum',dhol_lo(50,1.6),44,.75,0,.5);chord(44,(D5,F5,A5,D6),1.5,.5);Ba(44,38,1.6,1.15);Zj(44,1.4);put('mel',bell(nf(D5),4.),44,.42,0,.7);put('mel',bell(nf(A5),3.),44.02,.16,.3,.7)
# ---------------------------------------------------------------- room, glue
L=int(1.5*SR);T=np.arange(L)/SR;ir=np.stack([hp(lp(nz(L),7500,1),220,1)*np.exp(-T/.27) for _ in'LR'],1)
for d,g in((.011,.8),(.019,.6),(.031,.5),(.047,.35)):ir[int(d*SR)]+=g*np.array([1,.8] if int(d*1000)%2 else [.8,1])*8
ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:len(send)] for c in(0,1)],1)
duck=np.ones(N+SR*4)
for k in KICKS:
    s=int(k*SR);T=t(.24);duck[s:s+len(T)]=np.minimum(duck[s:s+len(T)],1-.5*np.exp(-T/.075))
mel=np.stack([hp(bus['mel'][:,c],170) for c in(0,1)],1);per=np.stack([hp(bus['perc'][:,c],240) for c in(0,1)],1)
# phones have no bass: the drums also get their knock (stick and skin, 300-2500 Hz), so the groove is heard on a small speaker
dr=bus['drum'];knock=np.stack([bp(dr[:,c],320,2600) for c in(0,1)],1)
mix=.50*dr+1.5*knock+1.75*per+bus['bass']*duck[:,None]*.46+2.1*mel*(.6+.4*duck[:,None])+1.5*bus['fx']+.95*np.stack([hp(wet[:,c],260) for c in(0,1)],1)*(.5+.5*duck[:,None])
mix=np.stack([hp(mix[:,c],32) for c in(0,1)],1);mix=mix[:N]
# the shape of the film: hold back before the drop, open up at beat 16, wide at the ghat, everything at the end
bt=np.arange(N)/SR/B;mix*=np.interp(bt,[0,3.9,4,11.9,12,13.5,15.9,16,23.9,24,25.9,26,35.9,36,39,40,50],[.86,.86,.66,.70,.80,.70,.86,1.08,1.08,.86,.86,1.04,1.1,1.0,.86,1.12,1.12])[:,None];mix/=np.percentile(np.abs(mix),99.9);mix=np.tanh(1.15*mix)*.8
mix[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
w=wave.open('renders/score.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes());w.close()
m=mix.mean(1);print('rms per bar',[round(20*np.log10(np.sqrt((m[int(i*2.4*SR):int((i+1)*2.4*SR)]**2).mean())+1e-9),1) for i in range(12)])
F=np.abs(np.fft.rfft(m[int(9.6*SR):int(21.6*SR)]))**2;f=np.fft.rfftfreq(int(21.6*SR)-int(9.6*SR),1/SR)
print('balance dB',{k:round(10*np.log10(F[(f>=a)&(f<b)].sum()/F.sum()),1) for k,(a,b) in dict(sub=(30,60),low=(60,150),lowmid=(150,400),mid=(400,1500),pres=(1500,4000),air=(4000,12000)).items()})
print('stop gap level',round(20*np.log10(np.sqrt((m[int(36.35*B*SR):int(36.48*B*SR)]**2).mean())+1e-9),1),'mono/stereo corr',round(float(np.corrcoef(mix[:,0],mix[:,1])[0,1]),2))

def solo(x):return round(10*np.log10((x[int(9.6*SR):int(21.6*SR)]**2).mean()+1e-12),1)
print('parts dB',dict(drum=solo(.5*dr),knock=solo(1.5*knock),perc=solo(1.75*per),bass=solo(.46*bus['bass']),mel=solo(2.1*mel),room=solo(.95*wet)))
ph=np.array([bp(mix[:,0]+mix[:,1],400,8000)])[0];env=np.sqrt(np.convolve(ph**2,np.ones(480)/480,'same'));on=np.maximum(0,np.diff(env[::48]));k=lambda b:on[max(0,int(b*B*1000)-6):int(b*B*1000)+16].max()
print('attack on beats vs between',round(np.mean([k(b) for b in range(0,45)]),3),round(np.mean([on[int((b+.37)*B*1000):int((b+.37)*B*1000)+16].max() for b in range(0,44)]),3))
