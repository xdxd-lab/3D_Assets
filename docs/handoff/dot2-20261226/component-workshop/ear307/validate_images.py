import json,pathlib
from PIL import Image
import numpy as np
P=pathlib.Path(__file__).parent;O=P/'delivery';stats={}
for f in sorted(O.glob('*.png')):
    im=Image.open(f).convert('RGBA');a=np.array(im);alpha=a[:,:,3];a[alpha==0,:3]=0
    assert (alpha[0,:]==0).all() and (alpha[-1,:]==0).all() and (alpha[:,0]==0).all() and (alpha[:,-1]==0).all()
    assert im.size==((1024,1024) if f.name.startswith('qa-') else (2048,2048))
    assert 0 < (alpha>0).sum() < alpha.size/2
    Image.fromarray(a).save(f,optimize=True)
    stats[f.name]={'size':im.size,'mode':'RGBA','bbox':im.getbbox(),'nonzero_alpha':int((alpha>0).sum()),'partial_alpha':int(((alpha>0)&(alpha<255)).sum()),'opaque_pixels':int((alpha==255).sum()),'transparent_border':True}
assert len(stats)==6
(O/'validation-images.json').write_text(json.dumps(stats,indent=2))
l=np.array(Image.open(P.parent/'ear303/delivery/front.png'))[:,:,3]>127
r=np.array(Image.open(O/'front.png'))[:,:,3]>127
m=l[:,::-1]
iou=(r&m).sum()/(r|m).sum()
assert iou>.98
print('mirrored silhouette IoU',iou)
print(json.dumps(stats, indent=2))
