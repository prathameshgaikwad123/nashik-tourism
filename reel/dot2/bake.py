# python3 dot2/bake.py : reads the dot's rough path from the film, eases it, writes dot2/track.json. Run after any change to film.js or part2.js.
import json,subprocess,os,numpy as np
from scipy.ndimage import gaussian_filter1d as G
here=os.path.dirname(os.path.abspath(__file__));Q=8 # samples per frame
js="""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const O=await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:.1});await p.goto('http://127.0.0.1:8123/reel/dot2/film.html#bake');await p.waitForFunction('window.READY',null,{timeout:180000});return p.evaluate(([w,Q])=>{const n=END*Q+1,a=Math.floor(n*w/4),z=Math.floor(n*(w+1)/4),o=[];for(let i=a;i<z;i++){raw(i/Q);o.push(DOT.map(v=>+v.toFixed(3)))}return o},[w,%d])}));await b.close();console.log(JSON.stringify(O.flat()))})()"""%Q
R=np.array(json.loads(subprocess.run(['node','-e',js],cwd=here,capture_output=True,text=True,check=True).stdout));n=len(R)
x,y,r,st,an=R.T;L=np.log(np.maximum(st,1e-3));a=np.radians(an)*2;sx,sy=L*np.cos(a),L*np.sin(a)
ext=lambda r,sx,sy:(lambda l,t:r*np.sqrt((np.exp(l)*np.sin(t))**2+(np.exp(-l)*np.cos(t))**2))(np.hypot(sx,sy),np.arctan2(sy,sx)/2)
foot=y+ext(r,sx,sy);out=[None]*n;on=r>1;i=0
while i<n:
    if not on[i]:i+=1;continue
    j=i
    while j<n and on[j]:j+=1
    f=lambda v,s:G(v[i:j],s*Q,mode='nearest')
    X,F,Rr=f(x,.75),f(foot,.75),np.exp(f(np.log(np.maximum(r,1)),.75));SX,SY=f(sx,1.15),f(sy,1.15);Y=F-ext(Rr,SX,SY)
    for k in range(i,j):out[k]=[round(float(v[k-i]),3) for v in (X,Y,Rr)]+[round(float(v[k-i]),4) for v in (SX,SY)]
    i=j
json.dump({'n':n,'d':out},open(here+'/track.json','w'),separators=(',',':'))
V=[None if q is None else q for q in out];J=[(k/Q,round(float(np.hypot(V[k][0]-V[k-1][0],V[k][1]-V[k-1][1])),1)) for k in range(1,n) if V[k] and V[k-1]];print(n,'samples; fastest',sorted(J,key=lambda q:-q[1])[:4])
