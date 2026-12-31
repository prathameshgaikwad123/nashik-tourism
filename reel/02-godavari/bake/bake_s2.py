import json,sys,math,numpy as np,rasterio
from rasterio.vrt import WarpedVRT
from rasterio.enums import Resampling
from rasterio.windows import from_bounds
from rasterio.transform import from_origin
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
name,w,s,e,n,res=sys.argv[1],*map(float,sys.argv[2:7])
R=6378137;mx=lambda l:math.radians(l)*R;my=lambda l:math.asinh(math.tan(math.radians(l)))*R
X0,X1,Y0,Y1=mx(w),mx(e),my(s),my(n);W=round((X1-X0)/res);H=round((Y1-Y0)/res)
sc=json.load(open('scenes.json'))
order=[(t,'2026-11-09') for t in('43QDD','43QCD','43QDC','43QCC','43QED','43QEC','43QCB','43QDB','43QEB')]+[(t,'2026-11-07') for t in('43QCD','43QCC','43QCB','43QBD','43QBC','43QBB')]
tr=from_origin(X0,Y1,res,res)
def rd(a):
    t,d=a
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MAX_RETRY=4,GDAL_HTTP_RETRY_DELAY=1,CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',AWS_NO_SIGN_REQUEST='YES'):
        with rasterio.open(sc[t][d][2]) as src, WarpedVRT(src,crs='EPSG:3857',transform=tr,width=W,height=H,resampling=Resampling.bilinear if res<=40 else Resampling.average,nodata=0) as v: return a,v.read()
with ThreadPoolExecutor(5) as p: L=dict(p.map(rd,order))
import os
out=np.zeros((H,W,3),'f4');have=np.zeros((H,W),bool);GF='gains.json';G=json.load(open(GF)) if name!='dist' else {}
for k in order:                                              # every tile is matched to its neighbours once, on the district mosaic
    a=L[k].transpose(1,2,0).astype('f4');ok=(a.min(2)>0);q='_'.join(k)
    if name=='dist':
        o=ok&have;G[q]=[[1,0]]*3
        if o.sum()>800:
            G[q]=[]
            for c in range(3):
                x=a[...,c][o];y=out[...,c][o];g=float(np.clip((np.percentile(y,85)-np.percentile(y,15))/(np.percentile(x,85)-np.percentile(x,15)),.6,1.6));G[q].append([g,float(np.median(y)-g*np.median(x))])
    if q not in G: continue
    for c in range(3): a[...,c]=np.clip(a[...,c]*G[q][c][0]+G[q][c][1],1,255)
    m=ok&~have;out[m]=a[m];have|=m
if name=='dist': json.dump(G,open(GF,'w'));print({k:[round(v[0],2) for v in g] for k,g in G.items()})
print(name,W,H,'covered',have.mean().round(4))
Image.fromarray(np.clip(out,0,255).astype('u1')).save(f'out/{name}_raw.png',compress_level=1)
json.dump(dict(x0=X0,y1=Y1,res=res,w=W,h=H),open(f'out/{name}.json','w'))
