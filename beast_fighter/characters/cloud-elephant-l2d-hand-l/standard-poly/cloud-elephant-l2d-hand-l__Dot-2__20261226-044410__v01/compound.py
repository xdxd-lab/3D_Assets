import bpy,math,os,json
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from collections import Counter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();vs=[e.matrix_world@v.co for v in m.vertices];ts=[tuple(t.vertices) for t in m.loop_triangles];e.to_mesh_clear();assert all(math.isfinite(c) for v in vs for c in v);assert all((vs[b]-vs[a]).cross(vs[c]-vs[a]).length>1e-12 for a,b,c in ts);return vs,ts
def tree(o):
 v,t=mesh(o);return BVHTree.FromPolygons(v,t,all_triangles=True)
def rayinterval(B,x,z):
 a,*_=B.ray_cast(Vector((x,1,z)),Vector((0,-1,0)));b,*_=B.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))
 if a is None or b is None:return None
 return b.y,a.y
def overlap(A,B,p,r=.014):
 out=[]
 for i in range(-7,8):
  for j in range(-7,8):
   if i*i+j*j>49:continue
   x=p.x+i*r/7;z=p.z+j*r/7
   a=rayinterval(A,x,z);b=rayinterval(B,x,z)
   assert a and b,(p,i,j)
   out.append(min(a[1],b[1])-max(a[0],b[0]))
 return min(out),len(out)
results={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('delivery/cloud-elephant-hand-l.blend'));o=next(o for o in bpy.context.scene.objects if o.type=='MESH')
 else:o=imp('delivery/cloud-elephant-hand-l.glb')[0]
 fore=imp('reference-forearm-l.glb')[0];upper=imp('reference-upper-arm-l.glb')[0]
 P0=o.matrix_world.copy();F0=fore.matrix_world.copy();A0=upper.matrix_world.copy()
 p=Vector((-.26,0,.27));e=Vector((-.245,0,.40));s=Vector((-.20,0,.57))
 def about(q,d):return Matrix.Translation(q)@Matrix.Rotation(math.radians(d),4,'Y')@Matrix.Translation(-q)
 rows=[]
 for sa in (-30,0,30):
  S=about(s,sa);upper.matrix_world=S@A0
  for ea in range(-30,31,10):
   E=about(e,ea);fore.matrix_world=S@E@F0;bpy.context.view_layer.update();F=tree(fore)
   wp=S@E@p
   for wa in (-15,0,15):
    W=about(p,wa);o.matrix_world=S@E@W@P0
    for j in range(11):
     w=j/10;o.data.shape_keys.key_blocks['Open'].value=w;bpy.context.view_layer.update()
     assert (o.location-wp).length<1e-6
     gap,n=overlap(tree(o),F,wp,r=.012);assert gap>.025,(kind,sa,ea,wa,w,gap)
     rows.append(dict(shoulder=sa,elbow=ea,wrist=wa,open=w,gap_m=gap,samples=n))
 results[kind]=rows
 print('PASS',kind,len(rows),min(r['gap_m'] for r in rows),flush=True)
json.dump(results,open('delivery/compound-poses.json','w'),indent=2)
