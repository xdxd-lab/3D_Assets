import bpy,math,pathlib,json
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=str(P/f));return next(o for o in bpy.context.selected_objects if o.type=='MESH')
a=imp('reference-thigh-l.glb');b=imp('delivery/cloud-elephant-shin-l.glb');bpy.context.view_layer.update()
A=a.matrix_world.copy();B=b.matrix_world.copy();hip=Vector((-.10,0,.28));knee=Vector((-.10,0,.16));ankle=Vector((-.10,0,.05))
def about(p,deg,axis):return Matrix.Translation(p)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-p)
def inside(p,tree):
 inv=a.matrix_world.inverted();p=inv@p;d=(inv.to_3x3()@Vector((.831,.371,.191))).normalized();n=0
 for i in range(20):
  h,*_=tree.ray_cast(p,d)
  if h is None:break
  p=h+d*1e-6;n+=1
 return n%2==1
rows=[]
for axis in ('X','Y'):
 for h in range(-30,31,10):
  for k in range(-30,31,10):
   T=about(hip,h,axis);K=about(knee,k,axis)
   a.matrix_world=T@A;b.matrix_world=T@K@B;bpy.context.view_layer.update()
   tree=BVHTree.FromObject(a,bpy.context.evaluated_depsgraph_get())
   n=sum(inside(b.matrix_world@v.co,tree) for v in b.data.vertices);err=(b.matrix_world.translation-T@knee).length
   assert n>10 and err<1e-6,(axis,h,k,n,err)
   rows.append({'axis':axis,'hip_deg':h,'knee_deg':k,'overlap_vertices':n,'anchor_error_m':err,'ankle_world_m':list(T@K@ankle)})
(P/'delivery/chain.json').write_text(json.dumps(rows,indent=2));print('CHAIN_PASS',min(r['overlap_vertices'] for r in rows),max(r['anchor_error_m'] for r in rows))
