import json,math,glob,sys,numpy as np
from PIL import Image,ImageFilter
import os;OUT=os.path.dirname(os.path.abspath(__file__))+'/../map/'
P0=np.array([20,9,26.]);P1=np.array([255,240,214.])
def grade(a,exp=1.,sat=1.,gam=1.):
    a=np.clip(a.astype('f4')/255*exp,0,1);l=(a@np.array([.3,.59,.11],'f4'))[...,None]
    k=np.clip((a[...,1:2]-np.maximum(a[...,:1],a[...,2:]*.98))*9-.35,0,.8);a=a*(1-k)+l*np.array([.62,.82,.86],'f4')*k   # algae-green lakes
    a=l+(a-l)*sat;warm=np.clip(a[...,:1]-a[...,1:2],0,1);a=a-warm*np.array([.45,-.12,-.10],'f4');a=np.clip(a,0,1)**gam;l=np.clip(l,0,1)**gam
    sh=(1-l)**3;a=a*(1-sh*.55)+sh*.55*(P0/255)*1.25            # shadows fall into the site's plum
    a=a*(np.array([1.06,1.0,.93])*l+np.array([1.0,.97,1.04])*(1-l))
    return np.clip(a,0,1)
def feather(h,w,f):
    r=lambda n:np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/f,0,1);k=lambda t:t*t*(3-2*t)
    return k(r(h))[:,None]*k(r(w))[None]
def bm(z):
    F=glob.glob(f'bm/{z}_*');K=[tuple(map(int,f[3:-4].split('_')))[1:] for f in F];x0=min(k[0] for k in K);y0=min(k[1] for k in K);x1=max(k[0] for k in K);y1=max(k[1] for k in K)
    im=Image.new('RGB',((x1-x0+1)*256,(y1-y0+1)*256))
    for f,(x,y) in zip(F,K): im.paste(Image.open(f),((x-x0)*256,(y-y0)*256))
    res=2*math.pi*6378137/256/2**z;return im,dict(x0=-math.pi*6378137+x0*256*res,y1=math.pi*6378137-y0*256*res,res=res,w=im.width,h=im.height)
n=sys.argv[1]
if n in('b6','b8'):
    im,M=bm(int(n[1]));a=grade(np.asarray(im),.92,.85,1.12);al=feather(*a.shape[:2],1 if n=='b6' else 260)
else:
    im=Image.open(f'out/{n}_raw.png');M=json.load(open(f'out/{n}.json'))
    r=np.asarray(im);valid=(r.max(2)>0)
    a=grade(r,.92 if n=='dist' else 1.18,.95,1.12);F={'dist':420,'river':330,'trim':300,'ram':260}[n];al=feather(*a.shape[:2],F)
    if not valid.all(): 
        v=Image.fromarray((valid*255).astype('u1')).filter(ImageFilter.MinFilter(5));v=v.resize((v.width//8,v.height//8)).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.GaussianBlur(14)).resize(im.size);al=al*(np.asarray(v)/255.)
Image.fromarray(np.dstack([(a*255+.5).astype('u1'),(al*255).astype('u1')])).save(OUT+n+'.webp',quality=88,method=2)
json.dump(M,open(f'out/{n}.json','w'));print(n,im.size,a.mean((0,1)).round(3))
