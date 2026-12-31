# python3 voice.py <take.json> : cuts a recorded take into its 13 phrases, tightens them and puts each on the film's fixed slot -> renders/voice.wav
# <take.json> is the answer of ElevenLabs /with-timestamps for script.txt. The picture never has to be rendered again for a new voice.
import sys,json,base64,subprocess,os,numpy as np
from scipy.io import wavfile
H=os.path.dirname(os.path.abspath(__file__));SR=48000;END=30
SLOT=[.55,1.6,3.35,5.85,7.45,9.6,11.5,13.6,16.75,18.4,20.0,23.05,27.1];ROOM=[.95,1.65,1.7,1.5,1.95,1.75,2.0,3.0,1.6,1.45,2.95,3.75,2.6]
PH=[l.strip() for l in open(H+'/script.txt',encoding='utf-8') if l.strip()]
d=json.load(open(sys.argv[1]));raw=subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar',str(SR),'-f','f32le','-'],input=base64.b64decode(d['audio_base64']),capture_output=True,check=True).stdout
a=np.frombuffer(raw,'f4').astype(float);al=d['alignment'];t=''.join(al['characters']);st=al['character_start_times_seconds'];i=0;B=[]
for p in PH:
    j=t.index(p,i);B.append(st[j]);i=j+len(p)
e=np.sqrt(np.convolve(a*a,np.ones(480)/480,'same'));th=e.max()*.022
B=[0]+[ (lambda lo,hi:lo+int(np.argmin(np.convolve(e[lo:hi],np.ones(2400)/2400,'same')[1200:-1200]))+1200)(int((b-.35)*SR),int((b+.32)*SR))/SR for b in B[1:]]+[len(a)/SR]
out=np.zeros(END*SR);cues=[]
for k,p in enumerate(PH):
    x=a[int(B[k]*SR):int(B[k+1]*SR)];q=np.where(np.sqrt(np.convolve(x*x,np.ones(480)/480,'same'))>th)[0];x=x[max(0,q[0]-900):q[-1]+2600]
    # shorten pauses inside a phrase to 0.16 s
    ex=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same'))>th;keep=np.ones(len(x),bool);n=0
    for m in range(len(x)+1):
        if m<len(x) and not ex[m]:n+=1
        else:
            if n>.16*SR and m<len(x):keep[m-n+int(.08*SR):m-int(.08*SR)]=False
            n=0
    cut=np.where(np.diff(keep.astype(int))==-1)[0];y=[];pos=0
    for c in cut:
        r=c+1+np.argmax(keep[c+1:]);y.append(x[pos:c].copy());pos=r
    y.append(x[pos:].copy())
    for s in y:s[:240]*=np.linspace(0,1,240);s[-240:]*=np.linspace(1,0,240)
    x=np.concatenate(y);dur=len(x)/SR;f=float(np.clip(dur/ROOM[k],1.0,1.18))
    if f>1.005:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={f:.4f}','-f','f32le','-'],input=x.astype('f4').tobytes(),capture_output=True,check=True).stdout,'f4').astype(float)
    x=x/np.sqrt((x[abs(x)>th]**2).mean())*.13;o=int(SLOT[k]*SR)-900;m=min(len(out)-o,len(x));out[o:o+m]+=x[:m];en=SLOT[k]+len(x)/SR
    nx=(SLOT+[END])[k+1];print(f'{SLOT[k]:6.2f} -{en:6.2f}  x{f:.2f} {"LATE" if en>nx+.12 else ""} {p}');cues.append([SLOT[k],round(en,2),p])
wavfile.write(H+'/renders/voice.wav',SR,(np.clip(out,-1,1)*32767).astype('i2'))
