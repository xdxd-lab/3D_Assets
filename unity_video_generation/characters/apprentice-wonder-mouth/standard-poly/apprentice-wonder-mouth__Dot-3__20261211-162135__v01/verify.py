import bpy,bmesh,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='apprentice-wonder-mouth'
def obj():return [bpy.data.objects[n] for n in ('WONDER_MOUTH_CAVITY','WONDER_MOUTH_TONGUE')]
def geo(obs):
 p=[];n=0
 for o in obs:o.data.calc_loop_triangles();n+=len(o.data.loop_triangles);p.extend(o.matrix_world@v.co for v in o.data.vertices)
 return p,n,[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
def tree(o):return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
bpy.ops.wm.open_mainfile(filepath=f+'.blend');a,b=obj();p,n,bb=geo([a,b])
assert n<=1000 and b.parent==a and list(a.matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
for o in (a,b):
 bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold and e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
ba,bt=tree(a),tree(b)
ray=lambda tree,x,z,y=-.04,dy=1:tree.ray_cast(Vector((x,y,z)),Vector((0,dy,0)),.06)
F=[ray(ba,*xz) for xz in [(0,0),(.004,.005),(-.004,.005),(0,.007)]]
assert all(f[0] is not None and f[1].y<-.65 and a.data.polygons[f[2]].material_index==2 for f in F)
mouth_depth=F[0][0].y-min(v.y for v in p);assert mouth_depth>.011
a0=ray(ba,0,-.0086);b0=ray(bt,0,-.0086);assert b0[0] is not None and b0[3]<a0[3]
R=[ray(ba,x,z,.02,-1) for x,z in [(0,0),(.008,0),(-.008,0),(0,.011),(0,-.011)]]
assert all(x[0] is not None and x[1].y>.99 and abs(x[0].y)<1e-7 for x in R)
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
x,y=obj();gp,gn,gb=geo([x,y]);ge=max(min((u-v).length for v in p) for u in gp)
assert n==gn and ge<1e-6 and y.parent==x and sum(q.type=='MESH' for q in bpy.context.scene.objects)==2
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,cavity_center_depth_from_outer_rim_peak_m=mouth_depth,cavity_open_ray_hits=len(F),tongue_visible_at_center=True,back_mating_plane='Y=0',back_mating_samples=len(R),glb_geometry_error_m=ge,glb_external_uris=False,unity_tested=False),open('verification.json','w'),indent=2)
