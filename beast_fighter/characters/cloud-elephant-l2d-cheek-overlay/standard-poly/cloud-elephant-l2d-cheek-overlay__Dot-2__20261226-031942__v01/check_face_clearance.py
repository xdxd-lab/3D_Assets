import bpy,math,json,pathlib
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.object.select_all(action='DESELECT');bpy.ops.import_scene.gltf(filepath=str(f))
 return [o for o in bpy.context.selected_objects if o.type=='MESH']
cheeks=imp(O/'cloud-elephant-cheeks.glb')
face=[]
for p in ('eye-l.glb','eye-r.glb','brow-l.glb','brow-r.glb','mouth.glb','muzzle.glb'):face+=imp(P/p)
def sample(o):
 m=o.data;m.calc_loop_triangles();vs=[o.matrix_world@v.co for v in m.vertices]
 for t in m.loop_triangles:
  A,B,C=[vs[i] for i in t.vertices]
  for u in range(6):
   for v in range(6-u):yield (A*(5-u-v)+B*u+C*v)/5
out=[]
for f in face:
 keys=f.data.shape_keys.key_blocks if f.data.shape_keys else [None]
 for key in keys:
  vs=[f.matrix_world@v.co for v in (key.data if key else f.data.vertices)]
  tree=BVHTree.FromPolygons(vs,[tuple(p.vertices) for p in f.data.polygons])
  for a in (-15,0,15):
   rad=math.radians(a);D=Vector((math.sin(rad),math.cos(rad),0))
   for c in cheeks:
    overlaps=front=back=0;min_delta=None
    for p in sample(c):
     hit,*_=tree.ray_cast(p+D*2,-D)
     if hit is not None:
      overlaps+=1;delta=(hit-p).dot(D)
      min_delta=delta if min_delta is None else min(delta,min_delta)
      if delta>=-.0001:front+=1
      else:back+=1
    out.append(dict(angle=a,cheek=c.name,face=f.name,pose=key.name if key else 'Basis',projected_overlaps=overlaps,face_in_front=front,face_behind=back,min_face_depth_delta_m=min_delta))
    # Eyes and brows should not be obscured. Trunk in front of blush is natural.
    if 'Eye' in f.name or 'Brow' in f.name:assert overlaps==0,(a,c.name,f.name,overlaps)
(O/'face-clearance.json').write_text(json.dumps(out,indent=2))
print('PASS',len(out),'overlap',sum(x['projected_overlaps'] for x in out),'face in front',sum(x['face_in_front'] for x in out),'behind',sum(x['face_behind'] for x in out))
