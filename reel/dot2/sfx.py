# python3 dot2/sfx.py : every sound effect of the film -> renders/sfx-final.wav (48 kHz, 24-bit, stereo, exactly as long as the film).
# Made for this film from zero: synthesis, plus a few CC0 recordings from the Sonic Pi sample pack (/usr/share/sonic-pi/samples).
# Times come from data/cues.json in film frames (30 a second). Pitched sounds stay in G major pentatonic (G A B D E).
import json,os,subprocess,sys
import numpy as np
from scipy.signal import butter,sosfiltfilt,sosfilt,fftconvolve,resample
from scipy.io import wavfile
SR=48000;HERE=os.path.dirname(os.path.abspath(__file__));CUE=json.load(open(HERE+'/../data/cues.json'));N=int(CUE['END']/30*SR)
R=np.random.default_rng(2027);PACK='/usr/share/sonic-pi/samples/';USED=set()
BED=np.zeros((N,2));DRY={}
db=lambda d:10**(d/20);T=lambda s:np.arange(int(s*SR))/SR
NOTE={'G':0,'A':2,'B':4,'D':7,'E':9}
def hz(n):return 392.0*2**((NOTE[n[0]]+12*(int(n[1])-(4 if n[0] in 'GAB' else 5)))/12) # G4=392; D5, E5 sit above it
def norm(x):return x/max(1e-9,np.abs(x).max())
def fade(x,a=.0006,b=.006):
    x=np.array(x,float);i,j=max(1,int(a*SR)),max(1,int(b*SR));w=lambda k:.5-.5*np.cos(np.pi*np.arange(k)/k)
    s=(slice(None),)+(None,)*(x.ndim-1);x[:i]*=w(i)[s];x[-j:]*=w(j)[::-1][s];return x
def filt(x,lo=None,hi=None,o=2):
    if lo and hi:q=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo:q=butter(o,lo,'high',fs=SR,output='sos')
    else:q=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(q,x,axis=0)
def smp(name,ratio=1.,start=None,dur=None,lo=None,hi=None):
    USED.add(name);r=subprocess.run(['ffmpeg','-v','error','-i',PACK+name+'.flac','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(r,'f4').astype(float);p=np.abs(a).max();i=max(0,int(np.argmax(np.abs(a)>.12*p))-24) if start is None else int(start*SR);a=a[i:]
    if ratio!=1:a=resample(a,int(len(a)/ratio))
    if dur:a=a[:int(dur*SR)]
    if lo or hi:a=filt(np.r_[np.zeros(64),a],lo,hi)[64:]
    return fade(norm(a),.0004,min(.05,len(a)/SR*.3))
def mix(*L):
    n=max(len(x)+int(o*SR) for x,_,o in L);y=np.zeros(n)
    for x,g,o in L:i=int(o*SR);y[i:i+len(x)]+=x*g
    return y
# --- voices
def modes(f,ratios,decays,gains,dur,drop=0):
    t=T(dur);y=0
    for r,d,g in zip(ratios,decays,gains):
        if f*r<18000:y=y+g*np.sin(2*np.pi*(f*r*t+drop*f*r*.02*(1-np.exp(-t/.02))))*np.exp(-t/d)
    return y
def click(ms=2.,lo=1500,hi=9000):
    n=int(ms/1000*SR*3);return norm(filt(R.standard_normal(n)*np.exp(-np.arange(n)/(ms/1000*SR)),lo,hi))
def marimba(f,d=.28,hard=.25):return fade(mix((modes(f,[1,3.93,9.2],[d,d*.3,d*.1],[1,.28,.08],d*5),1,0),(click(1.2,900,6000),hard,0)))
def wood(f,d=.07,hard=.5):return fade(mix((modes(f,[1,2.57,4.23,6.1],[d,d*.55,d*.3,d*.2],[1,.6,.35,.15],d*7),1,0),(click(1.5,1200,8000),hard,0)))
def stone(f,d=.035,hard=1.):return fade(mix((modes(f,[1,1.73,2.61,3.9,5.7],[d,d*.8,d*.6,d*.45,d*.3],[1,.8,.7,.5,.4],d*8),1,0),(click(2.5,700,11000),hard,0)))
def metal(f,d=.2):return fade(mix((modes(f,[1,2.31,3.9,5.18,7.4,9.6],[d,d*.8,d*.6,d*.45,d*.35,d*.2],[1,.8,.55,.45,.3,.2],d*5),1,0),(click(2,900,9000),.9,0)))
def glass(f,d=.16):return fade(mix((modes(f,[1,2.76,5.4],[d,d*.5,d*.25],[1,.4,.2],d*5),1,0),(click(.8,3000,14000),.35,0)))
def gl(f0,f1,dur,k=1.):u=np.clip(T(dur)/dur,0,1);return f0*(f1/f0)**(u**k)
def osc(f,h=(1,)):
    p=2*np.pi*np.cumsum(f)/SR;return sum(g*np.sin((i+1)*p) for i,g in enumerate(h))
def boing(f0,f1,dur,wob=0,rate=22,h=(1,.35,.18,.08)): # stretched rubber let go
    t=T(dur);f=gl(f0,f1,dur,.6)*(1+wob*np.sin(2*np.pi*rate*t)*np.exp(-t/(dur*.5)));return fade(osc(f,h)*np.exp(-t/(dur*.38)),.0015,.02)
def rubber(f,d=.055,w=1.): # a small rubber ball landing: the pitch sags into the note
    t=T(d*7);y=osc(f*(1+.35*w*np.exp(-t/.007)),(1,.3,.12))*np.exp(-t/d);return fade(mix((y,1,0),(click(1.6,500,3500),.35,0)))
def plop(f0,f1,dur=.09,d=.035):
    t=T(dur);return fade(osc(gl(f0,f1,dur,1.4),(1,.12))*np.exp(-t/d)*(1-np.exp(-t/.0015)),.0008,.01)
def squeak(f0,f1,dur,rough=.25,sw=None): # rubber on paint: thin, bent, a little uneven
    t=T(dur);jit=np.interp(t,np.linspace(0,dur,max(4,int(dur*60))),R.normal(0,.02,max(4,int(dur*60))));f=gl(f0,f1,dur)*(1+jit);y=osc(f,(1,.55,.4,.22,.12));am=1-rough*(.5+.5*np.sin(2*np.pi*np.cumsum(f*.043)/SR));e=np.sin(np.pi*np.clip(t/dur,0,1))**(sw or .6);return fade(filt(y*am*e,350,7000),.004,.015)
def air(dur,fc,width=.6,env=None,seed=None,stereo=False): # moving band of noise; fc(u), env(u), u 0..1
    if stereo:return np.stack([air(dur,fc,width,env),air(dur,fc,width,env)],1)
    n=int(dur*SR);W=1024;H=256;x=R.standard_normal(n+2*W);y=np.zeros(n+2*W);w=np.hanning(W);fr=np.maximum(20,np.fft.rfftfreq(W,1/SR))
    for i in range(0,n+W,H):
        u=np.clip((i-W/2)/n,0,1);y[i:i+W]+=np.fft.irfft(np.fft.rfft(x[i:i+W]*w)*np.exp(-.5*(np.log2(fr/fc(u))/width)**2))*w
    y=norm(y[W:W+n]);u=np.arange(n)/n;return fade(y*(env(u) if env else np.sin(np.pi*u)**1.5),.003,.01)
def grains(dur,rate,make,seedgain=(.3,1)): # rate(u) grains a second
    y=np.zeros(int((dur+.3)*SR));t=0
    while t<dur:
        g=make(t/dur);i=int(t*SR);g=g[:len(y)-i];y[i:i+len(g)]+=g*R.uniform(*seedgain);t+=R.exponential(1/max(1,rate(t/dur)))
    return fade(y,.001,.02)
def paper(dur,rate,lo=900,hi=8500,body=.25):
    def one(u):
        d=R.uniform(.002,.014);n=int(d*SR*4);c=R.uniform(lo,hi);return norm(filt(R.standard_normal(n)*np.exp(-np.arange(n)/(d*SR)),c*.6,min(c*1.6,20000),1))
    y=grains(dur,rate,one,(.05,1));return norm(y+body*np.max(np.abs(y))*norm(filt(R.standard_normal(len(y)),700,5000))*np.clip(np.interp(np.arange(len(y)),np.arange(0,len(y),480),[np.abs(y[i:i+960]).max() for i in range(0,len(y),480)]),0,1)/max(1e-9,np.abs(y).max()))
def creak(dur,r0,r1,forms,am=None): # stick and slip through a tight rubber body
    t=T(dur);r=gl(r0,r1,dur,1.3)*(1+np.interp(t,np.linspace(0,dur,int(dur*45)+4),R.normal(0,.07,int(dur*45)+4)));p=np.cumsum(r)/SR;hit=np.diff(np.floor(p),prepend=0)>0;x=hit*R.uniform(.55,1,len(t));y=0
    for f,q,g in forms:
        up=1+.35*(t/dur);k=int(.05*SR);h=np.sin(2*np.pi*f*np.arange(k)/SR)*np.exp(-np.arange(k)/(q*SR));y=y+g*fftconvolve(x*up,h)[:len(t)]
    return fade(norm(y)*(am(t/dur) if am else 1),.006,.012)
ROOM=(lambda n:np.stack([filt(R.standard_normal(n),350,6500)*np.exp(-np.arange(n)/(.055*SR)) for _ in range(2)],1))(int(.32*SR));ROOM/=np.sqrt((ROOM**2).sum(0))
# --- placing: at = film frame of the attack; level = peak in dBFS; pan -1..1; room = how far away
def put(name,x,at,level,pan=0.,room=.1,wrap=True,lead=0.):
    x=np.asarray(x,float)
    if x.ndim==1:a=(pan+1)*np.pi/4;x=np.stack([x*np.cos(a),x*np.sin(a)],1)*np.sqrt(2)**.0
    if room:y=np.zeros((len(x)+len(ROOM)-1,2));y[:len(x)]=x;y+=room*np.stack([fftconvolve(x[:,c],ROOM[:,c]) for c in(0,1)],1);x=fade(y,.0002,.02)
    x=x*(db(level)/np.abs(x).max());i=int(round((at/30-lead)*SR));idx=np.arange(i,i+len(x))
    if wrap:idx%=N;np.add.at(BED,idx,x)
    else:m=(idx>=0)&(idx<N);BED[idx[m]]+=x[m]
    DRY.setdefault(name,[]).append((i,x))
def rush(name,a,b,fc,level,width=.6,env=None,pan=0,room=.08):put(name,air((b-a)/30,fc,width,env,stereo=pan==0),a,level,pan,room)
c=CUE;up=lambda a,b:(lambda u:a*(b/a)**u)

# ===== 1 the message
put('msg2',mix((plop(500,1150,.08,.03),1,0),(marimba(hz('B5'),.09,.1),.5,.004)),c['msg2_pop'],-17,-.15)
rush('zoom',c['zoom_start'],54,up(350,2600),-23,.7,lambda u:u**1.6*np.clip((1-u)*6,0,1))
put('glance',squeak(920,760,.075),c['glance_left'],-24,-.35,.05);put('glance',squeak(840,1180,.085),c['glance_right'],-23,.35,.05)
put('squat',creak(.11,70,115,[(420,.006,1),(880,.004,.6),(1600,.002,.25)]),c['squat'],-23,0,.05)
put('pop out',mix((smp('elec_pop',.86),.9,0),(boing(hz('G4'),hz('D5'),.2,.05),.75,.003),(click(1.2,1500,9000),.4,0)),c['pop_out'],-13,0,.1)
put('falls',mix((osc(gl(hz('B5'),hz('D4'),.45,1.25)*(1+.012*np.sin(2*np.pi*7*T(.45))),(1,.08))*np.sin(np.pi*np.linspace(0,1,int(.45*SR)))**.7,1,0),(air(.45,up(3200,700),.5),.35,0)),c['falls'],-22,.1,.18)
# ===== 2 misal
def splash(big=1):
    drops=mix(*[(plop(R.uniform(500,1300),R.uniform(1300,2600),.05,.012),R.uniform(.12,.4),.03+R.exponential(.09)) for _ in range(int(11*big))])
    return mix((plop(170,480,.17,.06),1,0),(plop(330,760,.09,.03),.6,.012),(air(.3,up(2600,900),1.1,lambda u:np.exp(-u*7)),.55,0),(drops,.8,0),(click(3,300,3000),.45,0))
put('splash',splash(),c['splash'],-12,.08,.12)
put('bubbles',plop(330,700,.09,.035),c['bubble1'],-21,.1);put('bubbles',plop(430,980,.07,.026),c['bubble2'],-22,-.1)
d=(c['eruption']-c['heat_start'])/30;put('heat',mix((grains(d,lambda u:7+38*u**1.6,lambda u:plop(R.uniform(260,420)*(1+u*.8),R.uniform(700,1100)*(1+u*.8),.06,.018)),1,0),(air(d,up(2400,5200),.8,lambda u:.05+.55*u**2),.8,0)),c['heat_start'],-20,0,.05)
put('eruption',mix((plop(120,620,.24,.09),1,0),(boing(hz('D4'),hz('B5'),.3,.04),.55,.004),(smp('elec_pop',.62),.7,0),(air(.35,up(900,3600),1.2,lambda u:np.exp(-u*5)),.8,0),(splash(.8),.4,.01)),c['eruption'],-10,0,.12)
rush('steam',c['eruption']+.6,131,up(6200,2300),-21,.75,lambda u:np.clip(u*9,0,1)*(1-u)**1.4)
# ===== 3 grapes
for k,(n,dt,p) in enumerate([('G4',0,0),('B4',.022,-.3),('D5',.041,.35),('A4',.063,.15),('E5',.09,-.4),('G5',.118,.3),('D5',.155,-.1)]):put('grapes',mix((plop(hz(n)*.8,hz(n)*1.25,.075,.028-.001*k),1,0),(click(2,300,2400),.3,0)),c['grapes_land']+dt*30,-15-k*1.1,p,.12)
put('leaves',paper(.42,lambda u:90*(1-u)+8,1800,9500,.15)*np.linspace(1,.05,int(.72*SR))**1.5,c['grapes_land']+1,-25,.2,.1)
put('hiding',squeak(700,590,.06),c['look_left'],-25,-.25,.05);put('hiding',squeak(640,830,.06),c['look_right'],-25,.25,.05)
put('nudge',mix((rubber(hz('A4')*.75,.03),.7,0),(creak(.12,60,85,[(380,.006,1),(900,.003,.5)]),.8,0)),c['nudge'],-22,-.15,.06)
put('squeezed',squeak(480,1250,.125,.35,.4),c['squeezed'],-20,0,.05)
put('drops',mix((smp('elec_pop',1.12),.8,0),(plop(420,980,.07,.025),.7,0)),c['drops'],-16,0,.1);rush('fall',c['drops']+1.5,181,up(2600,800),-24,.6,lambda u:np.sin(np.pi*u**1.4)**1.3)
# ===== 4 TREK: three landings, three weights; then the wall
put('T',mix((rubber(hz('G5'),.045,.7),1,0),(wood(hz('D5')*1.5,.03,.4),.45,0)),c['land_T'],-14,-.2,.1)
put('jump',boing(hz('G4'),hz('E5'),.15),c['jump_T'],-22,-.15,.08)
put('R',mix((rubber(hz('A4'),.06,1),1,0),(wood(hz('A4')*1.5,.045,.5),.55,0),(boing(hz('A4'),hz('G4'),.3,.10,17),.3,.05)),c['land_R'],-13,-.05,.1)
put('wobble',squeak(610,520,.09),c['wobble_R']+1.5,-25,0,.05)
put('jump',boing(hz('D4')*1.02,hz('B4'),.17,.03,26),c['jump_R'],-21,0,.08)
put('E',mix((rubber(hz('B4')*.75,.05,1.4),1,0),(wood(hz('B4'),.05,.7),.7,.004),(click(3,500,4000),.4,0)),c['land_E'],-13,.1,.1)
put('teeter',creak(.16,38,62,[(520,.009,1),(1150,.005,.7),(2100,.002,.3)]),c['teeter_E'],-22,.1,.06)
put('pulls up',squeak(430,980,.19,.45,.45),c['pulls_up'],-21,.12,.05)
put('jump',boing(hz('E4'),hz('G5'),.19,.02,30),c['jump_E'],-20,.15,.08)
put('K',mix((stone(610,.045),1,0),(smp('perc_impact2',1.35,dur=.22),.8,0),(rubber(210,.04,1.6),.75,.002),(stone(1750,.02),.35,.028),(stone(2300,.016),.25,.061),(stone(1420,.02),.2,.105)),c['hit_K'],-10,.3,.12)
put('slides',squeak(1150,390,.36,.5,.35),c['slides'],-21,.25,.06)
put('flop',mix((rubber(165,.07,1.8),1,0),(wood(245,.05,.6),.7,.002),(plop(420,250,.09,.03),.35,0),(click(4,250,2200),.6,0)),c['thud_E'],-12,.1,.1)
put('crumb',mix((stone(2450,.018,.8),1,0),(stone(2900,.013,.6),.42,.085),(stone(3300,.01,.5),.2,.14)),c['crumb'],-19,.05,.1)
put('squat big',creak(.145,55,150,[(360,.008,1),(820,.005,.8),(1500,.003,.4)],lambda u:.3+.7*u),c['squat_big'],-18,.05,.05)
put('leap',mix((boing(hz('G4')*.75,hz('D6'),.34,.05,19),1,0),(air(.36,up(500,3400),.8,lambda u:np.clip(u*14,0,1)*(1-u)**1.2),.7,0)),c['leap'],-13,.1,.14)
put('summit',mix((rubber(hz('G4'),.08,.8),1,0),(marimba(hz('G5'),.3,.2),.6,0),(glass(hz('D6'),.35),.28,.06),(glass(hz('G6'),.3),.2,.12)),c['summit'],-12,.25,.2)
for f,n,p in zip(c['doors'],('D5','E5','G5'),(-.4,.1,.5)):put('doors',wood(hz(n),.045,.35),f,-22,p,.2)
# ===== 5 the ghat: water, an oar, a pigeon. Nothing else
rush('floats up',c['floats_up'],303,up(700,1500),-27,.6,lambda u:np.sin(np.pi*u)**2)
D=(347-292)/30
lap=lambda u:.35+.65*(.5+.5*np.sin(2*np.pi*(u*D*.62)-1.2))**2
wat=np.stack([air(D,lambda u:620+130*np.sin(u*9+k),.75,lambda u:lap(u)*np.sin(np.pi*u)**.5) for k in(0,2)],1);tr=np.stack([grains(D,lambda u:9,lambda u:plop(R.uniform(420,800),R.uniform(800,1500),.05,.014),(.02,.35))[:len(wat)] for _ in(0,1)],1);wat=wat[:len(tr)]+.5*tr[:len(wat)]*np.sin(np.pi*np.linspace(0,1,len(wat)))[:,None]**.5
put('water',fade(wat,.08,.12),292,-26,0,0)
for f,l in((315,-24),(332.5,-26)):put('oar',mix((plop(260,560,.12,.045),1,0),(air(.34,up(1500,700),.9,lambda u:np.sin(np.pi*u**.6)**1.5),.55,.02),(plop(520,1100,.05,.015),.3,.2),(plop(640,1300,.05,.014),.22,.29)),f,l,-.45,.2)
t=T(.62);e=np.where(t<.16,np.sin(np.pi*np.clip(t/.16,0,1))*.6,np.where(t>.2,np.sin(np.pi*np.clip((t-.2)/.42,0,1))**.7,0));put('pigeon',fade(osc(np.interp(t,[0,.16,.2,.36,.62],[405,440,430,478,415]),(1,.25,.08))*e*(1+.35*np.sin(2*np.pi*24*t))),324,-29,.5,.7)
rush('sun sinks',c['sun_sinks'],353,up(900,260),-25,.6,lambda u:np.sin(np.pi*u)**1.2)
put('dot again',mix((plop(330,760,.09,.035),1,0),(marimba(hz('D5'),.12,.05),.5,.008)),c['dot_again'],-17,-.1,.15)
# ===== 6 lost. From here to the break the effects are the sound
for k in range(13):put('roofs',wood(hz(('G5','A5','B5','D6','E6')[k%5])*(1 if k<8 else 2**.0),.022,.5),c['lanes_grow']+1.2+k*1.05+R.uniform(-.2,.2),-26+min(4,k*.5),R.uniform(-.7,.7),.12)
put('crossing',rubber(hz('B4'),.04,.7),c['at_crossing'],-20,0,.08)
rush('sign falls',c['sign_lands']-6,c['sign_lands'],up(500,1700),-22,.7,lambda u:u**2)
put('sign',mix((metal(318,.11),1,0),(metal(742,.06),.5,.003),(wood(180,.05,.8),.8,0),(metal(1310,.035),.22,.09),(click(4,400,5000),.5,0)),c['sign_lands'],-12,-.1,.12)
def patter(a,b,n,lv,p0,p1,ns=('E5','D5','B4','D5')):
    for k in range(n):u=k/(n-1);put('scurry',rubber(hz(ns[k%len(ns)])*R.uniform(.985,1.015),.02,.6),a+(b-a)*(.5-.5*np.cos(np.pi*u))*.98,lv+R.uniform(-1.5,.5),p0+(p1-p0)*u,.05)
patter(384.5,394.5,6,-23,0,-.6);patter(399.5,410.8,8,-22,-.6,.6,('D5','E5','G5','E5'));patter(414,419.2,5,-21,.5,0,('E5','G5','A5'));patter(421,426.6,6,-20,0,-.2,('G5','E5','A5'))
put('panic',squeak(760,1050,.05),429.2,-21,0,.03);put('panic',squeak(900,1250,.045),433,-20,-.2,.03);put('panic',squeak(1050,1450,.04),436.8,-19,.2,.03)
# each thud: lower, heavier, drier and closer. The slam in the middle of the spectrum is what a phone plays
def thud(w): # w 0..1
    f=np.interp(w,[0,1],[74,46]);t=T(.34+.12*w);sub=osc(f*(1+1.6*np.exp(-t/.018)),(1,.25,.1))*np.exp(-t/(.085+.05*w))
    slab=modes(np.interp(w,[0,1],[236,158]),[1,1.58,2.37,3.31,4.7],[.075,.06,.045,.03,.02],[1,.85,.75,.5,.3],.42)
    return mix((sub,.62,0),(slab,.95,0),(smp('perc_impact1',np.interp(w,[0,1],[1.25,.78]),dur=.4,lo=140),1.,0),(smp('drum_tom_lo_hard',np.interp(w,[0,1],[1.05,.68]),dur=.45),.5,0),(smp('perc_impact2',np.interp(w,[0,1],[1.0,.62]),dur=.2,hi=3800),.35+.25*w,0),(click(5,250,2600),.55,0))
for k,f in enumerate(c['thuds']):w=k/7;put('thud',np.tanh(1.3*norm(thud(w)))*np.exp(-np.maximum(0,np.arange(len(thud(w)))/SR-(.3 if k<3 else .13 if k==3 else .1))/.035),f,-11.5+k*.85,0,.22-.03*k)
x=thud(1);x=mix((x,1,0),(osc(38*(1+2.2*np.exp(-T(.3)/.02)),(1,.4,.2))*np.exp(-T(.3)/.09),.55,0),(stone(330,.05),.5,0),(smp('perc_door',.8,dur=.25,lo=150),.7,0),(squeak(520,210,.1,.5,.4),.35,.004));put('crushed',np.tanh(1.7*norm(x)),c['crushed'],-5,0,.05)
# silence, then the push that fails, then the one that does not
RB=[(270,.012,1),(540,.009,.9),(1080,.006,.7),(1750,.003,.4),(2700,.002,.2)]
d=(c['push_fails']-c['push_fails_from'])/30;put('push 1',mix((creak(d,34,92,RB,lambda u:.15+.85*u**.8),1,0),(squeak(330,560,d,.6,.8),.28,0)),c['push_fails_from'],-15,0,.03)
put('push fails',np.tanh(1.4*norm(mix((thud(.75),1,0),(plop(520,190,.12,.04),.4,0)))),c['push_fails'],-9,0,.04)
d=(487.2-c['push_two'])/30;u=T(d)/d
ten=osc(gl(98,220,d,1.5),(1,.6,.45,.3,.2,.12))*u**1.8;rum=air(d,up(180,900),.7,lambda u:u**2)
put('push 2',mix((creak(d,36,210,RB,lambda u:.12+.88*u**1.3),1,0),(squeak(300,1150,d,.55,.5)*np.linspace(.2,1,int(d*SR)),.42,0),(norm(ten),.4,0),(rum,.5,0)),c['push_two'],-10,0,.03)
def crack(s):
    f=R.uniform(700,1500);ticks=[(stone(R.uniform(1200,4200),.008,1),R.uniform(.15,.5),R.uniform(.006,.055)) for _ in range(5)];return mix((click(1.4,900,16000),1,0),(stone(f,.018,.8),.9,0),(smp('elec_wood',R.uniform(1.6,2.4),dur=.09,lo=500),.4,0),*ticks)
for k,f in enumerate(c['cracks']):put('crack',crack(k),f,-15+k*.75,(-1)**k*(.15+.07*k),.05)
# ===== 7 THE BREAK
def shatter(dur,n,lo,hi,tail):
    y=np.zeros((int((dur+.6)*SR),2))
    for _ in range(n):
        s=R.exponential(tail);
        if s>dur:continue
        f=np.exp(R.uniform(np.log(lo),np.log(hi)));g=glass(f,R.uniform(.02,.09)) if R.random()<.6 else stone(f*.5,R.uniform(.008,.025));i=int(s*SR);g=g[:len(y)-i]*R.uniform(.2,1)*np.exp(-s*1.6);a=R.uniform(0,np.pi/2);y[i:i+len(g),0]+=g*np.cos(a);y[i:i+len(g),1]+=g*np.sin(a)
    return y
def st(x,n,g=1.):y=np.zeros((n,2));x=x if x.ndim==2 else np.stack([x,x],1);m=min(n,len(x));y[:m]+=x[:m]*g;return y
L=int(2.6*SR);t=T(1.3);boom=osc(34*(1+2.8*np.exp(-t/.03)),(1,.5,.28,.12))*np.exp(-t/.34)
body=mix((smp('perc_impact1',.62,lo=70),1,0),(smp('drum_tom_lo_hard',.6),.7,0),(smp('bd_mehackit',.9),.55,0),(modes(142,[1,1.52,2.2,3.1,4.4,6.2],[.2,.16,.12,.09,.06,.04],[1,.9,.8,.6,.45,.3],.9),.8,0))
burst=np.stack([air(1.1,up(5200,900),1.7,lambda u:np.exp(-u*7.5)) for _ in(0,1)],1)
crash=[smp('drum_splash_hard',r,dur=1.6) for r in(.8,.86)];m=min(map(len,crash));crash=np.stack([q[:m] for q in crash],0)
BR=st(norm(boom),L,.85)+st(np.tanh(1.5*norm(body)),L,1.)+st(np.tanh(2*norm(mix((click(9,300,5000),1,0),(smp('perc_impact2',.7,dur=.5),.9,0)))),L,.75)+st(burst,L,.7)+st(crash.T,L,.28)+st(norm(shatter(1.7,190,1500,9000,.2)),L,.62)+st(norm(shatter(2.0,46,900,4200,.55)),L,.22)
BR=np.tanh(1.25*BR/np.abs(BR).max())
put('BREAK',fade(BR,.0003,.4),c['BREAK'],-3.2,0,.06)
# the pin hangs, then falls into the map
rush('hang',492,507,up(900,1300),-28,.5,lambda u:np.sin(np.pi*u)**1.5)
d=(c['STAB_map_opens']-c['pin_drops_from'])/30;put('pin drops',mix((air(d,up(3400,650),.6,lambda u:np.clip(u*5,0,1)*(.25+.75*u**1.5)),1,0),(osc(gl(hz('B5'),hz('G4')*.75,d,1.3),(1,.1))*np.linspace(.1,.8,int(d*SR)),.3,0)),c['pin_drops_from'],-16,0,.08)
put('stab',np.tanh(1.3*norm(mix((wood(196,.06,.9),1,0),(rubber(98,.09,2),.8,0),(smp('perc_impact1',1.15,dur=.35),.6,0),(marimba(hz('G4'),.2,.3),.5,0),(stone(880,.02),.4,0)))),c['STAB_map_opens'],-6,0,.12)
put('paper opens',paper(.95,lambda u:260*(1-u)**1.6+30)*np.linspace(1,.12,int(1.25*SR))**.8,c['STAB_map_opens']+.4,-13,0,.06)
def flap(b):return mix((air(.11,up(700,2600),.9,lambda u:np.sin(np.pi*u**.45)**2),.8,0),(paper(.05,lambda u:260),.7,.05),(wood(b,.022,.9),.6,.082))
for k,(f,b,p) in enumerate([(c['map_columns'],330,-.4),(523,365,.1),(526.4,300,.5),(530.4,345,-.3),(534.4,285,.2),(538.6,385,-.1)]):put('folds open',flap(b),f,-17-k*.4,p,.08)
put('map taut',mix((paper(.04,lambda u:400),.8,0),(wood(410,.03,1),1,0)),c['map_full'],-17,0,.1)
# ===== 8 one tap, five stops. Each place has its own ground
put('button',mix((plop(520,1000,.07,.025),1,0),(marimba(hz('D6'),.07,.1),.4,.004)),c['button_pops'],-18,-.15,.08);put('pin off',squeak(620,1000,.06),c['pin_off'],-24,-.4,.05)
J=lambda f,a,b,d,l,p,w=0,r=20:put('jump',boing(hz(a),hz(b),d,w,r),f,l,p,.07)
J(c['jump_to_button'],'E4','D5',.17,-21,-.3)
put('tap',mix((glass(hz('B5'),.09),1,0),(click(1,2500,12000),.6,0),(rubber(hz('B4'),.03,.6),.6,0),(glass(hz('E6'),.16),.55,.065)),c['tap'],-13,0,.08)
J(c['jump_to_1'],'G4','A5',.2,-22,-.2);J(c['jump_to_2'],'A4','B5',.16,-22,-.3,.03);J(c['jump_to_3'],'D5','G5',.12,-23,.0);J(c['jump_to_4'],'B4','D6',.2,-22,.2,.05,27);J(c['jump_to_5'],'E5','G4',.24,-21,.4,.03,15)
put('Ramkund',mix((marimba(hz('G4'),.22),1,0),(plop(420,1000,.09,.03),.6,.004),(plop(700,1500,.05,.014),.25,.07)),c['stop1'],-13,-.6,.1)
put('Kapaleshwar',mix((marimba(hz('B4'),.2),1,0),(wood(hz('B4')*1.5,.04,.6),.45,0)),c['stop2'],-13,-.1,.12)
put('Kalaram',mix((marimba(hz('D5'),.22),1,0),(stone(520,.05,.9),.55,0),(rubber(hz('D5')/2,.05,1),.4,0)),c['stop3'],-13,.25,.14)
put('Sita Gufa',mix((marimba(hz('E5'),.22),1,0),(wood(300,.09,.4),.5,0)),c['stop4'],-13,.6,.4)
put('Naroshankar',mix((marimba(hz('G5'),.26),1,0),(modes(hz('G5'),[.5,1,1.19,1.5,2,2.74],[.9,.7,.5,.4,.3,.2],[.5,1,.35,.3,.4,.2],2.2),.35,0)),c['stop5'],-12,-.05,.18)
for f,n,p in zip(c['ripple'],('G5','A5','B5','D6','G6'),(-.6,-.1,.25,.6,0)):put('ripple',glass(hz(n),.09),f,-23,p,.12)
d=(c['map_gone']-c['map_folds'])/30;put('map folds',mix((paper(d,lambda u:60+240*u),1,0),*[(flap(300+40*k),.75,d*q) for k,q in enumerate((.12,.36,.56,.72,.84))]),c['map_folds'],-16,0,.07)
put('map gone',mix((plop(700,1500,.05,.016),1,0),(click(1,1500,8000),.3,0)),c['map_gone'],-20,0,.08)
# ===== 9 the address: wooden type, set by hand
W=['G4','B4','D5','A4','E5','G5'],['A4','D5','B4','E5','D5','G5','A5'],['D4','G4','B4']
for w,(L_,lv,dd) in enumerate(((c['letters_Nashik'],-19,.045),(c['letters_Tourism'],-20,.036),(c['letters_com'],-17,.06))):
    for k,f in enumerate(L_):put('letters',wood(hz(W[w][k])*R.uniform(.99,1.01),dd*R.uniform(.85,1.15),R.uniform(.45,.8)),f,lv+R.uniform(-1.2,.6),-.6+1.2*k/(len(L_)-1),.1)
put('dot lands',mix((rubber(hz('E5')*.75,.05,1),1,0),(wood(560,.02,.4),.35,0)),c['dot_lands'],-16,.45,.1)
put('peek',squeak(560,1350,.12,.3,.5),c['peek'],-21,.45,.05);put('peek',squeak(1250,700,.07),717.2,-24,.45,.05)
put('squat com',creak(.05,90,140,[(520,.006,1),(1100,.004,.6)]),c['squat_com'],-23,.4,.04);J(c['jump_com'],'A4','E6',.26,-19,.3,.04,18);rush('arc',c['jump_com']+1,734,up(900,2300),-26,.6)
def sign():return mix((rubber(hz('D5'),.05,.5),.55,0),(marimba(hz('D5'),.16,.22),.85,0),(rubber(hz('G5'),.05,.35),.5,.105),(marimba(hz('G5'),.42,.16),1,.105),(marimba(hz('G4'),.38,0),.35,.105)) # the brand: D, then G
put('FINDS ITS PLACE',sign(),c['finds_place'],-8,-.15,.16)
for f,n,p in zip(c['line_words'],('B5','D6','E6'),(-.4,0,.35)):put('line',marimba(hz(n),.07,.12),f,-23,p,.12)
# ===== 10 the reply, the next friend
rush('shrinks',c['shrinks_to_chat'],787,up(2400,700),-22,.7);put('reply',mix((plop(430,1020,.08,.03),1,0),(marimba(hz('D5'),.1,.1),.45,.004)),c['reply_bubble'],-17,.3,.08)
for f,n in zip(c['reply_words'],('G5','B5','D6')):put('reply words',wood(hz(n),.018,.4),f,-26,.1,.06)
put('ticks',mix((glass(hz('E6'),.03),1,0),(glass(hz('G6'),.035),.9,.06)),c['ticks'],-20,.5,.05)
put('jumps out',mix((smp('elec_pop',1.25),.7,0),(boing(hz('B4'),hz('G5'),.18),.8,.002)),c['jump_out'],-17,.4,.08);rush('swipe',c['swipe'],c['new_question'],up(1200,3000),-20,.8,lambda u:np.sin(np.pi*u**.8)**2)
put('new question',mix((wood(300,.03,.4),1,0),(plop(380,560,.06,.02),.6,0)),c['new_question'],-21,0,.08)
x=sign()[:int((N/SR-c['lands_in_question']/30-.004)*SR)];put('LANDS IN THE QUESTION',x*np.minimum(1,np.exp(-(np.arange(len(x))/SR-.115)/.05)),c['lands_in_question'],-15,.2,0) # ends inside the film, so the first second starts clean

# --- finish: nothing below 28 Hz, true silence where the story stops, exact ends
sos=butter(2,28,'high',fs=SR,output='sos');BED=sosfiltfilt(sos,np.r_[BED[-SR:],BED,BED[:SR]],axis=0)[SR:-SR]
g=np.ones(N);a,b=int(445.2/30*SR),int(447.6/30*SR);g[a:b]=.5+.5*np.cos(np.pi*np.arange(b-a)/(b-a));e=int(462.9/30*SR);g[b:e]=0;BED*=g[:,None]
k=int(.006*SR);w=(.5-.5*np.cos(np.pi*np.arange(k)/k))[:,None];BED[:k]*=w;BED[-k:]*=w[::-1]
pk=np.abs(BED).max();print('peak %.2f dBFS at frame %.1f'%(20*np.log10(pk),np.abs(BED).max(1).argmax()/SR*30));
if pk>db(-3):BED*=db(-3)/pk
out=sys.argv[1] if len(sys.argv)>1 else HERE+'/../renders/sfx-final.wav';wavfile.write(out,SR,(np.round(BED*(2**23-1)).astype('i4')<<8))
print(len(BED),'samples; CC0 files used:',', '.join(sorted(USED)))
