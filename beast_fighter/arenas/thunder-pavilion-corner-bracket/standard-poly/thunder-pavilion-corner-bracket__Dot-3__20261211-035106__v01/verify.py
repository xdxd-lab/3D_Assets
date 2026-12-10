import bpy as b,bmesh,struct,json
from mathutils import Vector
f='/tmp/dot3-bracket121/thunder-pavilion-corner-bracket'
for ext in ('blend','glb'):
 if ext=='blend': b.ops.wm.open_mainfile(filepath=f+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True)
  b.ops.import_scene.gltf(filepath=f+'.glb')
 s=b.context.scene;root=b.data.objects.get('BRACKET_90deg_beam_datum');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==19
 n=0;v=[]
 for o in obs:
  o.data.calc_loop_triangles();n+=len(o.data.loop_triangles);v.extend(o.matrix_world@p.co for p in o.data.vertices)
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 assert n<=1000
 print(ext,n,[round(max(q[i] for q in v)-min(q[i] for q in v),6) for i in range(3)])
 dg=b.context.evaluated_depsgraph_get()
 for axis in ('X','Y'):
  for u in (.13,.20,.26,.32,.38,.44,.50,.58):
   for c in (-.10,0,.10):
    x,y=(u,c) if axis=='X' else (c,u)
    hit,p,n,idx,o,m=s.ray_cast(dg,Vector((x,y,.10)),Vector((0,0,-1)),distance=.16)
    assert hit and o.name=='Beam seat '+axis and n.z>.99 and abs(p.z)<1e-6,(ext,axis,x,y,hit)
   x,y=(u,0) if axis=='X' else (0,u)
   hit,p,n,idx,o,m=s.ray_cast(dg,Vector((x,y,-.61)),Vector((0,0,1)),distance=.61)
   assert hit and o.name=='Beam seat '+axis and o.data.materials[o.data.polygons[idx].material_index].name=='Independent turquoise underside',(ext,axis,u,hit,idx,o)
 assert not s.ray_cast(dg,Vector((.24,.24,.1)),Vector((0,0,-1)),distance=.5)[0]
 print(ext,'48 flat seat samples, 16 underside material samples and inside notch clearance passed')
with open(f+'.glb','rb') as q:
 h=q.read(12);n,t=struct.unpack('<II',q.read(8));j=json.loads(q.read(n));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
