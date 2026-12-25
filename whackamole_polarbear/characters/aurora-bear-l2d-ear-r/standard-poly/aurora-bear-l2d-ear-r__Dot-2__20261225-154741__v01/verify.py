import bpy,math,json,pathlib
from mathutils import Vector
from mathutils.kdtree import KDTree
from bpy_extras.object_utils import world_to_camera_view
P=pathlib.Path(__file__).parent;O=P/'delivery'
def check(label):
 o=next(o for o in bpy.context.scene.objects if o.type=='MESH');assert len([o for o in bpy.context.scene.objects if o.type=='MESH'])==1
 bpy.context.view_layer.update();o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==704 and len(o.data.materials)==2
 assert all(math.isfinite(v) for p in o.data.vertices for v in p.co) and all(p.area>0 for p in o.data.polygons)
 assert max(abs(a-b) for a,b in zip(o.dimensions,(.110,.059,.110)))<1e-6 and (o.location-Vector((.18,0,.87))).length<1e-6
 r={'object':o.name,'triangles':704,'vertices':len(o.data.vertices),'dimensions_m':list(o.dimensions),'pivot_m':list(o.location),'materials':len(o.data.materials)}
 if label=='blend':
  q=world_to_camera_view(bpy.context.scene,bpy.context.scene.camera,o.location);r['pivot_px_top_left']=[q.x*2048,(1-q.y)*2048];assert abs(q.x*2048-729.088)<.01
  poses=[]
  for f in (1,10,20,30,40,50):
   bpy.context.scene.frame_set(f);poses.append([f,*[math.degrees(x) for x in o.rotation_euler]])
   assert (o.matrix_world.translation-Vector((.18,0,.87))).length<1e-6
  r['keyframes']=poses
 return r
bpy.ops.wm.open_mainfile(filepath=str(O/'aurora-bear-ear-r.blend'));a=check('blend')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'aurora-bear-ear-r.glb'));b=check('glb')
o=next(o for o in bpy.context.scene.objects if o.type=='MESH');R=[o.matrix_world@v.co for v in o.data.vertices]
bpy.ops.import_scene.gltf(filepath=str(P/'reference-ear-l.glb'));l=next(o for o in bpy.context.selected_objects if o.type=='MESH');L=[Vector((-p.x,p.y,p.z)) for p in [l.matrix_world@v.co for v in l.data.vertices]]
def dist(A,B):
 kd=KDTree(len(B))
 for i,p in enumerate(B):kd.insert(p,i)
 kd.balance();return max(kd.find(p)[2] for p in A)
err=max(dist(R,L),dist(L,R));assert err<1e-6
(O/'readback.json').write_text(json.dumps({'blend':a,'glb':b,'mirror_max_err_m':err},indent=2));print('PASS',a,b,err)
