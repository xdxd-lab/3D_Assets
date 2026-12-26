"""Deterministic original textile raster bake; no external image inputs."""
from PIL import Image,ImageDraw
import numpy as np,math
W,H=1024,614
im=Image.new('RGB',(W,H),(43,88,116));d=ImageDraw.Draw(im)
# Repeated woven band, soft glacial colors.
d.rounded_rectangle((12,12,W-13,H-13),radius=52,outline=(180,210,218),width=14)
d.rounded_rectangle((37,37,W-38,H-38),radius=39,outline=(87,139,165),width=7)
d.rounded_rectangle((56,56,W-57,H-57),radius=30,outline=(175,158,202),width=10)
d.rounded_rectangle((81,81,W-82,H-82),radius=18,outline=(116,178,187),width=4)
for x in range(106,W-100,52):
 for y in (75,H-76):
  d.polygon([(x,y-10),(x+11,y),(x,y+10),(x-11,y)],fill=(205,222,219))
def snow(cx,cy,r,col):
 for i in range(6):
  a=i*math.pi/3;ux,uy=math.cos(a),math.sin(a);px,py=-uy,ux
  end=(cx+r*ux,cy+r*uy)
  d.line([(cx,cy),end],fill=col,width=max(5,round(r*.075)))
  for f in (.52,.77):
   bx,by=cx+r*f*ux,cy+r*f*uy
   for sign in (-1,1):
    tx=bx-.22*r*ux+.20*r*px*sign;ty=by-.22*r*uy+.20*r*py*sign
    d.line([(bx,by),(tx,ty)],fill=col,width=max(4,round(r*.06)))
  d.ellipse((end[0]-4,end[1]-4,end[0]+4,end[1]+4),fill=col)
 d.ellipse((cx-r*.11,cy-r*.11,cx+r*.11,cy+r*.11),fill=col)
snow(W//2,H//2,156,(216,235,231))
snow(225,H//2,76,(145,194,205));snow(W-225,H//2,76,(145,194,205))
# Woven warp/weft, alternate which strand lies above at each crossover.
yy,xx=np.mgrid[:H,:W];period=6.0
u=xx/period;v=yy/period;ix=np.floor(u).astype(int);iy=np.floor(v).astype(int)
du=u-ix-.5;dv=v-iy-.5;warp=np.exp(-8*du**2);weft=np.exp(-8*dv**2)
over=(ix+iy)%2==0
h=(np.where(over,.75*warp+.25*weft,.25*warp+.75*weft))*.00055
# A subtle long fiber variation makes the pattern read as yarn rather than grids.
fiber=.96+.04*np.sin(2*math.pi*(xx/29+yy/47));rng=np.random.default_rng(411)
rgb=np.array(im,dtype=np.float32)*(0.76+.28*h/.00055)[...,None]*fiber[...,None]+rng.normal(0,.65,(H,W,1))
Image.fromarray(np.uint8(np.clip(rgb,0,255)),'RGB').save('woven-basecolor.png',optimize=True)
dy,dx=np.gradient(h,.45/H,.75/W)
n=np.stack([-dx,dy,np.ones_like(dx)],axis=-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
Image.fromarray(np.uint8(np.clip((n*.5+.5)*255,0,255)),'RGB').save('woven-normal.png',optimize=True)
print('BAKE_OK',W,H,'height_range_m',float(h.min()),float(h.max()))
