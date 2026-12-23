"""Paint the night: moonlight, then every lamp lights the walls, steps and water around it. python3 night.py [district]"""
import json,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1, map_coordinates as mc
A=(sys.argv[1:] or [''])[0];D=bool(A);T={'pan':'tnp','district':'tnd','':'tn'}[A];J=json.load(open(T+'/i.json'));k=J['k'];ox=J['ox'];oy=J.get('oy',0);W0,H0=(3600,2900) if D else (5000,3000);W,H=round(W0*k),round(H0*k)
S=np.sin(np.radians(41));C=np.cos(np.radians(41))
# the large picture is worked at the size its pieces are cut from, or it would not fit in memory
k0=k;K1=1.4 if not A and k>1.4 else k;W1,H1=round(W0*K1),round(H0*K1)
def load(n):
    im=Image.new('RGB',(W,H))
    for i,(x,y) in enumerate(J['l']):im.paste(Image.open(f'{T}/{n}{i}.png').convert('RGB'),(x,y))
    if K1!=k0:im=im.resize((W1,H1),{'hgt':0,'nrm':4}.get(n,3)) # heights must not be mixed, everything else may be
    return np.asarray(im)
f=lambda a:a.astype(np.float32)/255
moon,alb,emi,nrm,hgt=map(load,['moon','alb','emi','nrm','hgt'])
k,W,H=K1,W1,H1
h=(hgt[...,0].astype(np.float32)+hgt[...,1].astype(np.float32)/255)/255*520-10;solid=hgt[...,2]>127
N=nrm.astype(np.float32)/127.5-1;alb=f(alb);emi=f(emi);moon=f(moon)
# water: the blues of the river, the lake and the tanks
r,g,b=alb[...,0],alb[...,1],alb[...,2];water=gf(((b>r+.22)&(b>g+.06)&(g>r+.08)&(N[...,1]>.9)&(h<14)).astype(np.float32),.8*k)
paper=(np.abs(alb-np.array([241,238,230],np.float32)/255).sum(-1)<.016)&~solid
# light from every lamp, by true distance in three dimensions
light=np.zeros((H,W,3),np.float32);lamps=J['lamps'];rows=np.array_split(np.arange(H),8)
def band(R):
    y0,y1=R[0],R[-1]+1
    for x,y,z,rad,i,cr,cg,cb,kind in lamps:
        px=(x-ox)*k;py=(z*S-y*C-oy)*k;q=rad*2.9*k;a=max(0,int(px-q));c=min(W,int(px+q)+1);u=max(y0,int(py-q*.95));v=min(y1,int(py+q*.95)+1)
        if a>=c or u>=v:continue
        hh=h[u:v,a:c];wx=(np.arange(a,c,dtype=np.float32)/k+ox)[None];wz=(np.arange(u,v,dtype=np.float32)[:,None]/k+oy+hh*C)/S
        dx=x-wx;dy=y-hh;dz=z-wz;d2=dx*dx+dy*dy+dz*dz;R2=(rad*2.9)**2;w=np.clip(1-d2/R2,0,1)
        n=N[u:v,a:c];nl=(n[...,0]*dx+n[...,1]*dy+n[...,2]*dz)/np.sqrt(d2+1);e=i*w*w/(1+d2/(rad*rad))*(.30+.95*np.clip(nl,0,1))
        light[u:v,a:c]+=e[...,None]*np.array([cr,cg,cb],np.float32)
with X(4) as e:list(e.map(band,rows))
L=light.max(-1,keepdims=True)+1e-6;light=light/L*(1.32*(1-np.exp(-L*.72)))*np.array([1.05,.84,.55],np.float32) # bright places glow amber, they never burn out
mg=moon.mean(-1,keepdims=True);moon=(mg+(moon-mg)*.62)*np.array([.50,.60,.98],np.float32)
night=moon*1.0+alb*light
# deep indigo paper beyond the painting
P=np.array([21,21,50],np.float32)/255
pm=gf(paper.astype(np.float32),1.2*k)[...,None]
wv=gf(np.random.default_rng(3).standard_normal((H,W)).astype(np.float32),(1.1*k,7*k));wv/=wv.std()
# water keeps the sky in it and pulls every light into a long shaking reflection
src=emi*1.6+np.clip(night-.40,0,None)*.35
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);sx=xx+wv*3.2*k
def refl(c):
    a=g1(src[...,c],9*k,axis=0)*1.5+g1(src[...,c],24*k,axis=0)*1.7;a=np.roll(a,round(12*k),0);return mc(gf(a,(0,1.1*k)),[yy,sx],order=1,mode='nearest')
with X(3) as e:rf=np.stack(list(e.map(refl,range(3))),-1)
sky=np.array([.045,.085,.215],np.float32)*(1+.16*wv[...,None]);w=water[...,None];night=night*(1-w)+w*(sky*(1-np.clip(rf.max(-1,keepdims=True)*2.2,0,.75))+night*.30+rf*np.array([1,.80,.5],np.float32)*np.clip(1.9+1.1*wv[...,None],0,4))
night=night*(1-emi.max(-1,keepdims=True)*.9)+emi*1.12
# glow in the air around lights
em=emi**1.2;bl=sum(np.stack([gf(em[...,c],s*k) for c in range(3)],-1)*q for s,q in((1.6,.34),(6,.26),(20,.22),(60,.20)))
night=night*(1-pm)+P*pm+bl*(1-.35*pm)
pk=night.max(-1,keepdims=True)+1e-6;tk=np.where(pk>.7,.7+.3*(1-np.exp(-(pk-.7)/.3)),pk);night=night/pk*tk+np.clip(pk-1,0,1.2)*np.array([.0,.10,.16],np.float32)
m=night.mean(-1,keepdims=True);night=m+(night-m)*1.12
# the same hand-painted wobble and brush as the day, so one can fade into the other
r=np.random.default_rng(4);G=lambda s:(lambda q:q/q.std())(gf(r.standard_normal((H,W)).astype(np.float32),s))
dx=G(5*k)*.5*k+G(1.4*k)*.13*k;dy=G(5*k)*.5*k+G(1.4*k)*.13*k
night=np.stack([mc(night[...,c],[yy+dy,xx+dx],order=1,mode='nearest') for c in range(3)],-1)
brush=(G((.7*k,5*k))*.5+G((2.2*k,1*k))*.35+G(14*k)*.6)[...,None];fine=G(.45*k)[...,None];q=1-pm
night=night*(1+q*(brush*.040+fine*.020));night=np.where(pm>.985,P+bl*.65,night)
# fade the last few steps into the plain night, so the picture has no visible edge
ex=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))/k;ed=(np.clip((ex-45)/210,0,1)**1.4 if A=='pan' else np.clip((ex-6)/60,0,1))[...,None];night=P+(night-P)*ed
Image.fromarray(np.clip(night*255+.5,0,255).astype(np.uint8)).save({'pan':'pan-night.png','district':'district-night.png','':'map-night.png'}[A])
