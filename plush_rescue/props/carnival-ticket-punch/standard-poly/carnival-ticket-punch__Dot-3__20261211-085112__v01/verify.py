import bpy as b,bmesh,math,struct,json
from mathutils import Vector
d='/tmp/dot3-punch141/carnival-ticket-punch'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=d+'.glb')
 s=b.context.scene;root=b.data.objects.get('TICKET_PUNCH_origin');pivot=b.data.objects.get('TICKET_PUNCH_upper_hinge_Y')
 assert root and pivot and root.matrix_world.translation.length<1e-6 and pivot.matrix_world.translation.length<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==6
 upper=next(o for o in obs if o.name.startswith('Moving upper'));lower=next(o for o in obs if o.name.startswith('Fixed lower'));tip=next(o for o in obs if o.name.startswith('Blunt decorative'))
 assert upper.parent==pivot and tip.parent==pivot and lower.parent==root
 n=0;v=[]
 for o in obs:
  me=o.data;me.calc_loop_triangles();n+=len(me.loop_triangles);v.extend(o.matrix_world@p.co for p in me.vertices)
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 assert n<=1000
 dg=b.context.evaluated_depsgraph_get()
 for y in (-.007,-.0035,0,.0035,.007):
  for z in (-.004,-.002,0,.002,.004):
   assert not s.ray_cast(dg,Vector((.10,y,z)),Vector((-1,0,0)),distance=.065)[0]
 hi=[];lo=[]
 for x in (.046,.049,.052):
  for y in (-.002,0,.002):
   hit,p,nn,i,o,m=s.ray_cast(dg,Vector((x,y,0)),Vector((0,0,1)),distance=.03);assert hit and o==tip;hi.append(p.z)
   hit,p,nn,i,o,m=s.ray_cast(dg,Vector((x,y,0)),Vector((0,0,-1)),distance=.03);assert hit and o==lower;lo.append(p.z)
 gap=min(hi)-max(lo);assert gap>.013
 pivot.rotation_mode='XYZ';before=upper.matrix_world@Vector((.060,0,.020));fixed=lower.matrix_world.copy()
 pivot.rotation_euler.y=-math.radians(12);b.context.view_layer.update();delta=(upper.matrix_world@Vector((.060,0,.020))).z-before.z
 assert delta>.010 and (lower.matrix_world.translation-fixed.translation).length<1e-6
 print(ext,n,[round(max(p[i] for p in v)-min(p[i] for p in v),6) for i in range(3)],round(gap*1000,3),'mm sampled jaw gap, 25 insertion rays, 12° independent pivot')
with open(d+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
