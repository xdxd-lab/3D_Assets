import bpy,bmesh,math,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='lake-seal-whisker-roots'
def meshes(scene):
 return [o for o in scene.objects if o.type=='MESH' and o.name.startswith(('PAD_','MARKS_'))]
def geom(obs):
 p=[];n=0
 for o in obs:
  m=o.data;m.calc_loop_triangles();p.extend(o.matrix_world@v.co for v in m.vertices);n+=len(m.loop_triangles)
 bb=[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
 return p,n,bb
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
obs=meshes(bpy.context.scene);p,n,bb=geom(obs)
assert n<=1000 and len(obs)==4 and list(bpy.data.objects['WHISKER_PAIR_ORIGIN'].matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
E={};B=[];rayerr=[]
for side in ('L','R'):
 o=bpy.data.objects['PAD_'+side];m=o.data
 bm=bmesh.new();bm.from_mesh(m);assert all(e.is_manifold and e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 B.append([min((o.matrix_world@v.co).x for v in m.vertices),max((o.matrix_world@v.co).x for v in m.vertices)])
 bvh=BVHTree.FromPolygons([v.co for v in m.vertices],[q.vertices[:] for q in m.polygons])
 for i in range(1,6):
  e=bpy.data.objects['WHISKER_'+side+'_'+str(i).zfill(2)];assert e.parent==o
  axis=e.matrix_world.to_quaternion()@Vector((0,0,1));assert axis.y<-.55 and axis.x*(-1 if side=='L' else 1)>.60
  p0=e.location
  loc,no,j,d=bvh.ray_cast(Vector((p0.x,-.05,p0.z)),Vector((0,1,0)),.05)
  assert loc is not None and (loc-p0).length<1e-7
  rayerr.append((loc-p0).length);E[e.name]=(e.matrix_world.translation.copy(),axis)
gap=B[1][0]-B[0][1];assert gap>.010
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
g=meshes(bpy.context.scene);gp,gn,gb=geom(g);err=max(min((x-y).length for y in p) for x in gp)
assert len(g)==4 and gn==n and err<1e-6
pe=[];ae=[]
for name,(pos,axis) in E.items():
 e=bpy.data.objects[name];pe.append((e.matrix_world.translation-pos).length);ae.append((e.matrix_world.to_quaternion()@Vector((0,0,1))-axis).length)
assert max(pe)<1e-6 and max(ae)<1e-5
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,closed_pad_meshes=2,graphic_mark_meshes=2,pad_gap_m=gap,anchor_count=len(E),anchor_surface_max_residual_m=max(rayerr),glb_anchor_position_max_residual_m=max(pe),glb_anchor_axis_max_residual=max(ae),glb_geometry_error_m=err,glb_external_uris=False,engine_tested=False),open('verification.json','w'),indent=2)
