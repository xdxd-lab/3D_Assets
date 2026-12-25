from PIL import Image
import numpy as np,json,pathlib
from scipy.ndimage import label
P=pathlib.Path(__file__).parent;O=P/'delivery';out={}
for f in sorted(O.glob('*.png')):
 im=Image.open(f).convert('RGBA');a=np.array(im);alpha=a[:,:,3];a[alpha==0,:3]=0
 res=2048 if f.name.startswith('front-') else 768
 assert im.size==(res,res)
 assert (alpha[0,:]==0).all() and (alpha[-1,:]==0).all() and (alpha[:,0]==0).all() and (alpha[:,-1]==0).all()
 assert 0<(alpha>0).sum()<alpha.size*.6
 lab,n=label(alpha>20);counts=np.bincount(lab.ravel())[1:];large=int((counts>20).sum())
 if not f.name.startswith('qa-'):
  exp=1 if f.name in ('front-left.png','front-right.png') else 2
  assert large==exp,(f.name,large)
  assert np.quantile(alpha[alpha>0],.95)<200,(f.name,np.quantile(alpha[alpha>0],.95))
 Image.fromarray(a).save(f,optimize=True)
 out[f.name]={'size':im.size,'bbox':im.getbbox(),'nonzero_alpha':int((alpha>0).sum()),'partial_alpha':int(((alpha>0)&(alpha<255)).sum()),'alpha_max':int(alpha.max()),'transparent_border':True,'components_alpha_gt20':large}
assert len(out)==11,len(out)
(O/'validation-images.json').write_text(json.dumps(out,indent=2));print('PASS',len(out))
