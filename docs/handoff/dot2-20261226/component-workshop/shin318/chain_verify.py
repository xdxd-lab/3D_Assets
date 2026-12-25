import bpy,math,pathlib,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-shin-l.blend'))
a=bpy.data.objects['LeftShin_KneePivot'];t=bpy.data.objects['QA_ONLY actual thigh 322'];f=bpy.data.objects['QA_ONLY ankle and foot proxy']
t.hide_viewport=False;f.hide_viewport=False;a.animation_data_clear();t.animation_data_clear()
a.parent=t;a.location=(0,0,-.12)
bpy.context.view_layer.update()
tree=BVHTree.FromObject(t,bpy.context.evaluated_depsgraph_get())
def inside(p):
 p=t.matrix_world.inverted()@p;d=Vector((.831,.371,.191)).normalized();n=0
 for i in range(20):
  hit,_,_,_=tree.ray_cast(p,d)
  if hit is None:break
  n+=1;p=hit+d*1e-6
 return n%2==1
rows=[]
for hip in [-30,0,30]:
 for knee in [-30,0,30]:
  for axis in (0,1):
   t.rotation_euler=(0,math.radians(hip),0);r=[0,0,0];r[axis]=math.radians(knee);a.rotation_euler=r;bpy.context.view_layer.update()
   err=(a.matrix_world.translation-t.matrix_world@Vector((0,0,-.12))).length
   pts=[a.matrix_world@v.co for v in a.data.vertices]
   c=sum(inside(p) for p in pts);d=sum((f.matrix_world.inverted()@p).length_squared<1 for p in pts)
   assert err<1e-6 and min(c,d)>5,(hip,knee,axis,err,c,d)
   rows.append({'hip_deg_y':hip,'knee_axis':'XY'[axis],'knee_deg':knee,'anchor_error_m':err,'thigh_overlap_vertices':c,'foot_proxy_overlap_vertices':d,'ankle_world_m':list(a.matrix_world@Vector(a['ankle_local_m']))})
(O/'validation-chain.json').write_text(json.dumps(rows,indent=2))
print(len(rows),min(r['thigh_overlap_vertices'] for r in rows),min(r['foot_proxy_overlap_vertices'] for r in rows),max(r['anchor_error_m'] for r in rows))
