"""Join tiles and give them a painted surface: soft wobble on edges, dry-brush grain, paper tooth."""
import json,sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
i=0;A=(sys.argv[1:] or [''])[0];D=bool(A);t={'pan':'tp','district':'td','':'t'}[A]
i=json.load(open(f'{t}/i.json'));k=i['k'];W,H=[round(v*k) for v in((3600,2900) if D else(5000,3000))];im=Image.new('RGB',(W,H))
for n,(x,y) in enumerate(i['l']): im.paste(Image.open(f'{t}/{n}.png').convert('RGB'),(x,y))
a=np.asarray(im).astype(np.float32);r=np.random.default_rng(4);N=lambda s:(lambda q:q/q.std())(gf(r.standard_normal((H,W)).astype(np.float32),s))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);dx=N(5*k)*.5*k+N(1.4*k)*.13*k;dy=N(5*k)*.5*k+N(1.4*k)*.13*k
a=np.stack([mc(a[...,c],[yy+dy,xx+dx],order=1,mode='nearest') for c in range(3)],-1)
paper=np.array([241,238,230]);far=np.clip(np.abs(a-paper).sum(-1)/60,0,1);far=gf(far,.6)[...,None]
brush=(N((.7*k,5*k))*.5+N((2.2*k,1*k))*.35+N(14*k)*.6)[...,None];fine=N(.45*k)[...,None]
a=a*(1+far*(brush*.030+fine*.018))
g=a.mean(-1,keepdims=True);a=g+(a-g)*1.06
if not D: # the country round the city is painted paler, so that Nashik and Trimbakeshwar stand out
    from PIL import ImageDraw,ImageFilter
    q=5;m=Image.new('L',(W//q,H//q),0);d=ImageDraw.Draw(m);d.polygon([(x*k/q,y*k/q) for x,y in json.load(open('city-shape.json'))],fill=255)
    e=lambda x,y,a,b:d.ellipse([(x+1200-a)*k/q,(y+300-b)*k/q,(x+1200+a)*k/q,(y+300+b)*k/q],fill=255)
    for q_ in((-330,1950,440,330),(130,2060,190,150),(3200,-20,280,160),(922,747,215,115),(945,1090,175,165),(2110,-100,150,120),(463,1765,110,75)):e(*q_)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(5*k/q)).resize((W,H),1)).astype(np.float32)[...,None]/255
    g=a.mean(-1,keepdims=True);b=g+(a-g)*.8;b=b+(np.array([240,240,214],np.float32)-b)*.3;a=(b+(a-b)*m).astype(np.float32)
a=np.where(far<.06,paper,a) # clean paper, so tiles and page background meet without a seam
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save({'pan':'pan.png','district':'district.png','':'map.png'}[A])
