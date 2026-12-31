# python3 sound.py : music + effects + voice -> renders/mix.wav (30.000 s, -14 LUFS, true peak under -1 dBTP). Also renders/bed.wav (no voice).
# Written for this film. Recorded instruments: MuseScore General (MIT). Effects: synthesis from zero. No loops, nothing sampled from other reels.
import os,subprocess,numpy as np,mido,pyloudnorm as pl
from concurrent.futures import ThreadPoolExecutor
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
H=os.path.dirname(os.path.abspath(__file__));O=H+'/renders/';T=O+'parts/';os.makedirs(T,exist_ok=True)
SR=48000;N=30*SR;SF='/usr/share/sounds/sf3/MuseScore_General_Full.sf3';rg=np.random.default_rng(27)
NT={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11};p=lambda n:NT[n[0]]+(1 if '#' in n else 0)+12*(int(n[-1])+1);hz=lambda n:440*2**((p(n)-69)/12)
E={}
def n(part,t,l,q,v=80):
    for k in(q if isinstance(q,list) else [q]):E.setdefault(part,[]).append((t,l,p(k),v))
PR=dict(piano=0,harp=46,strings=48,slow=49,pizz=45,bass=33,cello=42,glock=9,marimba=12,horn=60,vibes=11,choir=52)
CH={'D':(['D2'],['D3','A3','D4','F#4'],['D5','F#5','A5','E5']),'Bm':(['B1'],['B2','F#3','B3','D4'],['D5','F#5','B5','F#5']),'G':(['G1'],['G2','D3','B3','D4'],['D5','G5','B5','A5']),'A':(['A1'],['A2','E3','A3','C#4'],['C#5','E5','A5','B5']),'Em':(['E2'],['E3','B3','E4','G4'],['B4','E5','G5','F#5']),'F#m':(['F#2'],['F#3','C#4','F#4','A4'],['C#5','F#5','A5','G#5'] if 0 else ['C#5','F#5','A5','E5'])}
def pad(t,l,c,v=58,part='slow'):n(part,t,l,CH[c][1],v)
def arp(t,l,c,v=54,part='harp',st=.25):
    a=CH[c][2];i=0
    while i*st<l-1e-6:n(part,t+i*st,.6,a[[0,1,2,3,2,1,2,3][i%8]],v+(8 if i%4==0 else 0));i+=1
def pulse(t,l,c,v=84):
    i=0
    while i*.5<l-1e-6:
        n('bass',t+i*.5,.32,CH[c][0][0] if i%4!=3 else CH[c][1][0],v if i%2==0 else v-16);i+=1
# 1 the drop, then the fall towards Nashik
n('piano',.5,3,['D2','D3','A3'],92);n('glock',.5,2,['D6','A6'],70);n('vibes',.55,1.6,['F#5'],60);pad(.5,1.6,'D',46)
pad(2,2.1,'Bm',52);arp(2,2,'Bm',46);n('cello',2,2,'B2',58);n('strings',3,1.1,['F#4','B4'],54)
# 2 Nashik lights up
n('piano',4.05,2,['G2','D3','G3','B3'],88);n('glock',4.05,1.4,['B5','D6'],72);pad(4.05,1.9,'G',68,'strings');arp(4.25,1.6,'G',56)
for i,q in enumerate(['D5','G5','A5','B5','D6']):n('marimba',4.12+i*.09,.3,q,78)
# 3 down the river: the pulse is the current
for t,c in[(6,'D'),(8,'A'),(10,'Bm')]:pulse(t,2,c);arp(t,2,c,58);arp(t,2,c,38,'marimba',.5);pad(t,2.05,c,50);n('piano',t,1.6,[CH[c][1][0],CH[c][1][2]],66)
for t,q in[(5.88,'A5'),(7.5,'B5'),(9.72,'D6'),(11.6,'E6'),(13.95,'F#6')]:n('glock',t,1.2,q,82);n('vibes',t,1.2,q[:-1]+str(int(q[-1])-1),58)
for t,q in[(6.82,'F#5'),(8.28,'E5'),(10.48,'F#5')]:n('piano',t,.9,q,64)
# Ramkund: the water stands still
pad(12,2,'G',64,'strings');n('choir',12,2,['G3','B3','D4'],44);arp(12,2,'G',46,'harp',.5);n('piano',12,2,['G2','D3'],66);n('cello',12,2,'G2',58)
for t,q in[(12.5,'B5'),(13,'A5'),(13.25,'G5')]:n('vibes',t,.8,q,50)
# the birds
pulse(14,2,'D',88);arp(14,2,'D',62);pad(14,2,'D',58,'strings')
for i,q in enumerate(['A4','D5','E5','F#5','A5','B5','D6']):n('pizz',14.5+i*.2,.2,q,62+3*i)
pulse(16,1,'Em',86);pulse(17,.7,'A',92);arp(16,1,'Em',60);arp(17,.75,'A',66);pad(16,1,'Em',62,'strings');pad(17,.75,'A',74,'strings')
for i,q in enumerate(['E4','G4','A4','B4','C#5','E5']):n('strings',16.6+i*.18,.2,q,64+5*i)
# 4 this is Nashik
n('piano',17.75,2.2,['D2','D3','F#3','A3','D4'],104);n('strings',17.75,2.3,['D3','A3','D4','F#4','A4','D5'],88);n('horn',17.75,2.1,['D3','A3','F#4'],76);n('glock',17.75,1.5,['D6','F#6'],84);pulse(18,1.5,'D',92);arp(18,1.75,'D',66)
for t,q in[(18.5,'F#5'),(18.75,'E5'),(19.25,'D5'),(19.5,'A5')]:n('horn',t,.35,q[:-1]+'4',62);n('vibes',t,.5,q,60)
# 5 twelve years
n('cello',20.05,1.7,['B1','F#2'],74);pad(20.05,1.7,'Bm',46)
for i in range(12):n('pizz',20.45+1.22*(.5-.5*np.cos(np.pi*((i+.5)/12))) ,.1,['B4','D5','F#5'][i%3],56+3*i)
n('piano',21.72,1.6,['G1','G2','D3','B3'],100);n('strings',21.72,1.35,['G3','D4','G4','B4'],82);n('horn',21.72,1.3,['G3','D4'],78);n('glock',21.72,1.4,['B5','G6'],72);pulse(22,1,'G',84)
# 6 the date
pad(23,1.6,'Em',62,'strings');pulse(23,1.5,'Em',80);arp(23,1.5,'Em',54)
n('piano',24.58,2,['A1','A2','E3','C#4'],98);n('strings',24.58,2.2,['A3','E4','A4','C#5'],84);n('horn',24.58,2,['A3','E4'],76);pulse(24.75,1.9,'A',88);arp(24.75,2,'A',60);n('glock',25.6,1,['E6','A6'],78);n('strings',25.6,1.2,['E5'],80)
for i,q in enumerate(['A4','B4','C#5','E5','A5']):n('harp',26.2+i*.11,.5,q,64+5*i)
# 7 home
n('piano',26.86,3,['D2','A2','D3','F#3'],96);n('slow',26.86,3.0,['D3','A3','D4','F#4'],70);n('harp',26.86,2.5,['D5','A5'],70)
for t,q in[(27.25,'F#5'),(27.75,'E5'),(28.2,'A5'),(28.7,'D6')]:n('vibes',t,1.2,q,70);n('glock',t,1.2,q,52)
n('strings',28.2,1.6,['D4','F#4','A4','D5'],66)
def flt(a,k,f,o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),a,axis=0)
def part(a):
    k,ev=a;m=mido.MidiFile(ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=500000));t.append(mido.Message('program_change',program=PR[k]));Q=[]
    r=np.random.default_rng(len(ev))
    for s,l,q,v in ev:j=max(0,s+r.normal(0,.004));Q+=[(int(j*1920),1,q,int(np.clip(v+r.normal(0,2.5),20,127))),(int((j+l)*1920),0,q,0)]
    Q.sort();c=0
    for s,o,q,v in Q:t.append(mido.Message('note_on' if o else 'note_off',note=q,velocity=v,time=s-c));c=s
    m.save(T+k+'.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.6','-r',str(SR),'-O','float','-T','wav','-F',T+k+'.wav',SF,T+k+'.mid'],check=True,capture_output=True)
    w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',T+k+'.wav','-f','f32le','-ac','2','-ar',str(SR),'-'],check=True,capture_output=True).stdout,'f4').reshape(-1,2).astype(float);return k,np.pad(w,((0,max(0,N-len(w))),(0,0)))[:N]
with ThreadPoolExecutor(4) as x:P=dict(x.map(part,E.items()))
LV=dict(piano=.85,harp=.8,strings=.62,slow=.6,pizz=.75,bass=.9,cello=.8,glock=.34,marimba=.6,horn=.5,vibes=.55,choir=.6);PAN=dict(harp=-.3,glock=.3,marimba=.35,pizz=.25,vibes=-.2,horn=-.15,cello=.12)
M=sum(P[k]*LV[k]*np.array([min(1,1-PAN.get(k,0)),min(1,1+PAN.get(k,0))]) for k in P);M=flt(M,'high',32)
# a soft heartbeat drum, synthesised: not a folk drum
def tt(d):return np.arange(int(d*SR))/SR
def thump(d=.32,f=52,k=60):t=tt(d);return np.sin(2*np.pi*(f*t+k*.02*(1-np.exp(-t/.02))))*np.exp(-t/(d*.32))*(1-np.exp(-t/.002))
D=np.zeros((N,2))
def add(B,x,t,g=1,pan=0):
    i=int(t*SR);x=x if x.ndim==2 else np.stack([x*min(1,1-pan),x*min(1,1+pan)],1);e=min(N,i+len(x));B[i:e]+=x[:e-i]*g
def noise(d):return rg.standard_normal(int(d*SR))
def shk(d=.06):t=tt(d);return flt(noise(d),'high',6500)*np.exp(-t/.018)*(1-np.exp(-t/.006))
for a,b in[(6,12),(14,17.6),(18,19.9),(22,26.6)]:
    k=a
    while k<b-.01:
        s=round((k-a)*4)
        if s%4==0:add(D,thump(),k,.5)
        add(D,shk(),k,.10 if s%2 else .055,.3)
        if s%4==2:add(D,flt(noise(.09),'band',[900,3800])*np.exp(-tt(.09)/.02),k,.10,-.15)
        k+=.25
# ---- effects
X=np.zeros((N,2));fade=lambda x,a=.004,b=.02:(x.__setitem__(slice(0,int(a*SR)),x[:int(a*SR)]*np.linspace(0,1,int(a*SR))),x.__setitem__(slice(-int(b*SR),None),x[-int(b*SR):]*np.linspace(1,0,int(b*SR))),x)[2]
def sweep(d,f0,f1,peak=.6,w=1.1):                                      # moving air: noise through a gliding band
    L=[]
    for c in(0,1):
        x=noise(d+.1);W=2048;Hp=512;fr=np.fft.rfftfreq(W,1/SR)+1;y=np.zeros(len(x)+W);h=np.hanning(W)
        for i in range(0,len(x)-W,Hp):u=i/len(x);f=f0*(f1/f0)**u;y[i:i+W]+=np.fft.irfft(np.fft.rfft(x[i:i+W]*h)*np.exp(-(np.log(fr/f)/w)**2))*h
        y=y[:int(d*SR)];u=np.linspace(0,1,len(y));e=np.where(u<peak,(u/peak)**2.2,((1-u)/(1-peak))**1.6);L.append(y*e)
    a=np.stack(L,1);return a/abs(a).max()
def plip(f,d=.16,up=1.9):t=tt(d);fr=f*(1+(up-1)*(t/d)**1.5);return fade(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t/(d*.28)))
def bell(f,d=1.2):t=tt(d);return fade(sum(g*np.sin(2*np.pi*f*r*t)*np.exp(-t/(d*q)) for r,g,q in[(1,1,.3),(2.76,.35,.14),(5.4,.12,.07)]),.001,.05)
def boom(d=1.4,f=44):t=tt(d);return fade(np.sin(2*np.pi*(f*t+1.7*(1-np.exp(-t/.05))))*np.exp(-t/(d*.28)),.002,.1)
def pop(f=520):return plip(f,.09,1.5)
t=tt(.46);add(X,fade(np.sin(2*np.pi*np.cumsum(1500*(420/1500)**(t/.46))/SR)*(t/.46)**1.5*.5),.03,.16)                      # the drop falls
add(X,plip(420,.26,2.3),.5,.75);add(X,boom(1.5,42),.5,.85);[add(X,plip(f,.14,1.8),.62+i*.13,.22-.04*i,(-1)**i*.4) for i,f in enumerate([700,560,880,640])]
add(X,sweep(2.5,260,1500,.62),1.75,.34)                                                                                     # through the clouds
for i in range(26):add(X,bell(hz(['D7','F#7','A7','B6'][i%4]),.35),2.6+i*.058,.022+.0006*i,np.sin(i*.6)*.6)                  # the border is drawn
add(X,boom(1.2,48),4.08,.6);[add(X,pop(480+70*i),4.1+i*.09,.26,-.4+.2*i) for i in range(5)]
add(X,sweep(1.35,220,2400,.72),4.4,.42)                                                                                     # the dive
[add(X,plip(rg.uniform(500,1300),rg.uniform(.07,.15),rg.uniform(1.4,2.2)),5.86+i*.09+rg.uniform(0,.05),.2,rg.uniform(-.6,.6)) for i in range(13)]
r=np.stack([flt(flt(noise(30.1)[:N],'high',350),'low',2600),flt(flt(noise(30.1)[:N],'high',350),'low',2600)],1);bb=flt(np.stack([noise(30.1)[:N]]*2,1),'band',[700,1500]);tm=np.arange(N)/SR   # running water, only while the river moves
lv=np.interp(tm,[5.9,6.6,9,9.7,10.6,11.6,12.2,13.4,14,14.6,16.6,17.9,19,20,20.5],[0,.35,.75,1,.9,.6,.3,.7,.8,.45,.7,1,.35,.2,0]);wob=1+.35*np.sin(2*np.pi*(.9*tm+.6*np.sin(tm*1.7)))*np.sin(tm*5.3)
X+=(r*.6+bb*.5*wob[:,None])*lv[:,None]*.036
add(X,sweep(1.7,300,900,.55),8.75,.26);add(X,sweep(1.5,1400,300,.25,1.3),9.62,.40);[add(X,plip(rg.uniform(260,700),.14,1.9),9.7+i*.08,.16,rg.uniform(-.7,.7)) for i in range(9)]   # the lake fills
add(X,sweep(1.0,300,1100,.55),11.1,.2);[add(X,bell(hz(q),1.6),11.75+i*.21,.055,(-1)**i*.45) for i,q in enumerate(['G6','B6','D7','A6','B6','D7','E7'])]                                      # lamps
add(X,sweep(1.2,300,1500,.55),13.15,.26)
for i in range(42):                                                                                                         # wings
    s=14.55+i*.062+rg.uniform(-.015,.015);u=(s-14.55)/2.7;add(X,fade(flt(noise(.09),'band',[260,1700])*np.hanning(int(.09*SR))),s,.10*np.sin(np.pi*min(1,u)),-0.8+1.6*u)
for s0,f in[(14.9,1500),(15.7,1720),(16.3,1450)]:
    for k in range(2):t=tt(.13);add(X,fade(np.sin(2*np.pi*np.cumsum(f*(1+.16*np.sin(np.pi*t/.13)))/SR)*np.hanning(len(t))),s0+k*.17,.028,-.3+.3*k)
add(X,sweep(1.5,1500,240,.45),16.35,.38);add(X,boom(1.5,42),17.75,.75);[add(X,pop(460+60*i),17.68+i*.1,.2,-.5+.22*i) for i in range(5)]
for i in range(12):add(X,fade(flt(noise(.03),'band',[1800,5200])*np.exp(-tt(.03)/.005),.0005,.004),20.45+1.22*(np.arccos(1-2*(i+.5)/12)/np.pi),.30)                                                    # the years turn
add(X,boom(1.6,40),21.7,.9);add(X,sweep(1.1,3000,500,.05),21.7,.13)
for i in range(60):add(X,bell(hz(['D7','E7','F#7','A7','B7'][int(rg.integers(5))]),.3),21.2+i*.092+rg.uniform(0,.05),.011,rg.uniform(-.8,.8))                                                             # people arriving
add(X,boom(1.5,44),24.56,.8);add(X,boom(1.0,50),25.58,.5)
add(X,sweep(1.0,260,2600,.8),25.95,.34);add(X,plip(330,.3,2.4),26.82,.6);add(X,boom(1.3,46),26.82,.6);add(X,sweep(1.3,2200,420,.12),26.84,.28)                                                          # the page opens like water
[add(X,bell(hz(q),1.5),27.72+i*.07,.07,-.3+.15*i) for i,q in enumerate(['D6','F#6','A6','D7'])];add(X,pop(560),28.52,.3);add(X,pop(700),28.72,.2)
ir=np.stack([flt(noise(1.9),'low',5200)*np.exp(-tt(1.9)/.42) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));wet=lambda a:np.stack([fftconvolve(a[:,c],ir[:,c])[:N] for c in(0,1)],1)
M=M+wet(flt(M,'high',220))*.20;X=X+wet(flt(X,'high',300))*.16
v=wavfile.read(O+'voice.wav')[1].astype(float)/32768;v=np.pad(v,(0,max(0,N-len(v))))[:N]
v=sosfiltfilt(butter(2,85,'high',fs=SR,output='sos'),v);v=v+.28*flt(v,'high',3200);e=np.sqrt(gaussian_filter1d(v*v,SR*.012));v=v*np.minimum(1,(.16/np.maximum(e,1e-5))**.35)
VV=np.stack([v,v],1);VV=VV+wet(flt(VV,'high',250))*.045
rms=lambda a:np.sqrt((a[abs(a).max(1)>1e-3]**2).mean());M*=.075/rms(M);D*=.9;X*=1.0;VV*=.15/rms(VV)
env=gaussian_filter1d(maximum_filter1d((e>.012).astype(float),int(.16*SR)),SR*.07);duck=1-.62*env;bed=(M+D*.30)*duck[:,None]+X*.62*(1-.42*env)[:,None]
def limit(a,c):
    u=np.stack([resample_poly(a[:,k],4,1) for k in(0,1)],1);g=np.minimum(1,c/np.maximum(abs(u).max(1).reshape(-1,4).max(1),1e-9));w=int(.004*SR);g=gaussian_filter1d(-maximum_filter1d(-g,2*w+1),w*.45);return a*g[:,None]
R=pl.Meter(SR)
def master(a,f):
    a=a.copy();a[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]**1.3;G=1
    for _ in range(6):y=limit(a*G,10**(-1.5/20));G*=10**((-14-R.integrated_loudness(y))/20)
    tp=max(abs(resample_poly(y[:,k],8,1)).max() for k in(0,1));wavfile.write(O+f,SR,(y*(2**31-1)).astype('i4'));print(f,'LUFS',round(R.integrated_loudness(y),2),'peak dBTP',round(20*np.log10(tp),2),len(y)/SR,'s')
master(bed+VV,'mix.wav');master((M+D*.30)+X*.62,'bed.wav')
s=env>.5;k=lambda a:20*np.log10(np.sqrt((a[s]**2).mean()));print('voice over bed while speaking: %.1f dB'%(k(VV)-k(bed)))
