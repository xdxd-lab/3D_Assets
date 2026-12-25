import bpy, math, pathlib,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-forearm-l.blend'))
s=bpy.context.scene;a=bpy.data.objects['LeftForearm_ElbowPivot'];t=bpy.data.objects['QA_ONLY actual upper arm 313'];f=bpy.data.objects['QA_ONLY wrist and paw proxy']
a.data.calc_loop_triangles();orig=a.dimensions.copy();assert len(a.data.loop_triangles)==720 and len(a.data.materials)==1
assert all(math.isfinite(c) for v in a.data.vertices for c in v.co)
assert t.hide_render and f.hide_render
assert (a.location-Vector((-.225,0,.40))).length<1e-6
assert (a.matrix_world@Vector(a['wrist_local_m'])-Vector((-.24,0,.27))).length<1e-6
# Confirm actual #313 geometry, not merely an ellipsoid; compare all local coordinates.
with bpy.data.libraries.load(str(P.parent/'arm313/delivery/custard-courier-upper-arm-l.blend'),link=False) as (x,y):y.objects=['LeftUpperArm_ShoulderPivot']
u=y.objects[0];assert len(u.data.vertices)==len(t.data.vertices)
err=max((v.co-w.co).length for v,w in zip(u.data.vertices,t.data.vertices));assert err<1e-6
t.hide_viewport=False;f.hide_viewport=False
a.animation_data.action=None;bpy.context.view_layer.update();tree=BVHTree.FromObject(t,bpy.context.evaluated_depsgraph_get())
def inmesh(p,dir):
 p=t.matrix_world.inverted()@p;d=Vector(dir).normalized();n=0
 for i in range(20):
    hit,_,_,_=tree.ray_cast(p,d)
    if hit is None:break
    n+=1;p=hit+d*1e-6
 return n%2==1
rows=[]
for deg in range(-30,31,5):
 a.rotation_euler=(0,math.radians(deg),0);bpy.context.view_layer.update()
 pts=[a.matrix_world@v.co for v in a.data.vertices]
 c=sum(inmesh(p,(.831,.371,.191)) for p in pts);d=sum(inmesh(p,(-.261,1,.311)) for p in pts);e=sum((f.matrix_world.inverted()@p).length_squared<1 for p in pts)
 assert c==d and min(c,e)>5
 rows.append({'angle_y_deg':deg,'upper_arm_overlap_vertices':c,'wrist_proxy_overlap_vertices':e,'wrist_world':list(a.matrix_world@Vector(a['wrist_local_m']))})
geom=json.loads((O/'validation-geometry.json').read_text());geom['pose_overlap']=rows;geom['upper_arm_copy_max_vertex_error_m']=err;(O/'validation-geometry.json').write_text(json.dumps(geom,indent=2))
out={'blend_triangles':720,'blend_materials':1,'blend_dimensions':list(orig),'blend_pivot':list(a.location),'pose_range':[-30,30],'actual_upper_arm_overlap_min':min(r['upper_arm_overlap_vertices'] for r in rows),'wrist_proxy_overlap_min':min(r['wrist_proxy_overlap_vertices'] for r in rows)}
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'custard-courier-forearm-l.glb'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(meshes)==1
o=meshes[0];o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==720 and len(o.data.materials)==1
assert max(abs(x-y) for x,y in zip(orig,o.dimensions))<1e-5
assert (o.location-Vector((-.225,0,.40))).length<1e-5
assert all(math.isfinite(c) for v in o.data.vertices for c in v.co)
with open(O/'custard-courier-forearm-l.glb','rb') as file:
 magic,ver,n=struct.unpack('<4sII',file.read(12));ln,typ=struct.unpack('<II',file.read(8));doc=json.loads(file.read(ln));color='COLOR_0' in doc['meshes'][0]['primitives'][0]['attributes'];assert color
out.update(glb_triangles=len(o.data.loop_triangles),glb_materials=len(o.data.materials),glb_dimensions=list(o.dimensions),glb_pivot=list(o.location),glb_meshes=len(meshes),glb_color=color,glb_version=ver);(O/'validation-model.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
