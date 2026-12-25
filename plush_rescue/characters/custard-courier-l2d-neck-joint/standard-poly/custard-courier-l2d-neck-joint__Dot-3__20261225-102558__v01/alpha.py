from PIL import Image
import numpy as np,json,glob
from scipy.ndimage import distance_transform_edt
out={}
for f in sorted(glob.glob('neck-*.png')):
    im=np.array(Image.open(f).convert('RGBA'));a=im[:,:,3];rgb=im[:,:,:3];opaque=a==255;edge=(a>=8)&(a<255);idx=distance_transform_edt(~opaque,return_distances=False,return_indices=True);y,x=np.where(edge)
    v=np.min(rgb[y,x].astype(float)-rgb[idx[0,y,x],idx[1,y,x]].astype(float),axis=1)*a[y,x]/255
    corners=[int(a[0,0]),int(a[0,-1]),int(a[-1,0]),int(a[-1,-1])]
    assert all(c==0 for c in corners) and opaque.any() and edge.any() and (v>20).sum()==0
    assert a.shape==((2048,2048) if f=='neck-front.png' else (768,768))
    out[f]={'dimensions':list(a.shape),'corner_alpha':corners,'opaque':int(opaque.sum()),'partial_edge':len(y),'max_weighted_brightening':float(v.max()),'above20':int((v>20).sum())}
assert len(out)==5
with open('alpha-check.json','w') as f:json.dump(out,f,indent=2)
print(out)
