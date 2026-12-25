import bpy, pathlib, math, json, struct
from mathutils import Vector
P=pathlib.Path(__file__).parent
O=P/'delivery'
bpy.ops.wm.open_mainfile(filepath=str(O/'custard-courier-ear-l.blend'))
obj=bpy.data.objects['LeftEar_Pivot'];obj.data.calc_loop_triangles()
a={'blend_triangles':len(obj.data.loop_triangles),'blend_materials':len(obj.data.materials),'blend_dimensions':list(obj.dimensions),'blend_pivot':list(obj.location),'frame_count':bpy.context.scene.frame_end,'camera':list(bpy.context.scene.camera.location)}
assert a['blend_triangles']<=900 and a['blend_materials']==1
assert all(math.isfinite(v) for x in obj.data.vertices for v in x.co)
assert all(abs(x-y)<1e-6 for x,y in zip(obj.location,(-.235,0,.78)))
assert bpy.data.objects['QA_ONLY common head 0.50x0.38x0.43'].hide_render
orig=obj.dimensions.copy()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(O/'custard-courier-ear-l.glb'))
meshes=[x for x in bpy.context.scene.objects if x.type=='MESH']
assert len(meshes)==1
o=meshes[0];o.data.calc_loop_triangles();a.update(glb_triangles=len(o.data.loop_triangles),glb_materials=len(o.data.materials),glb_dimensions=list(o.dimensions),glb_pivot=list(o.location),glb_meshes=len(meshes))
assert a['glb_triangles']==a['blend_triangles'] and a['glb_materials']==1
assert max(abs(x-y) for x,y in zip(orig,o.dimensions))<1e-5
assert max(abs(x-y) for x,y in zip(o.location,(-.235,0,.78)))<1e-5
assert all(math.isfinite(v) for x in o.data.vertices for v in x.co)
# GLB schema axes: Blender x,y,z => glTF x,z,-y.
with open(O/'custard-courier-ear-l.glb','rb') as f:
    magic,ver,n=struct.unpack('<4sII',f.read(12));ln,t=struct.unpack('<II',f.read(8));doc=json.loads(f.read(ln)); a['glb_node_translation']=doc['nodes'][0]['translation'];a['glb_version']=ver; a['glb_color_attribute']='COLOR_0' in doc['meshes'][0]['primitives'][0]['attributes'];assert a['glb_color_attribute']
assert max(abs(x-y) for x,y in zip(a['glb_node_translation'],(-.235,.78,0)))<1e-5
(P/'validation-model.json').write_text(json.dumps(a,indent=2));print(json.dumps(a))
