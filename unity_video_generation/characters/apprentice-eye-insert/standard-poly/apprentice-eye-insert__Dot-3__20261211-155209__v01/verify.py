import bpy,bmesh,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='apprentice-eye-insert'
names=[kind+'_'+k for k in ('L','R') for kind in ('SCLERA','IRIS','PUPIL')]
def mesh(obs):
 p=[];n=0
 for o in obs:
  o.data.calc_loop_triangles();n+=len(o.data.loop_triangles);p.extend(o.matrix_world@v.co for v in o.data.vertices)
 return p,n,[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
def obj():return [bpy.data.objects[n] for n in names]
def bv(o):
 return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[f.vertices[:] for f in o.data.polygons])
bpy.ops.wm.open_mainfile(filepath=f+'.blend');oo=obj();p,n,bb=mesh(oo)
assert n<=1000 and not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
neutral={o.name:o.matrix_world.translation.copy() for o in oo}
for o in oo:
 bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold and e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
def check(k):
 white=bpy.data.objects['SCLERA_'+k];iris=bpy.data.objects['IRIS_'+k];pupil=bpy.data.objects['PUPIL_'+k]
 assert iris.parent==pupil.parent and iris.parent!=white.parent
 a,b,c=[bv(o) for o in (white,iris,pupil)]
 ico=iris.matrix_world.translation;pco=pupil.matrix_world.translation
 hitdist=lambda tree,x,z:tree.ray_cast(Vector((x,-.035,z)),Vector((0,1,0)),.04)[3]
 da,db,dc=[hitdist(t,pco.x,pco.z) for t in (a,b,c)];assert 0<dc<db<da
 sx=.82 if k=='L' else 1
 rad=.014*sx
 # Cardinal points inside the iris rim remain inside the projected sclera across the demo movement.
 for dx,dz in [(0,0),(-rad*.94,0),(rad*.94,0),(0,.016),(0,-.016)]:
  assert hitdist(a,ico.x+dx,ico.z+dz) is not None and hitdist(b,ico.x+dx,ico.z+dz) is not None
for k in ('L','R'):check(k)
for o in oo:
 before={q.name:q.matrix_world.translation.copy() for q in oo}
 o.location.x+=.001;bpy.context.view_layer.update()
 assert abs((o.matrix_world.translation-before[o.name]).x-.001)<1e-7
 assert all((q.matrix_world.translation-before[q.name]).length<1e-7 for q in oo if q!=o)
 o.location.x-=.001;bpy.context.view_layer.update()
for k in ('L','R'):
 z=bpy.data.objects['GAZE_SHIFT_'+k];z.location.x+=.0035;z.location.z+=.0025
 bpy.context.view_layer.update();check(k)
 assert (bpy.data.objects['SCLERA_'+k].matrix_world.translation-neutral['SCLERA_'+k]).length<1e-7
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
x=obj();gp,gn,gb=mesh(x);e=max(min((z-w).length for w in p) for z in gp)
assert gn==n and e<1e-6 and sum(o.type=='MESH' for o in bpy.context.scene.objects)==6
assert max((o.matrix_world.translation-neutral[o.name]).length for o in x)<1e-6
for k in ('L','R'):check(k)
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,closed_independent_meshes=6,independent_translation_checks=6,gaze_example_shift_mm=[3.5,0,2.5],iris_coverage_ray_count_per_pose=10,center_depth_order=['pupil','iris','sclera'],glb_geometry_error_m=e,glb_external_uris=False,unity_tested=False),open('verification.json','w'),indent=2)
