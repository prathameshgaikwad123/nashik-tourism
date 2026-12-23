"""Cut the night paintings into tiles and list the lamps that the browser makes flicker."""
import json,math
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image
J=[]
import numpy as np
def soft(m): # as in slice.py
    W_,H_=m.size;f=300*W_/5000;r=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/f,0,1);e=lambda t:t*t*(3-2*t);a=np.minimum(e(r(W_))[None,:],e(r(H_))[:,None]);q=m.convert('RGBA');q.putalpha(Image.fromarray((a*255).astype(np.uint8)));return q
for f,b,t,(w,h) in(('map-night.png','nm','n',(1250,750)),('district-night.png','em','e',(900,725)),('pan-night.png','qm','q',(900,725))):
    m=Image.open(f).convert('RGB');m4=m.resize((w*4,h*4),3);m=m.resize((w*2,h*2),3)
    if t=='n':m4,m=soft(m4),soft(m)
    J.append((m,b,76))
    J+=[(m4.crop((x*w,y*h,x*w+w,y*h+h)),f'{t}{y}{x}',80) for y in range(4) for x in range(4)]
with X(4) as e:list(e.map(lambda j:j[0].save(f'site/img/{j[1]}.webp',quality=j[2],method=5),J))
S,C=math.sin(math.radians(41)),math.cos(math.radians(41));K={'d':0,'a':1,'b':2}
for f,o in(('tn','lights'),('tnp','lights-pan')):
    L=[[round(x),round(z*S-y*C),K[k]] for x,y,z,r,i,a,b,c,k in json.load(open(f+'/i.json'))['lamps'] if k in K]
    open(f'site/img/{o}.json','w').write(json.dumps(L,separators=(',',':')));print(len(L),'moving lamps')
