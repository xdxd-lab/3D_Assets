from PIL import Image
import numpy as np,json
results={}
for f in ['eye-open.png','eye-half.png','eye-closed.png','eye-yaw-minus15.png','eye-yaw-plus15.png']:
    im=np.array(Image.open(f).convert('RGBA'))
    a=im[:,:,3];opaque=a==255;edge=(a>=8)&(a<255)
    white=(im[:,:,:3].min(axis=2)>225)&edge
    corners=[int(a[0,0]),int(a[0,-1]),int(a[-1,0]),int(a[-1,-1])]
    assert all(c==0 for c in corners) and opaque.any() and edge.any() and white.sum()==0
    assert a.shape==((768,768) if 'yaw' in f else (2048,2048))
    results[f]={'dimensions':list(a.shape),'corner_alpha':corners,'opaque':int(opaque.sum()),'partial_edge':int(edge.sum()),'near_white_edge':int(white.sum())}
with open('alpha-check.json','w') as f:json.dump(results,f,indent=2)
print(results)
