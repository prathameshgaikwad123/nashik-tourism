"""Cut the night paintings into tiles and list the lamps that the browser makes flicker."""
import json,math
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image
J=[]
for f,b,t,(w,h) in(('map-night.png','nm','n',(1025,570)),('district-night.png','em','e',(900,725)),('pan-night.png','qm','q',(900,725))):
    m=Image.open(f).convert('RGB');m4=m.resize((w*4,h*4),3);J.append((m.resize((w*2,h*2),3),b,76))
    J+=[(m4.crop((x*w,y*h,x*w+w,y*h+h)),f'{t}{y}{x}',80) for y in range(4) for x in range(4)]
with X(4) as e:list(e.map(lambda j:j[0].save(f'site/img/{j[1]}.webp',quality=j[2],method=5),J))
S,C=math.sin(math.radians(41)),math.cos(math.radians(41));K={'d':0,'a':1,'b':2}
for f,o in(('tn','lights'),('tnp','lights-pan')):
    L=[[round(x),round(z*S-y*C),K[k]] for x,y,z,r,i,a,b,c,k in json.load(open(f+'/i.json'))['lamps'] if k in K]
    open(f'site/{o}.json','w').write(json.dumps(L,separators=(',',':')));print(len(L),'moving lamps')
