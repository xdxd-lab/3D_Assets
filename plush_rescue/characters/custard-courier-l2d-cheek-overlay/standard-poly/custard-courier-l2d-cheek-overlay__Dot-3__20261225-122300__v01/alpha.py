from PIL import Image
import numpy as np
from pathlib import Path
import json
R={}
for p in sorted(Path('.').glob('cheek*.png')):
 im=Image.open(p);a=np.array(im);assert im.mode=='RGBA'
 assert im.size==((768,768) if 'yaw' in p.name else (2048,2048))
 al=a[:,:,3];visible=al>7;assert all(al[y,x]==0 for x,y in [(0,0),(0,-1),(-1,0),(-1,-1)])
 assert visible.any() and al.max()<220
 assert not ((a[:,:,:3].min(2)>225)&visible).any()
 # Soft edges: high alpha only well inside the silhouette; count multiple levels.
 assert len(np.unique(al[visible]))>40
 a[al==0,:3]=0;Image.fromarray(a).save(p,optimize=True)
 R[p.name]={'resolution':im.size,'bbox':Image.fromarray(al).getbbox(),'max_alpha':int(al.max()),'visible_alpha_levels':len(np.unique(al[visible])),'white_pixels':int(((a[:,:,:3].min(2)>225)&visible).sum())}
def read(label):
 return np.array(Image.open('qa-face-cheeks-'+label+'.png')).astype(float)
base=read('off');qa={}
for n in ('left','right','half','both'):
 v=read(n)
 # use central cheek patches; viewer right is character left. Compare G channel
 # (pink adds red and reduces green relative to apricot).
 d=base[:,:,1]-v[:,:,1]
 a=float(d[230:243,463:476].mean());b=float(d[230:243,292:305].mean())
 qa[n]={'left_cheek_green_drop':a,'right_cheek_green_drop':b,'head_alpha_mae':float(np.mean(np.abs(base[:,:,3]-v[:,:,3])))}
assert qa['left']['left_cheek_green_drop']>4 and abs(qa['left']['right_cheek_green_drop'])<3
assert qa['right']['right_cheek_green_drop']>4 and abs(qa['right']['left_cheek_green_drop'])<3
for side in ('left','right'):
 k=side+'_cheek_green_drop'
 assert 1<qa['half'][k]<qa['both'][k]
R['qa']=qa
for p in Path('.').glob('qa-face-cheeks-*.png'):
 a=np.array(Image.open(p));a[a[:,:,3]==0,:3]=0;Image.fromarray(a).save(p,optimize=True)
json.dump(R,open('alpha-check.json','w'),indent=2);print(R)
