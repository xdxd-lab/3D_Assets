import bpy as b,bmesh,json,struct,math
from mathutils import Vector
base='/tmp/dot3-tail125/pup-tail-loop'
for ext in ('blend','glb'):
 if ext=='blend': b.ops.wm.open_mainfile(filepath=base+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=base+'.glb')
 s=b.context.scene;root=b.data.objects.get('TAIL_root_datum_X0');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==11
 n=0;v=[]
 for o in obs:
  me=o.data;me.calc_loop_triangles();n+=len(me.loop_triangles);v.extend(o.matrix_world@p.co for p in me.vertices)
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 dims=[round(max(q[i] for q in v)-min(q[i] for q in v),6) for i in range(3)]
 assert n<=1000 and abs(min(q.x for q in v))<1e-6
 top=max(v,key=lambda q:q.z); far=max(v,key=lambda q:q.x); print('highest and farthest',tuple(top),tuple(far)); assert top.z>.124 and top.x < far.x-.012 and far.x>.143
 dg=b.context.evaluated_depsgraph_get()
 for i in range(18):
  a=i*2*math.pi/18
  hit,p,nrm,idx,o,m=s.ray_cast(dg,Vector((-.04,.025*math.cos(a),.028*math.sin(a))),Vector((1,0,0)),distance=.049)
  assert hit and nrm.x<-.999 and abs(p.x)<1e-6 and o.name=='Curled felt tail'
  assert o.data.materials[o.data.polygons[idx].material_index].name=='Dark root attachment'
 print(ext,n,dims,'18 planar root samples; ivory-tip curl checks passed')
with open(base+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
