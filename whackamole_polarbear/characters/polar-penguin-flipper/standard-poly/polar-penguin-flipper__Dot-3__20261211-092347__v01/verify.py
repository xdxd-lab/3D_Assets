import bpy,bmesh, math,json,struct
from mathutils import Vector, Matrix
f='polar-penguin-flipper'
def inspect(o,closed=True):
 m=o.data;m.calc_loop_triangles()
 bm=bmesh.new();bm.from_mesh(m)
 if closed:
  assert all(e.is_manifold for e in bm.edges)
  assert bm.calc_volume(signed=True)>0
  result=bm.calc_volume(signed=True)
 else:result=None
 bm.free()
 vs=[o.matrix_world@v.co for v in m.vertices]
 bounds=[[min(v[i] for v in vs) for i in range(3)],[max(v[i] for v in vs) for i in range(3)]]
 return {'triangles':len(m.loop_triangles),'bounds_m':bounds,'volume_m3':result,'world_pivot_m':list(o.matrix_world.translation),'materials':[k.name for k in m.materials]},vs
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
o=bpy.data.objects['PENGUIN_FLIPPER_R']
d,rv=inspect(o);assert d['triangles']<=1000 and d['world_pivot_m']==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
assert sum(abs(v.x)<1e-7 for v in rv)==24 and d['bounds_m'][0][0]==0
# Test Blender's actual mirror modifier at the shoulder; keep the routes independent.
dup=o.copy();o.users_collection[0].objects.link(dup)
mm=dup.modifiers.new('Mirror acceptance','MIRROR');mm.use_axis=(True,False,False);mm.use_mirror_merge=False
dep=bpy.context.evaluated_depsgraph_get();ev=dup.evaluated_get(dep);me=ev.to_mesh()
left=[ev.matrix_world@v.co for v in me.vertices if v.co.x < -1e-7]
right=[v for v in rv if v.x>1e-7]
assert len(left)==len(right)
err=max(min((Vector((-v.x,v.y,v.z))-l).length for l in left) for v in right)
assert err<=1e-7
ev.to_mesh_clear()
with open(f+'.glb','rb') as fd:
 magic,version,total=struct.unpack('<4sII',fd.read(12))
 n,t=struct.unpack('<I4s',fd.read(8));j=json.loads(fd.read(n))
 fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and version==2 and t==b'JSON'
assert all('uri' not in q for q in j.get('buffers',[])+j.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=f+'.glb')
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(meshes)==1
e,vs=inspect(meshes[0],False)
assert e['triangles']==d['triangles'] and e['world_pivot_m']==[0,0,0]
assert max(abs(e['bounds_m'][a][i]-d['bounds_m'][a][i]) for a in range(2) for i in range(3))<1e-6
assert len(e['materials'])==3
err_glb=max(min((v-w).length for w in rv) for v in vs)
assert err_glb<1e-6
json.dump({'blend':d,'glb':e,'glb_bytes':total,'mirror_matched_vertices':len(left),'mirror_max_error_m':err,'glb_bounds_match':True,'glb_geometry_max_error_m':err_glb,'glb_external_uris':False,'engine_tested':False},open('verification.json','w'),indent=2)
