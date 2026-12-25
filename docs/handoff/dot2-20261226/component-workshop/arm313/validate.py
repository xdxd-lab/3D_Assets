import bpy,math,pathlib,json,struct
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-upper-arm-l.blend'))
s=bpy.context.scene;a=bpy.data.objects['LeftUpperArm_ShoulderPivot'];t=bpy.data.objects['QA_ONLY torso 0.36x0.29x0.42'];f=bpy.data.objects['QA_ONLY forearm']
a.data.calc_loop_triangles();orig=a.dimensions.copy()
assert len(a.data.loop_triangles)==720 and len(a.data.materials)==1
assert all(math.isfinite(c) for v in a.data.vertices for c in v.co)
assert t.hide_render and f.hide_render
assert f.parent==a
assert (a.location-Vector((-.18,0,.57))).length<1e-6
assert (a.matrix_world@Vector(a['elbow_local_m'])-Vector((-.225,0,.40))).length<1e-6
# Enable QA objects in evaluation; keep hidden in original saved file.
t.hide_viewport=False;f.hide_viewport=False
act=a.animation_data.action;a.animation_data.action=None
rows=[]
for deg in range(-30,31,5):
    a.rotation_euler=(0,math.radians(deg),0);bpy.context.view_layer.update()
    pts=[a.matrix_world@v.co for v in a.data.vertices]
    inside=lambda o,p:(o.matrix_world.inverted()@p).length_squared<1
    c=[sum(inside(o,p) for p in pts) for o in (t,f)]
    # Validate all matrices physically scaled and forearm centered near elbow.
    assert (f.matrix_world.translation-(a.matrix_world@Vector(a['elbow_local_m']))).length<.08
    assert min(c)>5 and max(c)<362,(deg,c)
    rows.append({'angle_y_deg':deg,'torso_overlap_vertices':c[0],'forearm_overlap_vertices':c[1],'elbow_world':list(a.matrix_world@Vector(a['elbow_local_m']))})
geom=json.loads((O/'validation-geometry.json').read_text());geom['pose_overlap']=rows
(O/'validation-geometry.json').write_text(json.dumps(geom,indent=2))
out={'blend_triangles':720,'blend_materials':1,'blend_dimensions':list(orig),'blend_pivot':list(a.location),'pose_range':[-30,30],'torso_overlap_min':min(r['torso_overlap_vertices'] for r in rows),'forearm_overlap_min':min(r['forearm_overlap_vertices'] for r in rows)}
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'custard-courier-upper-arm-l.glb'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(meshes)==1
o=meshes[0];o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==720 and len(o.data.materials)==1
assert max(abs(x-y) for x,y in zip(orig,o.dimensions))<1e-5
assert (o.location-Vector((-.18,0,.57))).length<1e-5
assert all(math.isfinite(c) for v in o.data.vertices for c in v.co)
with open(O/'custard-courier-upper-arm-l.glb','rb') as file:
    magic,ver,n=struct.unpack('<4sII',file.read(12));ln,typ=struct.unpack('<II',file.read(8));doc=json.loads(file.read(ln));color='COLOR_0' in doc['meshes'][0]['primitives'][0]['attributes'];assert color
out.update(glb_triangles=len(o.data.loop_triangles),glb_materials=len(o.data.materials),glb_dimensions=list(o.dimensions),glb_pivot=list(o.location),glb_meshes=len(meshes),glb_color=color,glb_version=ver)
(O/'validation-model.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
