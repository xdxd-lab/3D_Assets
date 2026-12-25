import bpy, pathlib, math, json
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery'
def check(label):
 meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(meshes)==1
 o=meshes[0];bpy.context.view_layer.update();o.data.calc_loop_triangles()
 assert len(o.data.loop_triangles)==576 and len(o.data.materials)==1
 assert all(math.isfinite(c) for v in o.data.vertices for c in v.co)
 assert all(p.area>0 for p in o.data.polygons)
 assert max(abs(a-b) for a,b in zip(o.dimensions,(.24168,.21008,.143)))<.00001
 assert (o.location-Vector((0,0,.65))).length<.00001
 names=[k.name for k in o.data.shape_keys.key_blocks]
 assert set(names[1:])=={'TurnLeft','TurnRight','TiltLeft','TiltRight'},names
 r={'object':o.name,'triangles':len(o.data.loop_triangles),'dimensions_m':list(o.dimensions),'pivot_m':list(o.location),'materials':len(o.data.materials),'morphs':names}
 if label=='blend':
  q=world_to_camera_view(bpy.context.scene,bpy.context.scene.camera,o.location);r['pivot_px_top_left']=[q.x*2048,(1-q.y)*2048];assert abs(r['pivot_px_top_left'][1]-778.24)<.01
 return r
bpy.ops.wm.open_mainfile(filepath=str(O/'cloud-elephant-neck.blend'));a=check('blend')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'cloud-elephant-neck.glb'));b=check('glb')
(O/'readback.json').write_text(json.dumps({'blend':a,'glb':b},indent=2))
print('PASS',a,b)
