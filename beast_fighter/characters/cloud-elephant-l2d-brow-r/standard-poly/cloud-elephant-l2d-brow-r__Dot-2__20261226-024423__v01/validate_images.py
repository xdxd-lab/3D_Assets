import pathlib,json
from PIL import Image
import numpy as np
from scipy.ndimage import label
P=pathlib.Path(__file__).parent;O=P/'delivery';out={}
for f in sorted(O.glob('*.png')):
 im=Image.open(f).convert('RGBA');a=np.array(im);alpha=a[:,:,3];a[alpha==0,:3]=0
 res=768 if 'yaw-' in f.name or f.name.startswith('qa-') else 2048
 assert im.size==(res,res);assert (alpha[0,:]==0).all() and (alpha[-1,:]==0).all() and (alpha[:,0]==0).all() and (alpha[:,-1]==0).all()
 assert 0<(alpha>0).sum()<alpha.size*.5
 lab,n=label(alpha>127);c=np.bincount(lab.ravel())[1:];large=int((c>8).sum())
 if not f.name.startswith('qa-'):assert large==1,(f.name,large)
 Image.fromarray(a).save(f,optimize=True)
 out[f.name]={'size':im.size,'bbox':im.getbbox(),'nonzero_alpha':int((alpha>0).sum()),'partial_alpha':int(((alpha>0)&(alpha<255)).sum()),'transparent_border':True,'components':large}
assert len(out)==8
(O/'validation-images.json').write_text(json.dumps(out,indent=2));print('PASS',len(out))
