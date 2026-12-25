from PIL import Image
import numpy as np
from scipy.ndimage import distance_transform_edt
from pathlib import Path
import json
R={}
for p in sorted(list(Path('.').glob('muzzle-*.png'))+list(Path('.').glob('nose-*.png'))):
 im=Image.open(p);a=np.array(im);assert im.mode=='RGBA'
 assert im.size==((768,768) if 'yaw' in p.name else (2048,2048))
 al=a[:,:,3];edge=(al>7)&(al<255);opaque=al==255
 assert all(al[y,x]==0 for x,y in ((0,0),(0,-1),(-1,0),(-1,-1))) and opaque.any() and edge.any()
 # evaluate potential white fringe by weighted positive lift of all RGB channels
 # relative to nearest opaque sample, rather than rejecting the intended cream color.
 near=distance_transform_edt(~opaque,return_distances=False,return_indices=True)
 y,x=near[:,edge]
 lift=((a[edge,:3].astype(float)-a[y,x,:3].astype(float)).min(1)*al[edge]/255).clip(0)
 initial=float(np.percentile(lift,99));adjust=lift>12
 # For alpha-edge samples with a white lift, bleed the closest opaque RGB;
 # preserve alpha coverage and all opaque pixels.
 ey,ex=np.where(edge);a[ey[adjust],ex[adjust],:3]=a[y[adjust],x[adjust],:3]
 lift=((a[edge,:3].astype(float)-a[y,x,:3].astype(float)).min(1)*al[edge]/255).clip(0)
 assert np.percentile(lift,99)<20
 R[p.name]={'resolution':im.size,'opaque':int(opaque.sum()),'edge':int(edge.sum()),'before_p99':initial,'decontaminated_pixels':int(adjust.sum()),'white_lift_p99':float(np.percentile(lift,99)),'white_lift_max':float(lift.max()),'bbox':Image.fromarray(al).getbbox()}
 a[al==0,:3]=0;Image.fromarray(a).save(p,optimize=True)
for p in Path('.').glob('qa-face-*.png'):
 a=np.array(Image.open(p));a[a[:,:,3]==0,:3]=0;Image.fromarray(a).save(p,optimize=True)
json.dump(R,open('alpha-check.json','w'),indent=2);print(R)
