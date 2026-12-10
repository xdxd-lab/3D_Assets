import bpy as b, bmesh, struct, json, math
from mathutils import Vector
d='/tmp/dot3-wing119/bamboo-crane-wing'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True)
  b.ops.import_scene.gltf(filepath=d+'.glb')
 s=b.context.scene;root=b.data.objects.get('WING_mount_origin_Y_bore_axis');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH']
 assert len(obs)==16 and sum(o.name.startswith('Remex ') for o in obs)==8 and sum(o.name.startswith('Covert ') for o in obs)==6
 n=0;v=[]
 for o in obs:
  o.data.calc_loop_triangles();n+=len(o.data.loop_triangles);v.extend(o.matrix_world@p.co for p in o.data.vertices)
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 assert n<=1000
 print(ext,n,[round(max(a[i] for a in v)-min(a[i] for a in v),6) for i in range(3)])
 dg=b.context.evaluated_depsgraph_get()
 for sign in (-1,1):
  for i in range(12):
   a=i*math.pi/6
   for r,expect in ((.0195,False),(.031,True)):
    hit,p,nn,idx,o,m=s.ray_cast(dg,Vector((r*math.cos(a),sign*.2,r*math.sin(a))),Vector((0,-sign,0)),distance=.4)
    assert hit==expect and (not hit or o.name.startswith('Bronze mounting')), (ext,r,sign,i,hit,o)
 print(ext,'48 bore/rim rays, both directions passed; independent 14 feathers')
with open(d+'.glb','rb') as f:
 h=f.read(12);n,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(n));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
