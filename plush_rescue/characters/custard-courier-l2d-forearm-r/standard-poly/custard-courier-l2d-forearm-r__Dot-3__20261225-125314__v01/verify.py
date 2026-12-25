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
 a,*_=B.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
 b,*_=B.ray_cast(Vector((x,-1,z)),Vector((0,1,0)))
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
   gap=min(a[1],b[1])-max(a[0],b[0]);out.append(gap)
 return min(out),len(out)
def colors(o):
 a=o.data.color_attributes.active_color;assert a is not None
 if a.domain=='POINT':return [list(v.color) for v in a.data]
 r=[None]*len(o.data.vertices)
 for l,d in zip(o.data.loops,a.data):r[l.vertex_index]=list(d.color)
 return r
R={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('custard-courier-forearm-r.blend'));bpy.context.scene.frame_set(1);obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 else:obs=imp('custard-courier-forearm-r.glb')
 assert len(obs)==1;o=obs[0];pivot=Vector((.225,0,.4));assert (o.location-pivot).length<1e-6
 assert len(o.data.materials)==1
 v,t=mesh(o);assert len(t)==720
 # Geometric manifold check by rounded positions, avoids attribute-split import seams.
 def key(p):return tuple(round(x,6) for x in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]))
 assert all(n==2 for n in edges.values()),Counter(edges.values())
 lv=imp('custard-courier-forearm-l.glb')[0];w,_=mesh(lv);c=colors(o);lc=colors(lv)
 errors=[];diff=[]
 for i,p in enumerate(v):
  q=Vector((-p.x,p.y,p.z));j=min(range(len(w)),key=lambda j:(q-w[j]).length_squared);errors.append((q-w[j]).length);diff.append(max(abs(a-b) for a,b in zip(c[i],lc[j])))
 assert max(errors)<1e-5 and max(diff)<.008,(max(errors),max(diff))
 u=imp('custard-courier-upper-arm-r.glb')[0];U=tree(u)
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16)
 hand=bpy.context.object;hand.scale=(.035,.038,.042)
 # remove animation from loaded source only in transient verification scene
 o.animation_data_clear()
 rows=[]
 for deg in range(-30,31,2):
  o.matrix_world=Matrix.Translation(pivot)@Matrix.Rotation(math.radians(deg),4,'Y');bpy.context.view_layer.update()
  F=tree(o);wp=o.matrix_world@Vector((.015,0,-.13));hand.location=wp;bpy.context.view_layer.update()
  elbow,n=overlap(F,U,pivot);wrist,n2=overlap(F,tree(hand),wp)
  assert elbow>.025 and wrist>.025,(deg,elbow,wrist)
  rows.append(dict(angle_deg=deg,elbow_min_overlap_m=elbow,wrist_proxy_min_overlap_m=wrist,samples=[n,n2],wrist=list(wp)))
 R[kind]={'triangles':len(t),'verts':len(v),'dimensions':[max(p[i] for p in v)-min(p[i] for p in v) for i in range(3)],'pivot':list(pivot),'mirror_max_m':max(errors),'color_error':max(diff),'pose_checks':rows}
json.dump(R,open('readback.json','w'),indent=2)
print('VERIFY_OK',[(k,v['dimensions'],v['mirror_max_m'],v['color_error'],min(p['elbow_min_overlap_m'] for p in v['pose_checks']),min(p['wrist_proxy_min_overlap_m'] for p in v['pose_checks'])) for k,v in R.items()])
