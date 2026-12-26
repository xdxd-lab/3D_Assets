import json,struct,io
from pathlib import Path
from PIL import Image
import numpy as np
f=open('snowhut-door-mat.glb','rb');f.read(12);n,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(n));n,t=struct.unpack('<II',f.read(8));b=f.read(n);r={'embedded_pixel_checks':{}}
for i in j['images']:
 v=j['bufferViews'][i['bufferView']];im=Image.open(io.BytesIO(b[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']])).convert('RGB')
 name=i['name']+'.png';assert name in ('woven-basecolor.png','woven-normal.png');err=int(np.max(np.abs(np.asarray(im).astype(int)-np.asarray(Image.open(name)).astype(int))));assert err==0;r['embedded_pixel_checks'][name]={'size':im.size,'max_pixel_error':err}
for p in [Path(n) for n in ('preview.png','top.png','side.png','weave-detail.png','qa-door-fit.png')]:
 im=Image.open(p);a=np.array(im);assert im.mode=='RGBA' and min(im.size)>=640 and (a[:,:,3]==255).any()
 if p.name!='weave-detail.png':assert (a[:,:,3]==0).any()
 a[a[:,:,3]==0,:3]=0;Image.fromarray(a).save(p,optimize=True);r[p.name]={'size':im.size,'bbox':Image.fromarray(a[:,:,3]).getbbox()}
json.dump(r,open('preview-check.json','w'),indent=2);print(r)
