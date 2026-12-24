# python3 dot2/join.py <dir> <out.mp4> [fps, default 60] : averages the moments of each frame in linear light, writes H.264
import sys,glob,os,subprocess,numpy as np
from itertools import groupby
from multiprocessing import Pool
from PIL import Image
d,o=sys.argv[1:3];R=sys.argv[3] if len(sys.argv)>3 else '60';x=np.arange(256)/255;L=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4).astype('f4')
def one(F):
    F=list(F);a=np.asarray(Image.open(F[0]).convert('RGB'))
    if len(F)==1:return a.tobytes(),a.shape
    s=sum(L[np.asarray(Image.open(f).convert('RGB'))] for f in F)/len(F);r=np.where(s<=.0031308,s*12.92,1.055*np.power(s,1/2.4)-.055)
    return (r*255+.5).clip(0,255).astype('u1').tobytes(),a.shape
if __name__=='__main__':
    G=[list(g) for _,g in groupby(sorted(glob.glob(d+'/*.jpg')),lambda f:os.path.basename(f)[:4])]
    with Pool(4) as p:
        q=None
        for b,(h,w,_) in p.imap(one,G,2):
            if q is None:q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',R,'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',o],stdin=subprocess.PIPE)
            q.stdin.write(b)
        q.stdin.close();q.wait()
    print(len(G),'frames')
