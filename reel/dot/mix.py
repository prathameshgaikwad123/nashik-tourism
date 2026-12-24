"""Mix: ElevenLabs music + effects placed on the cues the film exports (renders/cues.json). Writes music, effects and mix as WAV.
The track is exactly 96 BPM; its first downbeat is at 0.544 s, so it starts there and its lift falls on 10.0 s and its last hit on 26.875 s."""
import json,wave,numpy as np
SR=48000;N=SR*30
def rd(f):
    w=wave.open(f);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float64)/32768;return a
def wr(f,a):
    w=wave.open(f,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes());w.close()
m=rd('audio/music.wav')[int(.562*SR)-96:];mus=np.zeros((N,2));n=min(N,len(m));mus[:n]=m[:n];mus[:96]*=np.linspace(0,1,96)[:,None]
# the opening is sparse and quiet: lift it a little so that phones carry it, then ease back before the drop at 10 s
t=np.arange(N)/SR;mus*=np.interp(t,[0,9.4,9.98],[1.3,1.3,1.0])[:,None]
FX={'bounce':(.039,.62),'pop':(.063,.42),'whoosh':(.20,.40),'bell':(.186,.60)};fx=np.zeros((N,2));S={}
for k,(on,g) in FX.items():
    a=rd(f'audio/{k}.wav');a=a/np.abs(a.mean(1)).max();S[k]=(a,on,g)
for k,T,g in json.load(open('renders/cues.json')):
    a,on,g0=S[k];s=int((T-on)*SR);b=a*g0*g
    if s<0:b=b[-s:];s=0
    e=min(N,s+len(b));fx[s:e]+=b[:e-s]
mix=mus+fx
# gentle limiter: 4 ms look-ahead, 80 ms release
def lim(x,c=.84):
    p=np.abs(x).max(1);g=np.minimum(1,c/np.maximum(p,1e-9));w=192;gm=g.copy()
    from numpy.lib.stride_tricks import sliding_window_view as sw
    gm=sw(np.pad(g,(w,w),constant_values=1),2*w+1).min(1);o=np.empty_like(gm);v=1.;r=np.exp(-1/(SR*.08))
    for i,q in enumerate(gm):
        v=min(q,1-(1-v)*r);o[i]=v
    return x*np.convolve(o,np.ones(w)/w,'same')[:,None]
wr('renders/mix-raw.wav',lim(mix*1.15));wr('renders/music-only.wav',mus);wr('renders/sfx-only.wav',fx);print('cues',len(json.load(open('renders/cues.json'))),'peak in',round(float(np.abs(mix).max()),2))
