import bpy,os,math,json,itertools
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
def mesh(o):
 dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);m=ev.to_mesh();m.calc_loop_triangles()
 v=[ev.matrix_world@p.co for p in m.vertices];f=[tuple(t.vertices) for t in m.loop_triangles];ev.to_mesh_clear()
 assert all(math.isfinite(x) for p in v for x in p)
 assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-10 for a,b,c in f)
 return v,f
def tree(v,f):return BVHTree.FromPolygons(v,f,all_triangles=True)
def surf(H,p):return H.ray_cast(Vector((p.x,1,p.z)),Vector((0,-1,0)))[0]
def samples(v,f,n):
 for a,b,c in f:
  for i in range(n+1):
   for j in range(n+1-i):yield (v[a]*(n-i-j)+v[b]*i+v[c]*j)/n
results={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('cloud-elephant-muzzle.blend'));obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 else:obs=imp('cloud-elephant-muzzle.glb')
 assert len(obs)==2,[(o.name,len(o.data.polygons)) for o in obs]
 patch=next(o for o in obs if 'Muzzle' in o.name);trunk=next(o for o in obs if 'Trunk' in o.name)
 assert len(patch.data.materials)==1 and len(trunk.data.materials)==3
 assert len(trunk.data.shape_keys.key_blocks)==4
 head=imp('cloud-elephant-head.glb')[0];mouth=imp('cloud-elephant-mouth.glb')[0]
 H=tree(*mesh(head));pv,pf=mesh(patch);P=tree(pv,pf)
 tv,tf=mesh(trunk);assert len(pf)+len(tf)<=850
 print(kind,'triangles',len(pf),len(tf),'verts',len(pv),len(tv), 'pivots',list(patch.location),list(trunk.location),flush=True)
 # Verify exact patch sample coverage & offset behind every viseme, including pairwise blends.
 mouth_samples=[]; minpatch=999;outside=0
 for i in range(7):
  for j in range(i,7):
   for n in range(5 if i!=j else 1):
    w=[0.]*7;w[i]=1-n/4;w[j]+=n/4
    for k,a in zip(mouth.data.shape_keys.key_blocks[1:],w[1:]):k.value=a
    bpy.context.view_layer.update()
    mv,mf=mesh(mouth)
    for p in samples(mv,mf,2):
     q=surf(P,p)
     if q is None:outside+=1
     else:minpatch=min(minpatch,p.y-q.y)
     mouth_samples.append(p)
 assert outside==0 and minpatch>.0001,(outside,minpatch)
 print('patch clearance',minpatch,'samples',len(mouth_samples),flush=True)
 poses=[];worst=0
 for w in itertools.product((0,.5,1),repeat=3):
  for k,a in zip(trunk.data.shape_keys.key_blocks[1:],w):k.value=a
  bpy.context.view_layer.update();v,f=mesh(trunk);T=tree(v,f)
  # Mouth visibility at front: exact ray using actual mouth samples; overlaps allowed behind only.
  occ=0
  for p in mouth_samples:
   q=surf(T,p)
   if q is not None and q.y>p.y:occ+=1
  worst=max(worst,occ)
  # Root must remain buried; visible trunk beyond Y=.215 must be outside head.
  buried=0;root_count=0;dist=999;forward_count=0
  for p in v:
   q=surf(H,p)
   if p.y<.17:
    root_count+=1
    if q is not None and p.y<q.y:buried+=1
   if p.y>.215 and q is not None:
    forward_count+=1;dist=min(dist,p.y-q.y)
  assert root_count>0 and buried==root_count and dist>0,(root_count,buried,dist)
  dims=[max(p[i] for p in v)-min(p[i] for p in v) for i in range(3)]
  poses.append(dict(weights=w,mouth_occluded=occ,root_sample_count=root_count,buried_samples=buried,forward_samples=forward_count,min_forward_clearance_m=dist,dims_m=dims))
  print(w,'occluded',occ,'root',buried,'gap',dist,flush=True)
 assert worst==0,('mouth projection occluded',worst)
 results[kind]=dict(patch_triangles=len(pf),trunk_triangles=len(tf),patch_vertices=len(pv),trunk_vertices=len(tv),patch_pivot=list(patch.location),trunk_pivot=list(trunk.location),min_mouth_patch_clearance_m=minpatch,mouth_samples=len(mouth_samples),poses=poses)
json.dump(results,open('readback.json','w'),indent=2);print('VERIFY_OK',flush=True)
