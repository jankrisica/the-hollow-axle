"""Own drawing: a paint chip in five coats, top to bottom blue, red, blue, green, blue, then bare aluminium."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
W,H,S=1500,860,2;rnd=np.random.default_rng(23);sh=(H*S,W*S)
def noise(*o):
    out=np.zeros(sh,np.float32)
    for sig,amp in o:
        n=G(rnd.standard_normal((sh[0]//4,sh[1]//4)).astype(np.float32),sig/4*S);n=n/n.std()
        out+=np.asarray(Image.fromarray(n).resize((sh[1],sh[0]),Image.BICUBIC))*amp
    return out
yy,xx=np.mgrid[0:sh[0],0:sh[1]].astype(np.float32)/S
t=np.deg2rad(-14);x=xx-790;y=yy-440;u=x*np.cos(t)-y*np.sin(t);v=x*np.sin(t)+y*np.cos(t)
base=np.hypot(u/620,v/300)+noise((70,.13),(24,.055),(8,.022))
hexa=lambda c:np.array([int(c[k:k+2],16) for k in(1,3,5)],np.float32)
def coat(c,g): return hexa(c)*(1+noise((160,.05),(3,g))[...,None])
im=coat('#2b5a8c',.03)
for c,lim in(('#8f3a30',.98),('#45779f',.80),('#34573f',.66),('#7ea3bd',.40),('#b9bdbd',.24)):
    e=(lim+noise((30,.035),(9,.018),(3,.006))-base)*300     # px inside the chip edge
    m=np.clip(e+.5,0,1)[...,None]
    shade=1-.5*np.exp(-np.clip(e,0,None)/7)*(e>0)            # shadow under the coat above
    rim=1+.22*np.exp(-np.clip(-e,0,None)/3)*(e<=0)           # light on the broken edge
    im=im*rim[...,None]*(1-m)+coat(c,.035)*shade[...,None]*m
Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((W,H),Image.LANCZOS).save('src/assets/paint-layers.jpg',quality=88)
