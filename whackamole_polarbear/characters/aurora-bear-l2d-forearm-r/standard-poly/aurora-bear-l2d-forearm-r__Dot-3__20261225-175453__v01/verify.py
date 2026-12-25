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
p=Vector((.235,0,.40));el=Vector((.25,0,.27));D=(el-p).normalized();L=(el-p).length;U=Vector((-D.z,0,D.x));V=Vector((0,1,0))
R={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('aurora-bear-forearm-r.blend'));bpy.context.scene.frame_set(1);obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 else:obs=imp('aurora-bear-forearm-r.glb')
 assert len(obs)==1;o=obs[0];assert (o.location-p).length<1e-6 and len(o.data.materials)==1
 v,t=mesh(o);assert len(t)==720
 def key(p):return tuple(round(x,6) for x in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in edges.values())
 l=imp('aurora-bear-forearm-l.glb')[0];w,_=mesh(l)
 mirror=max(min((Vector((-q.x,q.y,q.z))-r).length for r in w) for q in v);assert mirror<1e-6
 assert max(abs(a-b) for a,b in zip(o.data.materials[0].node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value,l.data.materials[0].node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value))<1e-6
 body=imp('aurora-bear-upper-arm-r.glb')[0];B=tree(body)
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16);proxy=bpy.context.object;proxy.scale=(.039,.038,.052)
 o.animation_data_clear();rows=[]
 for deg in range(-30,31,2):
  rot=Matrix.Rotation(math.radians(deg),3,'Y');o.matrix_world=Matrix.Translation(p)@rot.to_4x4();ek=p+rot@(D*L);proxy.location=p+rot@(D*(L+.020));proxy.rotation_euler=(rot@D.to_track_quat('Z','Y').to_matrix()).to_euler();bpy.context.view_layer.update();T=tree(o)
  shoulder,n=overlap(T,B,p,rot@D,rot@U,rot@V)
  elbow,n2=overlap(T,tree(proxy),ek,rot@D,rot@U,rot@V)
  rows.append(dict(angle=deg,elbow_overlap_m=shoulder,wrist_proxy_overlap_m=elbow,rays=[n,n2],wrist=list(ek)))
  assert shoulder>.025 and elbow>.025,(deg,shoulder,elbow)
 R[kind]={'dimensions':[max(q[i] for q in v)-min(q[i] for q in v) for i in range(3)],'verts':len(v),'tris':len(t),'pivot':list(p),'mirror_max_m':mirror,'pose_checks':rows}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',[(k,v['dimensions'],v['mirror_max_m'],min(t['elbow_overlap_m'] for t in v['pose_checks']),min(t['wrist_proxy_overlap_m'] for t in v['pose_checks'])) for k,v in R.items()])
