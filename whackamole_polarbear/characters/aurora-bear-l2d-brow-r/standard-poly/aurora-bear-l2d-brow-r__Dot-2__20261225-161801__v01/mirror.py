import bpy, math, json, pathlib
from mathutils import Vector
from mathutils.kdtree import KDTree
P=pathlib.Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(fn):
 bpy.ops.import_scene.gltf(filepath=str(P/fn));return next(o for o in bpy.context.selected_objects if o.type=='MESH')
l=imp('aurora-bear-brow-l.glb');r=imp('delivery/aurora-bear-brow-r.glb')
def points(o):
 ob=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ob.to_mesh();p=[ob.matrix_world@v.co for v in m.vertices];ob.to_mesh_clear();return p
def nearest(A,B):
 t=KDTree(len(B))
 for i,p in enumerate(B):t.insert(p,i)
 t.balance();return max(t.find(p)[2] for p in A)
def pose(o,w):
 for k,v in zip(o.data.shape_keys.key_blocks[1:],w):k.value=v
out=[]
for weights in [(0,0),(1,0),(0,1),(.5,0),(0,.5),(.5,.5)]:
 pose(l,weights);pose(r,weights);bpy.context.view_layer.update();L=[Vector((-p.x,p.y,p.z)) for p in points(l)];R=points(r)
 pxz=lambda pts:[Vector((p.x,0,p.z)) for p in pts]
 err=max(nearest(pxz(L),pxz(R)),nearest(pxz(R),pxz(L)))
 full=max(nearest(L,R),nearest(R,L));assert err<1e-6 and full<.0002,(weights,err,full)
 out.append({'weights':weights,'xz_mirror_error_m':err,'xyz_mirror_error_m':full})
pose(l,(0,0));bpy.context.view_layer.update();before=points(l)
for w in [(1,0),(0,1),(.5,.5)]:
 pose(r,w);bpy.context.view_layer.update();after=points(l);assert max((a-b).length for a,b in zip(before,after))<1e-8
(P/'delivery/mirror.json').write_text(json.dumps({'poses':out,'left_independent':True},indent=2));print('PASS',out)
