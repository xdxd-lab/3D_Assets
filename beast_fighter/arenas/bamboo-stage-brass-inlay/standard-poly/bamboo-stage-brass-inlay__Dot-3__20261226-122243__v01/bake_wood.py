import numpy as np, os
from PIL import Image
O=os.path.dirname(os.path.abspath(__file__))
N=768
x=np.linspace(0,1,N)[None,:];y=np.linspace(0,1,N)[:,None]
t=2*np.pi*x;v=2*np.pi*y
# Original periodic walnut grain: elongated longitudinal ribbons, no external image.
warp=.055*np.sin(2*v)+.022*np.sin(5*v+1.5*np.sin(t))+.011*np.sin(11*v+2*t)
grain=.49+.16*np.sin(17*(t+warp))+.13*np.sin(31*(t+warp)+.5*np.sin(4*v))+.07*np.sin(73*(t+warp)+.8*np.cos(3*v))+.05*np.sin(124*t+1.9*np.sin(7*v))+ .045*np.cos(10*t+2*v)
board=(np.floor(x*4).astype(int)%2)*.022+(np.floor(y*2).astype(int)%2)*.012
r=.26+.105*grain+board;g=.177+.075*grain+board*.65;b=.119+.056*grain+board*.45
im=np.rint(np.clip(np.stack([r,g,b],axis=-1),0,1)*255).astype('uint8')
im[:,-1]=im[:,0];im[-1]=im[0]
Image.fromarray(im,'RGB').save(O+'/walnut-grain.png',optimize=True)
print('wood tile',im.shape,im.min(axis=(0,1)),im.max(axis=(0,1)))
