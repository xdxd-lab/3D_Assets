import bpy,math,os,json
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from collections import Counter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();vs=[e.matrix_world@v.co for v in m.vertices];ts=[tuple(t.vertices) for t in m.loop_triangles];e.to_mesh_clear();assert all(math.isfinite(a) for v in vs for a in v);assert all((vs[b]-vs[a]).cross(vs[c]-vs[a]).length>1e-12 for a,b,c in ts);return vs,ts
def tree(o):
 v,t=mesh(o);return BVHTree.FromPolygons(v,t,all_triangles=True)
def interval(B,p,d):
 a,*_=B.ray_cast(p+d,-d);b,*_=B.ray_cast(p-d,d)
 if a is None or b is None:return None
 return (b-p).dot(d),(a-p).dot(d)
def overlap(A,B,p,d,u,v,rad=.008):
 out=[]
 for i in range(-4,5):
  for j in range(-4,5):
   if i*i+j*j>16:continue
   q=p+u*i*rad/4+v*j*rad/4;a=interval(A,q,d);b=interval(B,q,d)
   assert a and b,(p,i,j)
   out.append(min(a[1],b[1])-max(a[0],b[0]))
 return min(out),len(out)
p=Vector((.245,0,.40));s=Vector((.20,0,.57));w=Vector((.26,0,.27));D=(w-p).normalized();U=Vector((D.z,0,-D.x));V=Vector((0,1,0))
bpy.ops.wm.read_factory_settings(use_empty=True)
arm=imp('upper-arm-r.glb')[0];fore=imp('delivery/bamboo-panda-forearm-r.glb')[0]
A0=arm.matrix_world.copy();F0=fore.matrix_world.copy();rows=[]
for shoulder in range(-30,31,10):
 sr=Matrix.Rotation(math.radians(shoulder),4,'Y');sp=Matrix.Translation(s)@sr@Matrix.Translation(-s)
 arm.matrix_world=sp@A0
 for elbow in range(-30,31,5):
  er=Matrix.Rotation(math.radians(elbow),4,'Y');ep=Matrix.Translation(p)@er@Matrix.Translation(-p)
  fore.matrix_world=sp@ep@F0;bpy.context.view_layer.update()
  elbow_world=sp@p; wrist_world=sp@ep@w
  assert (fore.location-elbow_world).length<1e-6
  assert abs((wrist_world-elbow_world).length-(w-p).length)<1e-6
  r=(sr@er).to_3x3();gap,n=overlap(tree(fore),tree(arm),elbow_world,r@D,r@U,r@V)
  assert gap>.025,(shoulder,elbow,gap)
  rows.append(dict(shoulder_deg=shoulder,elbow_deg=elbow,overlap_m=gap,rays=n,elbow=list(elbow_world),wrist=list(wrist_world)))
json.dump(rows,open('delivery/compound-poses.json','w'),indent=2)
print('PASS',len(rows),min(r['overlap_m'] for r in rows))
