import bpy as b,bmesh,math,struct,json
from mathutils import Vector
d='/tmp/dot3-crank137/garden-window-crank'
for ext in ('blend','glb'):
 if ext=='blend':b.ops.wm.open_mainfile(filepath=d+'.blend')
 else:
  b.ops.wm.read_factory_settings(use_empty=True);b.ops.import_scene.gltf(filepath=d+'.glb')
 s=b.context.scene;root=b.data.objects.get('CRANK_mount_Z0');pin=b.data.objects.get('CRANK_swivel_Z')
 assert root and root.matrix_world.translation.length<1e-6 and pin and abs(pin.matrix_world.translation.z-.024)<1e-6
 obs=[o for o in root.children_recursive if o.type=='MESH'];assert len(obs)==4
 plate=next(o for o in obs if o.name.startswith('Skylight mounting'))
 arm=next(o for o in obs if o.name.startswith('Bent green'));knob=next(o for o in obs if o.name.startswith('Walnut grip'))
 assert arm.parent==pin and knob.parent==pin and plate.parent==root
 t=0;v=[]
 for o in obs:
  me=o.data;me.calc_loop_triangles();t+=len(me.loop_triangles);v.extend(o.matrix_world@p.co for p in me.vertices)
  if ext=='blend':
   bm=bmesh.new();bm.from_mesh(me);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 assert t<=1000
 for c in (-.04,.04):
  for i in range(12):
   a=i*2*math.pi/12
   for r,e in ((.005,False),(.009,True)):
    hit,p,n,j=plate.ray_cast(Vector((r*math.cos(a),c+r*math.sin(a),-.01)),Vector((0,0,1)),distance=.026)
    assert hit==e and (not hit or (abs(p.z)<1e-6 and n.z<-.999)),(ext,i,r,hit,p)
 pin.rotation_mode='XYZ';old=plate.matrix_world.copy();a=knob.matrix_world@Vector((.128,0,.095))
 for i in range(24):
  pin.rotation_euler.z=i*math.pi/12;b.context.view_layer.update()
  assert (plate.matrix_world.translation-old.translation).length<1e-6
  if i==6: assert ((knob.matrix_world@Vector((.128,0,.095)))-a).length>.15
  assert min((o.matrix_world@x.co).z for o in (arm,knob) for x in o.data.vertices)>.0239
 pin.rotation_euler.z=0;b.context.view_layer.update()
 print(ext,t,[round(max(p[i] for p in v)-min(p[i] for p in v),6) for i in range(3)],'48 mounting rays and 24 pivot angles above plate')
with open(d+'.glb','rb') as f:
 h=f.read(12);sz,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz));assert h[:4]==b'glTF' and not any('uri' in a for k in ('buffers','images') for a in j.get(k,[]))
print('No external GLB URIs')
