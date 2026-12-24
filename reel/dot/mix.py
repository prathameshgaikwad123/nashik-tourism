"""Final sound: the score (dot/styles.py) with the owner's ElevenLabs bounce, pop and whoosh on the film's own cues (renders/cues.json)."""
import sys,json,wave,numpy as np
ST=sys.argv[1]
SR=48000;N=SR*30
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float64)/32768
def wr(f,a):
    w=wave.open(f,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes());w.close()
mus=np.zeros((N,2));m=rd(f'renders/score-{ST}.wav')[:N];mus[:len(m)]=m
FX={'bounce':(.039,.24),'pop':(.063,.17),'whoosh':(.20,.10)};fx=np.zeros((N,2))
for k,T,g in json.load(open('renders/cues.json')):
    on,g0=FX[k];a=rd(f'audio/{k}.wav');a=a/np.abs(a.mean(1)).max()*g0*g;s=int(round((T-on)*SR));a=a[max(0,-s):];s=max(0,s);e=min(N,s+len(a));fx[s:e]+=a[:e-s]
wr(f'renders/music-only-{ST}.wav',mus);wr(f'renders/sfx-only-{ST}.wav',fx);x=mus+fx
p=np.abs(x).max(1);w=240;g=np.minimum(1,.88/np.maximum(p,1e-9))
from numpy.lib.stride_tricks import sliding_window_view as sw
gm=sw(np.pad(g,(w,w),constant_values=1),2*w+1).min(1);o=np.empty_like(gm);v=1.;r=np.exp(-1/(SR*.06))
for i,q in enumerate(gm):v=min(q,1-(1-v)*r);o[i]=v
wr(f'renders/mix-raw-{ST}.wav',x*np.convolve(o,np.ones(w)/w,'same')[:,None]);print('most gain reduction dB',round(20*np.log10(o.min()),1))
