import bpy as b,bmesh,math,struct,json
from mathutils import Vector
d='/tmp/dot3-key133/plush-windup-key'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=d+'.glb')
 s=b.context.scene;root=b.data.objects.get('KEY_insertion_axis_Y');assert root and root.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==2
 key=next(o for o in obs if o.name.startswith('Double-loop'));stem=next(o for o in obs if o.name.startswith('Separate insertion'))
 total=0;v=[]
 for o in obs:
  me=o.data;me.calc_loop_triangles();total+=len(me.loop_triangles);v.extend(o.matrix_world@p.co for p in me.vertices)
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 assert total<=1000 and abs(max(p.y for p in v))<1e-6
 print(ext,total,[round(max(p[i] for p in v)-min(p[i] for p in v),6) for i in range(3)])
 dg=b.context.evaluated_depsgraph_get()
 for x in (-.044,.044):
  for sign in (-1,1):
   for j in range(12):
    a=j*math.pi/6
    for r,expect in [(.016,False),(.025,True)]:
     hit,p,n,idx,o,m=s.ray_cast(dg,Vector((x+r*math.cos(a),-.038+sign*.10,r*math.sin(a))),Vector((0,-sign,0)),distance=.2)
     assert hit==expect and (not hit or o==key),(ext,x,sign,j,r,hit)
 hit,p,n,idx,o,m=s.ray_cast(dg,Vector((0,.018,0)),Vector((0,-1,0)),distance=.027)
 assert hit and o==stem and abs(p.y)<1e-6
 old=key.matrix_world.copy();stem.location.y+=.12;b.context.view_layer.update()
 assert (key.matrix_world.translation-old.translation).length<1e-6
 print(ext,'96 two-hole axial rays, independent shaft and Y0 datum verified')
with open(d+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
