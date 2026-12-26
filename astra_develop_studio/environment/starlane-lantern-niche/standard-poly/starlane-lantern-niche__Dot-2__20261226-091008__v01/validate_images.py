import json,pathlib
from PIL import Image
import numpy as np
P=pathlib.Path(__file__).parent;O=P/'delivery';out={}
for f in sorted(O.glob('*.png')):
 im=Image.open(f).convert('RGBA');a=np.array(im);alpha=a[:,:,3];a[alpha==0,:3]=0
 assert im.size==(960,960) and 0<(alpha>0).sum()<alpha.size*.8
 assert not alpha[0,:].any() and not alpha[-1,:].any() and not alpha[:,0].any() and not alpha[:,-1].any(),f
 Image.fromarray(a).save(f,optimize=True)
 out[f.name]=dict(size=list(im.size),bbox=im.getbbox(),opaque=int((alpha==255).sum()),partial=int(((alpha>0)&(alpha<255)).sum()),transparent_border=True)
assert len(out)==4
(O/'validation-images.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(out))
a=np.array(Image.open(O/'emission-only.png').convert('RGBA'))
bright=(a[:,:,3]>240)&(a[:,:,:3].max(axis=2)>180)
assert int(bright.sum())>10000,bright.sum()
out['emission_test']={'bright_pixels_no_scene_lights':int(bright.sum()),'test_condition':'all area lights hidden, world strength zero'}
(O/'validation-images.json').write_text(json.dumps(out,indent=2)+'\n')
print('EMISSION_OK',bright.sum())
