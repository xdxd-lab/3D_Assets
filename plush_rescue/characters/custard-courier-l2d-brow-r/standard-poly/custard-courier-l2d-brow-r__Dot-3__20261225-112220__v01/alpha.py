from PIL import Image
import numpy as np
from pathlib import Path
import json
out={}
for p in sorted(Path('.').glob('brow-*.png')):
    im=Image.open(p);a=np.array(im);assert im.mode=='RGBA'
    if 'yaw' in p.name:assert im.size==(768,768)
    else:assert im.size==(2048,2048)
    al=a[:,:,3];edge=(al>7)&(al<255);opaque=al==255
    assert all(al[y,x]==0 for x,y in [(0,0),(0,-1),(-1,0),(-1,-1)])
    assert opaque.any() and edge.any()
    assert not ((a[:,:,:3].min(2)>225)&edge).any()
    # Null out unobservable RGB for a deterministic transparent RGBA file.
    a[al==0,:3]=0
    Image.fromarray(a).save(p,optimize=True)
    out[p.name]={'resolution':im.size,'opaque_pixels':int(opaque.sum()),'partial_alpha_pixels':int(edge.sum()),'white_edge_pixels':int(((a[:,:,:3].min(2)>225)&edge).sum()),'bbox':Image.fromarray(al).getbbox()}
json.dump(out,open('alpha-check.json','w'),indent=2)
print(out)
