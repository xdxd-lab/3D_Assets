import bpy as b,bmesh,math,itertools,json,struct
from mathutils import Vector
from mathutils.geometry import intersect_line_line_2d
d='/tmp/dot3-pads127/rescue-bear-paw-pad'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=d+'.glb')
 s=b.context.scene;root=b.data.objects.get('PAW_pad_install_XY_Z0');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==6 and sum(o.name.startswith('Toe pad') for o in obs)==5
 all_v=[];N=0;out=[];dg=b.context.evaluated_depsgraph_get()
 for o in obs:
  me=o.data;me.calc_loop_triangles();N+=len(me.loop_triangles)
  v=[o.matrix_world@x.co for x in me.vertices];all_v+=v
  assert abs(min(p.z for p in v))<1e-6
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
  vs=[Vector(q) for q in set((round(p.x,7),round(p.y,7)) for p in v if abs(p.z-.0027)<1e-6)]
  cen=sum(vs,Vector((0,0)))/len(vs);vs.sort(key=lambda a:math.atan2(a.y-cen.y,a.x-cen.x));out.append(vs)
  for q in [cen]+[cen.lerp(x,.60) for x in vs[::3]]:
   hit,p,n,i,h,m=s.ray_cast(dg,Vector((q.x,q.y,-.008)),Vector((0,0,1)),distance=.016)
   assert hit and h==o and abs(p.z)<1e-6 and n.z<-.999 and h.data.materials[h.data.polygons[i].material_index].name=='Uncolored back fabric'
 def edges(v):return list(zip(v,v[1:]+v[:1]))
 def dist(p,a,z):
  v=z-a;x=max(0,min(1,(p-a).dot(v)/v.length_squared));return (p-(a+v*x)).length
 gap=1
 for a,z in itertools.combinations(out,2):
  A,Z=edges(a),edges(z)
  assert not any(intersect_line_line_2d(*e,*f) is not None for e in A for f in Z)
  gap=min(gap,min(dist(p,*f) for p in a for f in Z),min(dist(p,*f) for p in z for f in A))
 assert gap>.002
 assert N<=1000
 print(ext,N,[round(max(p[i] for p in all_v)-min(p[i] for p in all_v),6) for i in range(3)],'minimum projected gap mm',round(gap*1000,3),'all six independent backs planar at Z0')
with open(d+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
