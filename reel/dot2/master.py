# python3 dot2/master.py : music + effects -> renders/mix-final.wav (-14 LUFS, true peak under -1 dBTP). Effects lead when the dot is lost and at the break; everywhere else the music leads and makes room.
import json,os,numpy as np,pyloudnorm as pl
from scipy.io import wavfile
from scipy.signal import resample_poly
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../renders/';SR=48000
def rd(f):
    a=wavfile.read(R+f)[1].astype(float);return a/2**31 if abs(a).max()>10 else a
m,x=rd('music-final.wav'),rd('sfx-final.wav');n=len(m);t=np.arange(n)/SR*30;db=lambda v:10**(v/20)
auto=np.interp(t,[0,272,276,300,360,397,442,446,474,487,487.5,517,517.4,676,697,734,735,840],[-1.3,-1.3,-.2,0,0,-2.5,-4.5,-4.5,-3,-1,-.5,-.5,1.1,1.1,0,0,1,0]);fx=np.interp(t,[0,340,397,442,487,517,520,840],[3,4,3,2.5,2,2,4,4])
m=m*db(auto)[:,None];x=x*db(fx)[:,None]
e=gaussian_filter1d(maximum_filter1d(abs(x).max(1),int(.012*SR)),int(.018*SR));duck=1-.42*np.clip((e-.03)/.22,0,1);m*=duck[:,None]          # up to -4.7 dB under a hit
a=m+x
def limit(a,c):
    u=np.stack([resample_poly(a[:,k],4,1) for k in(0,1)],1);pk=abs(u).max(1).reshape(-1,4).max(1);g=np.minimum(1,c/np.maximum(pk,1e-9));w=int(.004*SR);g=-maximum_filter1d(-g,2*w+1);g=gaussian_filter1d(g,w*.45);return a*g[:,None],-20*np.log10(g.min())
M=pl.Meter(SR);G=1
for _ in range(6):
    y,gr=limit(a*G,db(-1.35));G*=db(-14-M.integrated_loudness(y))
tp=max(abs(resample_poly(y[:,k],8,1)).max() for k in(0,1));y[-48:]*=np.linspace(1,0,48)[:,None];y[:48]*=np.linspace(0,1,48)[:,None]
wavfile.write(R+'mix-final.wav',SR,(y*(2**31-1)).astype('i4'));sm,sx=m*G*.85,x*G*.85
for q,f in((sm,'music-for-film.wav'),(sx,'sfx-for-film.wav')):wavfile.write(R+f,SR,(np.clip(q,-.99,.99)*(2**31-1)).astype('i4'))
print('LUFS',round(M.integrated_loudness(y),2),'true peak',round(20*np.log10(tp),2),'dBTP, most limiting',round(gr,1),'dB, length',n/SR)
c=json.load(open(H+'/../data/cues.json'));s=y[int(448/30*SR):int(461.5/30*SR)];print('silence peak',abs(s).max());print('clipped samples',int((abs(y)>=.999).sum()),'over in stems',int((abs(sm)>.99).sum()),int((abs(sx)>.99).sum()))
