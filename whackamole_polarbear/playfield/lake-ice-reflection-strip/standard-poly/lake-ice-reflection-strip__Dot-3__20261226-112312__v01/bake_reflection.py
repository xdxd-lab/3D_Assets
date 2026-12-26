from PIL import Image
import numpy as np, math, os
O=os.path.dirname(os.path.abspath(__file__))
W,H=1024,256
x=np.linspace(0,1,W)[None,:];y=np.linspace(-1,1,H)[:,None]
t=2*np.pi*x
# tileable in X; zero opacity in Y at both edges
env=np.maximum(0,1-y*y)**2
ribbons=np.zeros((H,W))
for n,(center,amp,freq,width,phase) in enumerate([(-.62,.08,2,.038,.4),(-.38,.11,1,.052,1.3),(-.20,.09,3,.035,2.2),(.08,.145,2,.06,.5),(.34,.085,3,.042,2.7),(.52,.07,1,.045,3.1),(.72,.08,2,.039,1.8)]):
 wave=center+amp*np.sin(freq*t+phase)+.022*np.sin((freq+3)*t+phase)
 waviness=.48+.27*np.cos((n%3+1)*t+phase)+.16*np.cos((5+n%3)*t-phase)
 ribbons+=np.exp(-((y-wave)/width)**2)*waviness
# Irregular wispy shimmer, intentionally not specular ray-traced reflection texture.
mottling=(.50+.28*np.cos(3*t+5*y)+.15*np.sin(7*t-7*y)+.07*np.cos(15*t+13*y))
a=env*np.clip(.035+.18*ribbons+.035*mottling,0,.27)
hue=.5+.5*np.sin(t+3*y+.52*np.sin(2*t))
rgb=np.stack([.71+.09*hue,.82+.035*hue,.91+.035*hue],axis=-1)
rgba=np.concatenate([rgb,np.broadcast_to(a,(H,W))[...,None]],axis=-1)
q=np.rint(np.clip(rgba,0,1)*255).astype('uint8')
q[0,:,3]=q[-1,:,3]=0
q[q[...,3]==0,:3]=0
q[:,-1,:]=q[:,0,:]
Image.fromarray(q,'RGBA').save(O+'/reflection-rgba.png',optimize=True)
assert np.array_equal(q[:,0],q[:,-1])
print('alpha',q[...,3].min(),q[...,3].max(),q[...,3].mean(), 'edge delta', np.abs(q[:,1].astype(int)-q[:,-2]).max())
