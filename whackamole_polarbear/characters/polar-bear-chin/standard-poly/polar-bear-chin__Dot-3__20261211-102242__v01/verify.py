import bpy,bmesh, math,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='polar-bear-chin'
def shape(o):
 m=o.data;m.calc_loop_triangles()
 p=[o.matrix_world@v.co for v in m.vertices]
 b=[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
 return p,b,len(m.loop_triangles)
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
o=bpy.data.objects['POLAR_BEAR_CHIN'];m=o.data
p,b,n=shape(o)
assert n<=1000 and list(o.matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
bm=bmesh.new();bm.from_mesh(m);assert all(e.is_manifold and e.is_contiguous for e in bm.edges);vol=bm.calc_volume(signed=True);assert vol>0;bm.free()
tree=BVHTree.FromPolygons(p,[f.vertices[:] for f in m.polygons])
R=.180
err=[]
for j in range(-3,4):
 for i in range(-5,6):
  x=i*.009;z=j*.008
  if (x/.05)**2+(z/.03)**2>1:continue
  surface=R-math.sqrt(R*R-x*x-z*z)
  loc,no,ix,dist=tree.ray_cast(Vector((x,.06,z)),Vector((0,-1,0)),.11)
  assert loc is not None and no.y>.8 and m.polygons[ix].material_index==2
  err.append(abs(loc.y-surface))
assert len(err)>=35 and max(err)<=.001
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));data=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON'
assert all('uri' not in q for q in data.get('buffers',[])+data.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
mesh=[q for q in bpy.context.scene.objects if q.type=='MESH'];assert len(mesh)==1
gp,gb,gn=shape(mesh[0]);ge=max(min((v-w).length for w in p) for v in gp)
assert n==gn and ge<1e-6 and len(mesh[0].data.materials)==3 and list(mesh[0].matrix_world.translation)==[0,0,0]
json.dump(dict(triangles=n,bounds_m=b,glb_bounds_m=gb,seat_radius_m=R,seat_samples=len(err),seat_max_error_m=max(err),closed_blend_positive_volume_m3=vol,glb_geometry_error_m=ge,glb_external_uris=False,engine_tested=False),open('verification.json','w'),indent=2)
