import bpy as b,bmesh,math,struct,json
from mathutils import Vector
d='/tmp/dot3-coupler139/garden-hose-coupler'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=d+'.glb')
 o=b.data.objects.get('Garden hose reducing coupler');assert o and o.matrix_world.translation.length<1e-6
 me=o.data;me.calc_loop_triangles();T=len(me.loop_triangles);assert T<=600
 if ext=='blend':
  bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 v=[o.matrix_world@p.co for p in me.vertices]
 print(ext,T,[round(max(p[i] for p in v)-min(p[i] for p in v),6) for i in range(3)])
 for x,r in ((-.043,.014),(.042,.010)):
  for j in range(18):
   a=j*2*math.pi/18
   hit,p,n,i=o.ray_cast(Vector((x,0,0)),Vector((0,math.cos(a),math.sin(a))),distance=.022)
   assert hit and abs(math.hypot(p.y,p.z)-r)<3e-6
 for side in (-1,1):
  for j in range(18):
   a=j*2*math.pi/18
   hit,p,n,i=o.ray_cast(Vector((side*.06,.0094*math.cos(a),.0094*math.sin(a))),Vector((-side,0,0)),distance=.12)
   assert not hit
 hit,p,n,i=o.ray_cast(Vector((-.060,.012,0)),Vector((1,0,0)),distance=.120)
 assert hit and -.015<p.x<-.013
 print(ext,'36 radial rim measures and 36 through-bore rays; larger side reduces to smaller aperture')
with open(d+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
