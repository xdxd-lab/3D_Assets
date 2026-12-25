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
R={}
p=Vector((-.22,0,.78));d0=Vector((-.067,0,.005)).normalized();u0=Vector((d0.z,0,-d0.x));v0=Vector((0,1,0))
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('cloud-elephant-ear-l.blend'));bpy.context.scene.frame_set(1);obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 else:obs=imp('cloud-elephant-ear-l.glb')
 assert len(obs)==1;o=obs[0];assert (o.location-p).length<1e-6 and len(o.data.materials)==2
 v,t=mesh(o);assert len(t)==704
 def key(p):return tuple(round(x,6) for x in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in edges.values())
 head=imp('cloud-elephant-head.glb')[0];H=tree(head)
 o.animation_data_clear();rows=[]
 for x in (-35,-17.5,0,17.5,35):
  for y in (-25,-12.5,0,12.5,25):
   rot=Matrix.Rotation(math.radians(y),3,'Y')@Matrix.Rotation(math.radians(x),3,'X')
   o.matrix_world=Matrix.Translation(p)@rot.to_4x4();bpy.context.view_layer.update();T=tree(o);d=rot@d0
   overlaps=[]
   for i in range(-4,5):
    for j in range(-4,5):
     if i*i+j*j>16:continue
     q=p+rot@(u0*i*.0015+v0*j*.0015);a=interval(H,q,d);b=interval(T,q,d)
     assert a and b,(x,y,i,j)
     overlaps.append(min(a[1],b[1])-max(a[0],b[0]))
   rows.append({'flip_x_deg':x,'tilt_y_deg':y,'rays':len(overlaps),'min_overlap_m':min(overlaps)})
   assert min(overlaps)>.025,(x,y,min(overlaps))
 R[kind]={'dimensions':[max(q[i] for q in v)-min(q[i] for q in v) for i in range(3)],'verts':len(v),'tris':len(t),'pivot':list(p),'pose_checks':rows}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',[(k,v['dimensions'],min(t['min_overlap_m'] for t in v['pose_checks'])) for k,v in R.items()])
