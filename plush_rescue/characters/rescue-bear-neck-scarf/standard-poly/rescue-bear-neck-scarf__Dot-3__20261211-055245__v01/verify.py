import bpy as b,bmesh,math,struct,json
from mathutils import Vector
d='/tmp/dot3-scarf129/rescue-bear-neck-scarf'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=d+'.glb')
 s=b.context.scene;root=b.data.objects.get('SCARF_center_neck_datum');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==2
 wrap=next(o for o in obs if o.name.startswith('Scarf neck'));tail=next(o for o in obs if o.name.startswith('Separate hanging'))
 n=0;v=[]
 for o in obs:
  o.data.calc_loop_triangles();n+=len(o.data.loop_triangles);v.extend(o.matrix_world@p.co for p in o.data.vertices)
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 assert n<=1000
 print(ext,n,[round(max(p[i] for p in v)-min(p[i] for p in v),6) for i in range(3)])
 dg=b.context.evaluated_depsgraph_get()
 for j in range(32):
  a=j*2*math.pi/32
  for rx,ry,expected in [(.103,.088,False),(.12,.105,True)]:
   hit,p,nrm,i,o,m=s.ray_cast(dg,Vector((rx*math.cos(a),ry*math.sin(a),.1)),Vector((0,0,-1)),distance=.211)
   assert hit==expected and (not hit or o==wrap)
 head=min(v,key=lambda q:q.z)
 assert head.z<-.145 and head.y<-.14
 start=tail.location.copy();wm=wrap.matrix_world.copy();tail.location.x+=.10;b.context.view_layer.update()
 assert (wrap.matrix_world.translation-wm.translation).length<1e-8 and (tail.location-start).length>.099
 tail.location=start
 print(ext,'32 neck opening and 32 annulus samples, independent tail motion verified')
with open(d+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
