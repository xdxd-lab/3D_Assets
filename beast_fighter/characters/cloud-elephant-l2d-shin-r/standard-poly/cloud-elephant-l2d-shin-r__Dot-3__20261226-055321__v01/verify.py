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
def overlap(A,B,p,R,rad=.008):
 d=R@Vector((0,0,1));out=[]
 for i in range(-4,5):
  for j in range(-4,5):
   if i*i+j*j>16:continue
   q=p+R@Vector((i*rad/4,j*rad/4,0));a=interval(A,q,d);b=interval(B,q,d)
   assert a and b,(p,i,j)
   out.append(min(a[1],b[1])-max(a[0],b[0]))
 return min(out),len(out)
def colors(o):
 a=o.data.color_attributes.active_color
 if a is None:
  b=o.data.materials[0].node_tree.nodes.get('Principled BSDF');assert b is not None
  return [list(b.inputs['Base Color'].default_value)]*len(o.data.vertices)
 if a.domain=='POINT':return [list(v.color) for v in a.data]
 r=[None]*len(o.data.vertices)
 for l,d in zip(o.data.loops,a.data):r[l.vertex_index]=list(d.color)
 return r
R={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('cloud-elephant-shin-r.blend'));bpy.context.scene.frame_set(1);obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 else:obs=imp('cloud-elephant-shin-r.glb')
 assert len(obs)==1;o=obs[0];p=Vector((.1,0,.16));assert (o.location-p).length<1e-6 and len(o.data.materials)==1
 v,t=mesh(o);assert len(t)==720
 def key(p):return tuple(round(x,6) for x in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in edges.values())
 l=imp('cloud-elephant-shin-l.glb')[0];w,_=mesh(l);c=colors(o);lc=colors(l);errors=[];diff=[]
 for i,q in enumerate(v):
  r=Vector((-q.x,q.y,q.z));j=min(range(len(w)),key=lambda j:(r-w[j]).length_squared);errors.append((r-w[j]).length);diff.append(max(abs(a-b) for a,b in zip(c[i],lc[j])))
 assert max(errors)<1e-5 and max(diff)<.008
 body=imp('cloud-elephant-thigh-r.glb')[0];B=tree(body)
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16);proxy=bpy.context.object;proxy.scale=(.038,.048,.039)
 o.animation_data_clear();rows=[]
 for axis,deg in [(ax,d) for ax in ('X','Y') for d in range(-30,31,2)]:
  rot=Matrix.Rotation(math.radians(deg),3,axis);rr=rot.to_4x4();o.matrix_world=Matrix.Translation(p)@rr;kp=o.matrix_world@Vector((0,0,-.11));proxy.location=o.matrix_world@Vector((0,0,-.115));proxy.rotation_euler=rot.to_euler();bpy.context.view_layer.update();T=tree(o)
  hip,n=overlap(T,B,p,rot);knee,n2=overlap(T,tree(proxy),kp,rot)
  assert hip>.025 and knee>.025,(deg,hip,knee)
  rows.append(dict(axis=axis,angle=deg,knee_axial_overlap_m=hip,ankle_proxy_axial_overlap_m=knee,rays=[n,n2],ankle=list(kp)))
 R[kind]={'dimensions':[max(q[i] for q in v)-min(q[i] for q in v) for i in range(3)],'verts':len(v),'tris':len(t),'pivot':list(p),'mirror_max_m':max(errors),'color_error':max(diff),'pose_checks':rows}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',[(k,v['dimensions'],v['mirror_max_m'],v['color_error'],min(t['knee_axial_overlap_m'] for t in v['pose_checks']),min(t['ankle_proxy_axial_overlap_m'] for t in v['pose_checks'])) for k,v in R.items()])
