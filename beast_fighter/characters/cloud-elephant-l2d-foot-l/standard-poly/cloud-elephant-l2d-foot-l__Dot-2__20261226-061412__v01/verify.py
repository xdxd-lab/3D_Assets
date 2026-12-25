import bpy,math,json,pathlib
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from collections import Counter
P=pathlib.Path(__file__).parent;O=P/'delivery'
root=Vector((-.10,0,.05));knee=Vector((-.10,0,.16))
def imp(p):
 bpy.ops.import_scene.gltf(filepath=str(p));return [o for o in bpy.context.selected_objects if o.type=='MESH'][0]
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@x.co for x in m.vertices];t=[tuple(a.vertices) for a in m.loop_triangles];e.to_mesh_clear();assert all(math.isfinite(c) for a in v for c in a);assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t);return v,t
def tree(o):
 v,t=mesh(o);return BVHTree.FromPolygons(v,t,all_triangles=True)
def interval(B,p,d):
 a,*_=B.ray_cast(p+d,-d);b,*_=B.ray_cast(p-d,d)
 if a is None or b is None:return None
 return (b-p).dot(d),(a-p).dot(d)
def overlap(A,B,p,d,u,v):
 out=[]
 for i in range(-4,5):
  for j in range(-4,5):
   if i*i+j*j>16:continue
   q=p+u*i*.008/4+v*j*.008/4;a=interval(A,q,d);b=interval(B,q,d)
   assert a and b,(i,j,p)
   out.append(min(a[1],b[1])-max(a[0],b[0]))
 return min(out),len(out)
D=Vector((0,0,1));U=Vector((1,0,0));V=Vector((0,1,0))
R={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=str(O/'cloud-elephant-foot-l.blend'));bpy.context.scene.frame_set(1);obs=[a for a in bpy.context.scene.objects if a.type=='MESH'];assert len(obs)==1;o=obs[0]
 else:o=imp(O/'cloud-elephant-foot-l.glb')
 assert (o.location-root).length<1e-6 and len(o.data.materials)==1
 o.animation_data_clear();bpy.context.view_layer.update();v,t=mesh(o);assert len(t)==648
 def key(p):return tuple(round(x,6) for x in p)
 ed=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in ed.values())
 shin=imp(P/'reference-shin-l.glb');thigh=imp(P/'reference-thigh-l.glb')
 ground=[];poses=[];chain=[]
 for deg in range(0,360,15):
  o.matrix_world=Matrix.Translation(root)@Matrix.Rotation(math.radians(deg),4,'Z');bpy.context.view_layer.update();vs,_=mesh(o);z=min(q.z for q in vs);count=sum(abs(q.z)<1e-6 for q in vs);assert abs(z)<1e-6 and count==19
  ground.append(dict(yaw_deg=deg,ground_z_m=z,contact_vertices=count))
 B=tree(shin)
 for ax in ('X','Y'):
  for deg in range(-30,31,2):
   o.matrix_world=Matrix.Translation(root)@Matrix.Rotation(math.radians(deg),4,ax);bpy.context.view_layer.update();gap,n=overlap(tree(o),B,root,D,U,V);assert gap>.025,(kind,ax,deg,gap);poses.append(dict(axis=ax,deg=deg,overlap=gap,rays=n))
 for kd in range(-30,31,10):
  rot=Matrix.Rotation(math.radians(kd),4,'Y');shin.matrix_world=Matrix.Translation(knee)@rot;ank=knee+rot.to_3x3()@(root-knee);bpy.context.view_layer.update();B=tree(shin)
  for ax in ('X','Y'):
   for ad in range(-30,31,10):
    o.matrix_world=Matrix.Translation(ank)@rot@Matrix.Rotation(math.radians(ad),4,ax);bpy.context.view_layer.update()
    err=(o.matrix_world.translation-ank).length;g,n=overlap(tree(o),B,ank,rot.to_3x3()@D,rot.to_3x3()@U,rot.to_3x3()@V);assert g>.025 and err<1e-6
    chain.append(dict(knee=kd,axis=ax,ankle=ad,anchor_error_m=err,overlap=g,rays=n))
 R[kind]=dict(triangles=len(t),dimensions_m=[max(a[i] for a in v)-min(a[i] for a in v) for i in range(3)],pivot=list(root),fixed_ground=ground,ankle_poses=poses,chain_poses=chain)
json.dump(R,open(O/'readback.json','w'),indent=2)
print('VERIFY_OK',[(k,v['dimensions_m'],len(v['fixed_ground']),min(r['overlap'] for r in v['ankle_poses']),min(r['overlap'] for r in v['chain_poses'])) for k,v in R.items()])
