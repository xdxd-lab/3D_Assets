import bpy, math, pathlib,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-thigh-l.blend'))
s=bpy.context.scene;a=bpy.data.objects['LeftThigh_HipPivot'];t=bpy.data.objects['QA_ONLY actual torso 304'];f=bpy.data.objects['QA_ONLY knee and shin proxy']
a.data.calc_loop_triangles();orig=a.dimensions.copy();assert len(a.data.loop_triangles)==720 and len(a.data.materials)==1
assert all(math.isfinite(c) for v in a.data.vertices for c in v.co)
assert t.hide_render and f.hide_render
assert (a.location-Vector((-.10,0,.28))).length<1e-6
assert (a.matrix_world@Vector(a['knee_local_m'])-Vector((-.10,0,.16))).length<1e-6
# Compare QA torso copy with the pinned actual source GLB imported into this scene.
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=str(P.parent/'courier-assembly-qa/inputs/issue-304.glb'))
u=[o for o in set(bpy.data.objects)-before if o.type=='MESH'][0];assert len(u.data.vertices)==len(t.data.vertices)
bpy.context.view_layer.update()
t.hide_viewport=False;bpy.context.view_layer.update()
err=max((u.matrix_world@v.co-t.matrix_world@w.co).length for v,w in zip(u.data.vertices,t.data.vertices));print("COPY",err,list(u.location),list(t.location));assert err<1e-6
for o in list(set(bpy.data.objects)-before):bpy.data.objects.remove(o,do_unlink=True)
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
 rows.append({'angle_y_deg':deg,'torso_overlap_vertices':c,'knee_proxy_overlap_vertices':e,'knee_world':list(a.matrix_world@Vector(a['knee_local_m']))})
geom=json.loads((O/'validation-geometry.json').read_text());geom['pose_overlap']=rows;geom['torso_copy_max_vertex_error_m']=err;(O/'validation-geometry.json').write_text(json.dumps(geom,indent=2))
out={'blend_triangles':720,'blend_materials':1,'blend_dimensions':list(orig),'blend_pivot':list(a.location),'pose_range':[-30,30],'actual_torso_overlap_min':min(r['torso_overlap_vertices'] for r in rows),'knee_proxy_overlap_min':min(r['knee_proxy_overlap_vertices'] for r in rows)}
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'custard-courier-thigh-l.glb'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(meshes)==1
o=meshes[0];o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==720 and len(o.data.materials)==1
assert max(abs(x-y) for x,y in zip(orig,o.dimensions))<1e-5
assert (o.location-Vector((-.10,0,.28))).length<1e-5
assert all(math.isfinite(c) for v in o.data.vertices for c in v.co)
with open(O/'custard-courier-thigh-l.glb','rb') as file:
 magic,ver,n=struct.unpack('<4sII',file.read(12));ln,typ=struct.unpack('<II',file.read(8));doc=json.loads(file.read(ln));color='COLOR_0' in doc['meshes'][0]['primitives'][0]['attributes'];assert color
out.update(glb_triangles=len(o.data.loop_triangles),glb_materials=len(o.data.materials),glb_dimensions=list(o.dimensions),glb_pivot=list(o.location),glb_meshes=len(meshes),glb_color=color,glb_version=ver);(O/'validation-model.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
