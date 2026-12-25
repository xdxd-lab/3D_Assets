import json,pathlib
from PIL import Image
import numpy as np
from scipy.ndimage import label
P=pathlib.Path(__file__).parent;O=P/'delivery';out={}
for f in sorted(O.glob('*.png')):
    im=Image.open(f).convert('RGBA');a=np.array(im);alpha=a[:,:,3];a[alpha==0,:3]=0
    assert (alpha[0,:]==0).all() and (alpha[-1,:]==0).all() and (alpha[:,0]==0).all() and (alpha[:,-1]==0).all()
    assert im.size==((1024,1024) if f.name.startswith('qa-') else (2048,2048))
    assert 0<(alpha>0).sum()<alpha.size/2
    labs,n=label(alpha>127);counts=np.bincount(labs.ravel())[1:];large=int((counts>20).sum());assert large==1,(f.name,large)
    Image.fromarray(a).save(f,optimize=True)
    out[f.name]={'size':im.size,'mode':'RGBA','bbox':im.getbbox(),'nonzero_alpha':int((alpha>0).sum()),'partial_alpha':int(((alpha>0)&(alpha<255)).sum()),'opaque_pixels':int((alpha==255).sum()),'transparent_border':True,'connected_components_gt20_at_alpha128':large}
assert len(out)==7
(O/'validation-images.json').write_text(json.dumps(out,indent=2)); print(json.dumps(out,indent=2))
l=np.array(Image.open(P.parent/'arm313/delivery/front.png'))[:,:,3]>127
r=np.array(Image.open(O/'front.png'))[:,:,3]>127
iou=(r&l[:,::-1]).sum()/(r|l[:,::-1]).sum()
assert iou>.98
d=json.loads((O/'validation-pair.json').read_text());d['front_mirror_silhouette_iou']=iou;(O/'validation-pair.json').write_text(json.dumps(d,indent=2));print('mirror front IoU',iou)
