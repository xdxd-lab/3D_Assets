from PIL import Image
import numpy as np,json,glob
results={}
for f in sorted(glob.glob('mouth-*.png')+glob.glob('qa-face-*.png')):
    im=np.array(Image.open(f).convert('RGBA'))
    a=im[:,:,3];opaque=a==255;edge=(a>=8)&(a<255)
    white=(im[:,:,:3].min(axis=2)>225)&edge
    corners=[int(a[0,0]),int(a[0,-1]),int(a[-1,0]),int(a[-1,-1])]
    assert all(c==0 for c in corners) and opaque.any() and edge.any()
    assert a.shape==((768,768) if 'yaw' in f or f.startswith('qa-') else (2048,2048))
    if not f.startswith('qa-'):assert white.sum()==0
    results[f]={'dimensions':list(a.shape),'corner_alpha':corners,'opaque':int(opaque.sum()),'partial_edge':int(edge.sum()),'near_white_edge':int(white.sum()),'edge_note':'mist-blue head naturally lighter; QA composite not subjected to dark-ink fringe threshold' if f.startswith('qa-') else 'dark ink fringe'}
assert len(results)==16
with open('alpha-check.json','w') as f:json.dump(results,f,indent=2)
print(results)
