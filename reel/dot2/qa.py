# python3 dot2/qa.py film.mp4 : what must be true before a film is sent. Prints FAIL lines and exits 1 if something is wrong. Also writes <film>-sheet.jpg: LOOK at it.
import sys,subprocess,json,os,numpy as np,pyloudnorm as pl
from scipy.signal import resample_poly
f=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));bad=0;ff=lambda *a:subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f,*a],check=True,capture_output=True).stdout
def ok(t,c,v):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,v)
i=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-of','json',f],capture_output=True,text=True).stdout)['streams'];v=[s for s in i if s['codec_type']=='video'][0];fps=eval(v['r_frame_rate']);C=json.load(open(H+'/../data/cues.json'));L=C['END']/30
ok('length',abs(int(v['nb_frames'])/fps-L)<.02,f"{int(v['nb_frames'])/fps:.2f} s, {v['width']}x{v['height']}, {fps:.0f} fps")
A=np.frombuffer(ff('-vf','scale=108:192','-pix_fmt','gray','-f','rawvideo','-'),'u1').reshape(-1,192,108).astype(float);d=np.r_[0,abs(np.diff(A,axis=0)).mean((1,2))]
j=[round(k/fps,2) for k in range(2,len(d)-1) if d[k]>12 and d[k]>2.8*max(d[k-1],d[k+1])];ok('no one-frame jumps',not j,j);ok('last frame meets the first',abs(A[-1]-A[0]).mean()<.5,round(abs(A[-1]-A[0]).mean(),3))
if any(s['codec_type']=='audio' for s in i):
    a=np.frombuffer(ff('-f','f32le','-ac','2','-ar','48000','-'),'f4').reshape(-1,2).astype(float);l=pl.Meter(48000).integrated_loudness(a);t=20*np.log10(max(abs(resample_poly(a[:,c],4,1)).max() for c in(0,1)))
    ok('loudness',-15<l<-12.5,f'{l:.1f} LUFS');ok('true peak',t<-.9,f'{t:.2f} dBTP')
    if 'silence' in C:q=a[int((C['silence'][0]+3)/30*48000):int((C['silence'][1]-1)/30*48000)];ok('the silence is silent',abs(q).max()<1e-3,abs(q).max())
ff('-vf',f"select='not(mod(n-3,{round(fps*.7)}))',scale=230:-1,tile=10x4",'-frames:v','1',f.rsplit('.',1)[0]+'-sheet.jpg');sys.exit(bad>0)
