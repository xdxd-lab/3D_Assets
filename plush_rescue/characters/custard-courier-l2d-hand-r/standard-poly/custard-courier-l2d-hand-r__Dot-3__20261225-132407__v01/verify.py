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
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('custard-courier-paw-r.blend'));obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 else:obs=imp('custard-courier-paw-r.glb')
 assert len(obs)==1;o=obs[0];p=Vector((.24,0,.27));assert (o.location-p).length<1e-6
 assert len(o.data.materials)==1 and 'Open' in o.data.shape_keys.key_blocks
 l=imp('custard-courier-paw-l.glb')[0];f=imp('custard-courier-forearm-r.glb')[0]
 c=colors(o);lc=colors(l);rows=[]
 for a in range(11):
  v=a/10;o.data.shape_keys.key_blocks['Open'].value=v;l.data.shape_keys.key_blocks['Open'].value=v;bpy.context.view_layer.update()
  vs,t=mesh(o);ls,_=mesh(l);assert len(t)==720
  def key(p):return tuple(round(x,6) for x in p)
  edges=Counter(tuple(sorted((key(vs[a]),key(vs[b])))) for tri in t for a,b in zip(tri,tri[1:]+tri[:1]))
  assert all(n==2 for n in edges.values()),Counter(edges.values())
  err=[];color=[]
  for i,q in enumerate(vs):
   r=Vector((-q.x,q.y,q.z));j=min(range(len(ls)),key=lambda j:(r-ls[j]).length_squared);err.append((r-ls[j]).length);color.append(max(abs(a-b) for a,b in zip(c[i],lc[j])))
  assert max(err)<1e-5 and max(color)<.008
  dims=[max(q[i] for q in vs)-min(q[i] for q in vs) for i in range(3)]
  rows.append(dict(weight=v,triangles=len(t),verts=len(vs),dims=dims,mirror_max_m=max(err),color_error=max(color)))
 elbow=Vector((.225,0,.4));local=Vector((.015,0,-.13));pose=[]
 for i in range(11):
  o.data.shape_keys.key_blocks['Open'].value=i/10
  for deg in range(-30,31,10):
   rot=Matrix.Rotation(math.radians(deg),4,'Y');f.matrix_world=Matrix.Translation(elbow)@rot;wp=f.matrix_world@local;bpy.context.view_layer.update();F=tree(f)
   for wrist in (-15,0,15):
    o.matrix_world=Matrix.Translation(wp)@rot@Matrix.Rotation(math.radians(wrist),4,'Y');bpy.context.view_layer.update();gap,n=overlap(tree(o),F,wp)
    assert gap>.025,(i,deg,wrist,gap)
    pose.append(dict(open=i/10,elbow=deg,wrist=wrist,overlap_m=gap,samples=n))
 assert rows[-1]['dims'][0]/rows[0]['dims'][0]>1.20
 R[kind]={'pivot':list(p),'shapes':rows,'joint_checks':pose}
json.dump(R,open('readback.json','w'),indent=2)
print('VERIFY_OK',[(k,v['shapes'][0],v['shapes'][-1],len(v['joint_checks']),min(p['overlap_m'] for p in v['joint_checks'])) for k,v in R.items()])
