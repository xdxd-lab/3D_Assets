from PIL import Image
import numpy as np, json
from scipy.ndimage import distance_transform_edt
results={}
for name in ['torso-front.png','torso-yaw-minus15.png','torso-yaw-plus15.png']:
    im=np.array(Image.open(name).convert('RGBA')); a=im[:,:,3];rgb=im[:,:,:3]; opaque=a==255;edge=(a>=8)&(a<255)
    ids=distance_transform_edt(~opaque,return_distances=False,return_indices=True)
    y,x=np.where(edge); nearest=rgb[ids[0,y,x],ids[1,y,x]].astype(float)
    excess=np.min(rgb[y,x].astype(float)-nearest,axis=1)*a[y,x]/255
    corners=[int(a[0,0]),int(a[0,-1]),int(a[-1,0]),int(a[-1,-1])]
    assert all(c==0 for c in corners) and opaque.any() and edge.any() and (excess>20).sum()==0
    results[name]={'dimensions':list(im.shape[:2]),'corner_alpha':corners,'opaque_pixels':int(opaque.sum()),'edge_pixels_alpha_8_to_254':len(y),'max_weighted_neutral_brightening_255':float(excess.max()),'edge_samples_above_20':int((excess>20).sum()),'median_opaque_rgb':np.median(rgb[opaque],axis=0).tolist()}
    assert im.shape[:2]==((2048,2048) if name=='torso-front.png' else (768,768))
with open('alpha-check.json','w') as f:json.dump(results,f,indent=2)
print(results)
