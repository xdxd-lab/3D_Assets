import bpy, bmesh, math, struct, json
from mathutils import Vector
d='/tmp/dot3-cradle117/'
R=.45; Z=.65
for fmt in ('blend','glb'):
 if fmt=='blend':bpy.ops.wm.open_mainfile(filepath=d+'thunder-drum-cradle.blend')
 else:
  bpy.ops.wm.read_factory_settings(use_empty=True)
  bpy.ops.import_scene.gltf(filepath=d+'thunder-drum-cradle.glb')
 s=bpy.context.scene; root=bpy.data.objects.get('CRADLE_origin_ground_center');assert root and root.matrix_world.translation.length<1e-5
 ob=[o for o in root.children_recursive if o.type=='MESH'];assert len(ob)==10
 T=0; allv=[]
 for o in ob:
  o.data.calc_loop_triangles();T+=len(o.data.loop_triangles)
  allv.extend(o.matrix_world@v.co for v in o.data.vertices)
  if fmt=='blend':
   bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 lo=[min(v[i] for v in allv) for i in range(3)];hi=[max(v[i] for v in allv) for i in range(3)];print(fmt,T,lo,hi)
 assert T<=600 and abs(lo[2])<1e-5
 dg=bpy.context.evaluated_depsgraph_get()
 errs=[]
 for y in (-.31,.31):
  for a in range(-48,49,2):
   x=R*math.sin(math.radians(a));expect=Z-R*math.cos(math.radians(a))
   hit,p,n,i,o,m=s.ray_cast(dg,Vector((x,y,.9)),Vector((0,0,-1)))
   assert hit and 'concave saddle' in o.name and n.z>.6
   errs.append(abs(p.z-expect))
 assert max(errs)<.002
 print(fmt,len(errs),'saddle ray samples; maximum residual mm',round(max(errs)*1000,4))
with open(d+'thunder-drum-cradle.glb','rb') as f:
 h=f.read(12);sz,typ=struct.unpack('<II',f.read(8));j=json.loads(f.read(sz))
 assert len(h)==12 and h[:4]==b'glTF' and not any('uri' in e for key in ('buffers','images') for e in j.get(key,[]))
print('Passed source reopen, clean GLB import and no external GLB URI')
