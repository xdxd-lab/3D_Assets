import bpy,math,pathlib,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-foot-l.blend'))
s=bpy.context.scene;a=bpy.data.objects['LeftFoot_AnklePivot'];t=bpy.data.objects['QA_ONLY actual shin 318']
a.data.calc_loop_triangles();orig=a.dimensions.copy();assert len(a.data.loop_triangles)==648 and len(a.data.materials)==1
assert all(math.isfinite(c) for v in a.data.vertices for c in v.co)
assert all(p.area>0 for p in a.data.polygons)
assert t.hide_render and (a.location-Vector((-.10,0,.05))).length<1e-6
with bpy.data.libraries.load(str(P.parent/'shin318/delivery/custard-courier-shin-l.blend'),link=False) as (x,y):y.objects=['LeftShin_KneePivot']
u=y.objects[0];assert len(u.data.vertices)==len(t.data.vertices);err=max((v.co-w.co).length for v,w in zip(u.data.vertices,t.data.vertices));assert err<1e-6
t.hide_viewport=False;a.animation_data_clear();bpy.context.view_layer.update();tree=BVHTree.FromObject(t,bpy.context.evaluated_depsgraph_get())
def inside(p,dir):
 p=t.matrix_world.inverted()@p;d=Vector(dir).normalized();n=0
 for i in range(20):
  hit,_,_,_=tree.ray_cast(p,d)
  if hit is None:break
  n+=1;p=hit+d*1e-6
 return n%2==1
# No ground penetration or gap for any neutral foot yaw, including transformed GLB.
ground=[]
for deg in range(0,360,15):
 a.rotation_euler=(0,0,math.radians(deg));bpy.context.view_layer.update();zs=[(a.matrix_world@v.co).z for v in a.data.vertices];c=sum(abs(z)<1e-7 for z in zs)
 assert abs(min(zs))<1e-7 and c==19
 ground.append({'yaw_deg':deg,'ground_z_m':min(zs),'sole_contact_vertices':c})
a.rotation_euler=(0,0,0);bpy.context.view_layer.update()
# Parent knee and ankle motion: angular variation does not imply the foot is planted.
a.parent=t;a.location=(0,0,-.11)
rows=[]
for knee in [-30,0,30]:
 for ankle in [-30,0,30]:
  for axis in (0,1):
   t.rotation_euler=(math.radians(knee),0,0);r=[0,0,0];r[axis]=math.radians(ankle);a.rotation_euler=r;bpy.context.view_layer.update()
   err2=(a.matrix_world.translation-t.matrix_world@Vector((0,0,-.11))).length
   pts=[a.matrix_world@v.co for v in a.data.vertices];c=sum(inside(p,(.831,.371,.191)) for p in pts);d=sum(inside(p,(-.261,1,.311)) for p in pts)
   assert err2<1e-6 and c==d and c>5
   rows.append({'knee_deg_x':knee,'ankle_axis':'XY'[axis],'ankle_deg':ankle,'anchor_error_m':err2,'shin_overlap_vertices':c,'uncompensated_ground_z_m':min(p.z for p in pts)})
geom=json.loads((O/'validation-geometry.json').read_text());geom['actual_shin_copy_max_vertex_error_m']=err;(O/'validation-geometry.json').write_text(json.dumps(geom,indent=2))
(O/'validation-ground-chain.json').write_text(json.dumps({'fixed_ground_yaw':ground,'parented_poses':rows},indent=2))
out={'blend_triangles':648,'blend_materials':1,'blend_dimensions':list(orig),'blend_pivot':[-.10,0,.05],'actual_shin_overlap_min':min(r['shin_overlap_vertices'] for r in rows),'fixed_ground_trials':len(ground),'parented_trials':len(rows)}
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'custard-courier-foot-l.glb'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(meshes)==1
o=meshes[0];o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==648 and len(o.data.materials)==1
assert max(abs(x-y) for x,y in zip(orig,o.dimensions))<1e-5
assert (o.location-Vector((-.10,0,.05))).length<1e-5 and all(math.isfinite(c) for v in o.data.vertices for c in v.co)
minz=min((o.matrix_world@v.co).z for v in o.data.vertices);assert abs(minz)<1e-6
with open(O/'custard-courier-foot-l.glb','rb') as file:
 magic,ver,n=struct.unpack('<4sII',file.read(12));ln,typ=struct.unpack('<II',file.read(8));doc=json.loads(file.read(ln));color='COLOR_0' in doc['meshes'][0]['primitives'][0]['attributes'];assert color
out.update(glb_triangles=len(o.data.loop_triangles),glb_materials=len(o.data.materials),glb_dimensions=list(o.dimensions),glb_pivot=list(o.location),glb_meshes=len(meshes),glb_color=color,glb_version=ver,glb_ground_z_m=minz);(O/'validation-model.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
