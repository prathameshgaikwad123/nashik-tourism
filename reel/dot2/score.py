# python3 dot2/score.py : the film's music, 28.000 s, 120 BPM (a beat is 15 film frames), G major. Writes renders/music-final.wav.
# Written for this film. Recorded instruments: MuseScore General (MIT). Drums: Sonic Pi samples (CC0). No loops, no earlier material.
# Beats 0-32 follow the bar; the silence at 29.5 stops the clock, and the chorus restarts it at beat 34.5, when the pin stabs the map.
import os,subprocess,numpy as np,mido
from scipy.signal import butter,sosfiltfilt,fftconvolve
from scipy.io import wavfile
HERE=os.path.dirname(os.path.abspath(__file__));OUT=HERE+'/../renders/';TMP=OUT+'score/';os.makedirs(TMP,exist_ok=True)
SR=48000;LEN=28*SR;SF='/usr/share/sounds/sf3/MuseScore_General_Full.sf3';SP='/usr/share/sonic-pi/samples/'
rg=np.random.default_rng(3);NOTE={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def p(n):return NOTE[n[0]]+(1 if '#' in n else -1 if 'b' in n[1:] else 0)+12*(int(n[-1])+1)
T={}                                                             # part -> [(beat,length,pitch,velocity)]
def n(part,b,l,pitch,v=90):
    for q in (pitch if isinstance(pitch,(list,tuple)) else [pitch]):T.setdefault(part,[]).append((b,l,p(q) if isinstance(q,str) else q,v))
PROG={'marimba':12,'glock':9,'bass':33,'chop':28,'clean':27,'pizz':45,'brass':61,'strings':48,'trem':44,'harp':46,'tuba':58,'bassoon':70,'vibes':11,'orch':55,'timp':47,'epiano':4}
CH={'G':(['G2','D3'],['B3','D4','G4']),'Em':(['E2','B2'],['B3','E4','G4']),'C':(['C2','G2'],['C4','E4','G4']),'D':(['D2','A2'],['A3','D4','F#4']),'D/F#':(['F#2','D3'],['A3','D4','F#4']),'G/B':(['B2','D3'],['B3','D4','G4'])}
HOOK={'G':['D5','B4','D5','G5','E5'],'Em':['D5','B4','G4','B4','D5'],'C':['E5','C5','E5','G5','E5'],'D':['D5','A4','D5','F#5','A5'],'D/F#':['D5','A4','D5','F#5','A5']}
CELL=[0,.5,.75,1.25,1.5]
def bass(b,c,v=100,busy=1):
    r=p(CH[c][0][0])+(12 if p(CH[c][0][0])<31 else 0);r=r-12 if r>47 else r
    for o,i,l,w in [(0,0,.42,1),(.75,12,.18,.8),(1.25,0,.2,.82),(1.5,3 if '/' in c else 7,.3,.9)] if busy else [(0,0,.7,1),(1.5,7,.3,.8)]:n('bass',b+o,l,r+i,int(v*w))
def chop(b,c,v=70):
    for o in(.5,1.5):n('chop',b+o,.13,CH[c][1],v)
    n('clean',b+.75,.09,CH[c][1],int(v*.62));n('clean',b+1.75,.09,CH[c][1],int(v*.55))
def hook(b,c,v=92,parts=('marimba',),up=0):
    for k,(o,q) in enumerate(zip(CELL,HOOK[c])):
        for i,q2 in enumerate(parts):n(q2,b+o,.35,p(q)+up,int(v*(1 if k in(0,3) else .84)))
D=[]                                                             # drums: (beat, sample, gain, rate, pan)
def d(b,s,g=1,rate=1,pan=0):D.append((b,s,g,rate,pan))
def beat(b0,b1,full=1,skip=()):
    b=b0
    while b<b1-1e-6:
        k=(b-b0)%4
        if not any(a<=b<z for a,z in skip):
            if abs(k%1)<1e-6 and (full>1 or k in(0,2)):d(b,'bd_haus',.9);d(b,'drum_heavy_kick',.22)
            if full==1 and abs(k-2.5)<1e-6:d(b,'bd_haus',.62)
            if full>1 and abs(k-3.75)<1e-6:d(b,'bd_haus',.55)
            if k in(1,3):d(b,'CLAP',.85);d(b,'sn_dolf',.34);d(b+.012,'perc_snap',.4,1,.25)
            if abs(k%1-.5)<1e-6:d(b,'drum_cymbal_closed',.34,1.1,.2)
            d(b,'SHAKER',.26 if abs(k%.5)<1e-6 else .15,1,-.3)
            if full>1:d(b,'TAMB',.30 if abs(k%1-.5)<1e-6 else .10,1,.35)
        b+=.25
# 1. a question: almost nothing
for b in(1,3):d(b,'perc_snap',.62,1,.15);d(b+.01,'perc_snap2',.3,1,-.2)
n('pizz',0,.3,'G3',62);n('marimba',1.5,.3,'B4',72);n('marimba',2,.3,'D5',80);n('marimba',2.25,.9,'E5',86);n('pizz',2.25,.3,['G3','E4'],66)
for i in range(6):d(2.5+i*.25,'SHAKER',.08+.035*i,1,-.2)
n('pizz',3.75,.2,'F#4',78);n('bass',4,.5,'G2',96);d(4,'CLAP',.6);d(4,'bd_haus',.7)
for i,q in enumerate(['E5','D5','B4','G4']):n('pizz',4.57+i*.23,.18,q,88-4*i);n('marimba',4.57+i*.23,.18,q,70)
# 2. misal: the groove looks round the corner
n('bass',5.5,.6,'G1',104);n('bass',6.25,.2,'D3',78);n('bass',6.5,.25,'E3',84);n('bass',6.75,.2,'G3',86);d(6.5,'perc_snap',.6);d(6.25,'SHAKER',.18);d(6.75,'SHAKER',.2);d(7,'perc_snap',.7);n('bass',7,.3,'A2',90);n('bass',7.25,.2,'B2',92)
for i in range(4):d(7+i*.125,'sn_dolf',.10+.07*i)
n('brass',7.5,.28,['G3','B3','D4','G4'],108);d(7.5,'drum_splash_soft',.5,1,.2);d(7.5,'bd_haus',.9);d(7.75,'CLAP',.5)
# 3. grapes and trek: all in, then it trips
seq=['G','Em','C','D']
for i,c in enumerate(seq):
    b=8+i*2
    if b<14:bass(b,c);chop(b,c)
for i,c in enumerate(['G','Em']):hook(8+i*2,c,94)
for b,q in[(12,'D5'),(13,'E5'),(14,'G5')]:n('marimba',b,.4,q,104);n('glock',b,.4,p(q)+12,78);n('brass',b,.16,{12:['E4','G4','C5'],13:['E4','G4','C5'],14:['D4','G4','B4']}[b],86)
for o,q in[(12.5,'C5'),(12.75,'E5'),(13.5,'G4'),(13.75,'C5')]:n('marimba',o,.2,q,76)
n('bass',14,.4,'D3',104);n('bass',14.5,.2,'D3',84);n('bass',14.75,.2,'E3',92);n('bass',15,.2,'F#3',98);n('bass',15.25,.18,'G#3',102);chop(14,'D')
beat(8,15.5);[d(14.75+i*.125,'sn_dolf',.14+.05*i) for i in range(6)];d(8,'drum_cymbal_soft',.32,1,.3)
for i,q in enumerate(['F4','E4','Eb4','D4','C#4']):n('bassoon',15.72+i*.15,.16,q,92-5*i);n('pizz',15.72+i*.15,.12,p(q)+12,70)
n('tuba',16.5,.5,'C2',108);n('pizz',17,.12,'F#5',70)
for i in range(4):n('pizz',17.12+i*.1,.09,'D4',56+10*i)
for i,q in enumerate(['G4','A4','B4','D5','E5','G5','A5','B5','D6']):n('harp',17.5+i*.083,.5,q,74+3*i);n('marimba',17.5+i*.083,.2,q,64+3*i)
# 4. the peak opens, the river breathes
n('strings',18.25,2.4,['C3','G3','E4','G4','D5'],84);n('brass',18.25,.9,['C4','E4','G4'],84);n('glock',18.25,1.2,['E6','G6'],82);n('bass',18.25,1.6,'C2',98);d(18.25,'drum_cymbal_soft',.7,1,.1);d(18.25,'bd_haus',.8);n('timp',18.25,.8,'C3',82)
for b,l,ch,ar in[(20.5,1.15,['B2','G3','D4','G4'],['G4','B4','D5','B4']),(21.5,1.15,['A2','G3','C4','E4'],['A4','C5','E5','C5']),(22.5,1.2,['D3','G3','A3','D4'],['A4','D5','G5'])]:
    n('strings',b,l,ch,62)
    for i,q in enumerate(ar):n('harp',b+i*.25,.9,q,56)
for i,q in enumerate(['G4','C5','E5','G5','D5','E5']):n('harp',19+i*.25,.9,q,58)
n('vibes',19.5,1,'D5',58);n('vibes',20,1.4,'G5',62);n('vibes',21.75,.6,'E5',54);n('vibes',22.25,1.2,'D5',56);n('bass',20.5,.9,'B2',66);n('bass',21.5,.9,'A2',66);n('bass',22.5,.9,'D2',66)
# 5. lost: a clock, then too many clocks
k=24.5
while k<29.4:
    x=(k-24.5)/5;n('pizz',k,.1,'D4' if int(round((k-24.5)*4))%4 else 'Eb4',int(50+42*x));d(k,'elec_tick',.10+.16*x,1+.25*x,.3*(-1)**int(round(k*4)));k+=.5 if k<26.5 else .25
for i,(b,l,ch) in enumerate([(24.5,2,['D3','A3']),(26.5,1.5,['Eb3','Bb3','D4']),(28,1,['E3','B3','Eb4']),(29,.5,['F3','C4','E4','B4'])]):n('trem',b,l,ch,52+15*i)
# 6. out of the silence
n('trem',31.6,.9,['D3','A3','C4','F#4','A4'],84);n('timp',31.75,.75,'D3',66)
n('orch',32.5,.9,'G3',116);n('brass',32.5,1.05,['G3','B3','D4','G4','B4'],122);n('strings',32.5,1.42,['G3','D4','B4','D5','G5'],104);n('bass',32.5,1.4,'G1',122);n('timp',32.5,1,'G2',112);n('glock',32.5,1.3,['D6','G6','B6'],88)
d(32.5,'drum_cymbal_hard',.9,1,-.15);d(32.5,'bd_haus',1.1);d(32.5,'drum_tom_lo_hard',.8,.8);d(32.5,'CLAP',.8)
for i in range(7):d(33.625+i*.125,['CLAP','sn_dolf'][i%2],.32+.075*i)
for i,(s,g) in enumerate([('drum_tom_hi_hard',.5),('drum_tom_mid_hard',.6),('drum_tom_lo_hard',.7)]):d(34+i*.17,s,g,1,.4-.4*i)
for i,q in enumerate(['D4','E4','F#4','A4']):n('brass',34+i*.125,.1,[q,p(q)+{'D4':4,'E4':3,'F#4':3,'A4':3}[q]],92+6*i)
# 7. chorus: the way is open
Z=34.5
for i,c in enumerate(['G','D/F#','Em','G/B','C','D']):
    b=Z+i*2;cut=c=='D' and i==5
    if not cut:bass(b,c,108)
    chop(b,c,78)
    if i in(0,1):hook(b,c,104,('marimba',));hook(b,c,64,('glock',),12)
    n('strings',b,1.95 if i<5 else 1.3,[p(q)+12 for q in CH[c][1]],70)
for i,q in enumerate(['G5','F#5','E5','D5','E5','F#5']):n('strings',Z+i*2,1.95 if i<5 else 1.3,q,84)
for i,c in enumerate(['G','D/F#','Em','G/B','C']):
    for o,l in((0,.2),(.75,.12),(1.5,.3)) if i%2==0 else ((.75,.12),(1.25,.12)):n('brass',Z+i*2+o,l,[p(q)+(0 if q!='B3' else 12) for q in CH[c][1]],94)
n('marimba',Z+4,.35,['E5','G5'],108);n('glock',Z+4,.5,'E6',84)                                             # the tap
for b,q in[(5,'G4'),(6,'B4'),(7,'D5'),(8,'E5'),(9,'G5')]:                                                   # five temples, one step higher each
    n('marimba',Z+b,.45,[q,p(q)+12],112);n('glock',Z+b,.8,p(q)+12,92);n('harp',Z+b,.8,q,84)
    for o in(.5,.75):n('marimba',Z+b+o,.18,{'G4':('E4','G4'),'B4':('G4','D5'),'D5':('B4','G5'),'E5':('C5','G5'),'G5':('E5','D5')}[q][o==.75],68)
beat(Z,Z+10.5,2);d(Z,'drum_cymbal_hard',.75,1,.2);d(Z+8,'drum_cymbal_soft',.4,1,-.3)
n('bass',Z+10,.3,'D3',104);n('bass',Z+10.5,.4,'D3',96)
for i in range(6):n('harp',Z+10.5+i*.22,.4,['A5','F#5','E5','D5','B4','A4'][i],78-4*i)
# 8. the address: everyone holds their breath, then home
n('bass',Z+12,.3,'G2',92);d(Z+12,'perc_snap',.7);d(Z+12,'bd_haus',.6);n('pizz',Z+12.5,.15,'B4',72);n('pizz',Z+12.94,.15,'D5',78);n('pizz',Z+13.19,.2,'E5',82);d(Z+13,'perc_snap',.6)
for i,q in enumerate(['F#4','A4','B4','D5']):n('marimba',Z+13.5+i*.22,.2,q,74+5*i)
R=Z+14.5
n('bass',R,1,'G1',112);n('bass',R,1,'G2',90);n('brass',R,.55,['G3','D4','G4','B4'],100);n('strings',R,.95,['G3','D4','B4','G5'],84);n('glock',R,1.4,['G6','D6'],92);n('marimba',R,.6,['G4','G5'],112);d(R,'bd_haus',1);d(R,'CLAP',.8);d(R,'drum_cymbal_soft',.62,1,.15)
for i,c in enumerate(['C','D','G']):
    b=R+.5+i*(1 if i<2 else 1);n('bass',b,.35,{'C':'C3','D':'D3','G':'G2'}[c],96);chop(b-.0,c,60) if i==9 else n('chop',b+.5,.13,CH[c][1],72)
for o,q in[(.5,'E5'),(.75,'G5'),(1.25,'E5'),(1.5,'F#5'),(1.75,'A5'),(2.25,'F#5'),(2.5,'G5')]:n('marimba',R+o,.22,q,92);n('glock',R+o,.2,p(q)+12,56)
b=R+.5
while b<R+3:
    kk=round((b-R-.5)%2,3);d(b,'SHAKER',.2 if kk%.5==0 else .12,1,-.3)
    if kk in(0,):d(b,'bd_haus',.72)
    if kk==1:d(b,'CLAP',.62);d(b,'perc_snap',.4)
    b+=.25
n('bass',R+3,.5,'G2',96);n('strings',R+2.5,1.3,['G3','D4','G4'],60);d(R+3,'bd_haus',.6)
# 9. sent; and somebody else is asking
n('pizz',R+3.5,.15,['B3','D4'],70);d(R+3.5,'perc_snap',.6,1,.15);n('pizz',R+4,.15,'E5',64);n('pizz',R+4.25,.15,'D5',70);d(R+4.5,'perc_snap',.6,1,.15);n('pizz',R+4.5,.15,['A3','D4'],70);n('marimba',R+5,.2,'A4',66);n('marimba',R+5.25,.2,'B4',70);d(R+5.5,'perc_snap',.5,1,.15);n('marimba',R+5.75,.25,'D5',74)

def midi(name,ev):
    m=mido.MidiFile(ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=500000));t.append(mido.Message('program_change',program=PROG[name]));t.append(mido.Message('control_change',control=7,value=110));E=[]
    for b,l,q,v in ev:
        j=0 if abs(b*4-round(b*4))<1e-6 and v>100 else rg.normal(0,.004);s=max(0,int((b+j)*960));E+=[(s,1,q,int(np.clip(v+rg.normal(0,2.5),20,127))),(max(s+30,int((b+j+l)*960)),0,q,0)]
    E.sort(key=lambda x:(x[0],x[1]));c=0
    for s,o,q,v in E:t.append(mido.Message('note_on' if o else 'note_off',note=int(q),velocity=v,time=s-c));c=s
    f=TMP+name+'.mid';w=TMP+name+'.wav';old=open(f,'rb').read() if os.path.exists(f) and os.path.exists(w) else b'';m.save(f)
    if open(f,'rb').read()!=old:subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.6','-r',str(SR),'-O','float','-T','wav','-F',w,SF,f],check=True,capture_output=True)
    return fit(load(w))
def load(w):
    a=subprocess.run(['ffmpeg','-loglevel','error','-i',w,'-f','f32le','-ac','2','-ar',str(SR),'-'],check=True,capture_output=True).stdout;return np.frombuffer(a,'f4').reshape(-1,2).astype(float)
def fit(a,L=LEN+2*SR):return np.pad(a,((0,max(0,L-len(a))),(0,0)))[:L]
def flt(a,kind,f,o=2):return sosfiltfilt(butter(o,f,kind,fs=SR,output='sos'),a,axis=0)
def trim(a):
    e=abs(a).max(1);i=np.argmax(e>e.max()*.03);return a[max(0,i-20):]
KIT={}
def kit(s):
    if s in KIT:return KIT[s]
    g={'CLAP':39,'SHAKER':82,'TAMB':54}.get(s)
    if g:
        m=mido.MidiFile(ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.Message('note_on',channel=9,note=g,velocity=112));t.append(mido.Message('note_off',channel=9,note=g,time=960));m.save(TMP+'k.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.8','-r',str(SR),'-O','float','-T','wav','-F',TMP+'k.wav',SF,TMP+'k.mid'],check=True,capture_output=True);a=trim(load(TMP+'k.wav'))
    else:a=trim(load(SP+s+'.flac'))
    if s in('CLAP','SHAKER','TAMB'):a=flt(a,'high',350 if s=='CLAP' else 2500)
    a=a[:int(SR*(2.2 if 'cymbal' in s or 'splash' in s else .7))];z=min(960,len(a)//3);a[-z:]*=np.linspace(1,0,z)[:,None];KIT[s]=a/abs(a).max();return KIT[s]
def drums():
    K,Rr=np.zeros((LEN+2*SR,2)),np.zeros((LEN+2*SR,2))
    for b,s,g,rate,pan in D:
        a=kit(s)
        if rate!=1:i=np.arange(0,len(a)-1,rate);a=np.stack([np.interp(i,np.arange(len(a)),a[:,c]) for c in(0,1)],1)
        g*=1+rg.normal(0,.03);i=int(round(b*.5*SR));x=(K if s.startswith('bd') or 'kick' in s else Rr);e=min(len(x),i+len(a));x[i:e]+=a[:e-i]*g*np.array([min(1,1-pan),min(1,1+pan)])
    return K,Rr
def rms(a):
    m=abs(a).max(1)>1e-3;return np.sqrt((a[m]**2).mean()) if m.any() else 1
if __name__=='__main__':
    # level of each part in dB (rms while it plays), high-pass, reverb send
    MIX={'marimba':(-20,150,.16),'glock':(-29,600,.25),'bass':(-18.5,38,.0),'chop':(-26,220,.08),'clean':(-31,250,.08),'pizz':(-22,120,.2),'brass':(-22,160,.16),'strings':(-25,170,.3),'trem':(-23,130,.2),'harp':(-26,180,.3),'tuba':(-18,45,.1),'bassoon':(-21,110,.12),'vibes':(-26,250,.35),'orch':(-19,50,.25),'timp':(-21,45,.2)}
    from concurrent.futures import ThreadPoolExecutor
    names=[k for k in MIX if k in T]
    stems=[midi(k,T[k]) for k in names];mix=np.zeros((LEN+2*SR,2));send=mix.copy();K,H=drums();tone=mix.copy()
    for k,a in zip(names,stems):
        lv,hp,rv=MIX[k];a=flt(a,'high',hp);a=a*10**(lv/20)/rms(a);tone+=a;send+=a*rv
    env=np.convolve(abs(K).max(1),np.ones(2400)/2400,'same');duck=1-.32*np.clip(env/.25,0,1);tone*=duck[:,None]
    H=H*.42;K=K*.55;send+=H*.10
    tt=np.arange(int(1.1*SR))/SR;ir=rg.normal(size=(len(tt),2))*np.exp(-tt/.26)[:,None];ir[:int(.012*SR)]=0;ir=flt(flt(ir,'high',300),'low',7500);ir/=np.sqrt((ir**2).sum(0))
    wet=np.stack([fftconvolve(send[:,c],ir[:,c])[:len(send)] for c in(0,1)],1);mix=tone+H+K+wet*.9
    # the silence is real: everything stops with the crush (beat 29.5) and nothing is left hanging
    t=np.arange(len(mix))/SR;q=np.ones(len(mix));a,b=442.5/30,446/30;q[(t>a)&(t<=b)]=(1-(t[(t>a)&(t<=b)]-a)/(b-a))**2;q[(t>b)&(t<473/30)]=0;mix*=q[:,None]
    # tone: bring the long-term balance towards a bright, phone-friendly pop curve, at most 4 dB anywhere
    m=mix[:LEN].mean(1);f=np.fft.rfftfreq(len(m),1/SR);P=abs(np.fft.rfft(m))**2;B=[(40,120,-3.5),(120,350,-4.5),(350,1200,-6),(1200,4000,-10),(4000,14000,-15.5)];E=np.array([10*np.log10(P[(f>=x)&(f<y)].sum()) for x,y,_ in B]);tg=np.array([w for *_,w in B]);g=(tg-tg.max())-(E-E.max());g=np.clip(g-g.mean(),-4,4);print('tone before',(E-E.max()).round(1),'correction',g.round(1))
    F=np.fft.rfftfreq(len(mix),1/SR);G=np.interp(np.log(np.maximum(F,20)),np.log([80,220,650,2200,7500]),g)
    mix=np.stack([np.fft.irfft(np.fft.rfft(mix[:,c])*10**(G/20),len(mix)) for c in(0,1)],1);mix*=q[:,None]
    mix=np.tanh(mix*1.5)/1.5
    out=mix[:LEN].copy();out[:int(1.2*SR)]+=mix[LEN:LEN+int(1.2*SR)]*np.linspace(1,0,int(1.2*SR))[:,None]*.6 # the last echo runs into the first bar
    e=int(.004*SR);out[:e]*=np.linspace(0,1,e)[:,None];out[-e:]*=np.linspace(1,0,e)[:,None];out*=.7/abs(out).max()
    wavfile.write(OUT+'music-final.wav',SR,out.astype('f4'));print('peak',abs(out).max().round(3),len(out)/SR)
