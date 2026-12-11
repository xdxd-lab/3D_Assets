import bpy,bmesh,json,struct,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='apprentice-scarf-collar'
def geom(o):
 m=o.data;m.calc_loop_triangles();p=[o.matrix_world@v.co for v in m.vertices]
 return p,len(m.loop_triangles),[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
o=bpy.data.objects['CHENG_SCARF_COLLAR'];m=o.data;p,n,bb=geom(o)
assert n<=600 and list(o.location)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
bm=bmesh.new();bm.from_mesh(m);assert all(e.is_manifold and e.is_contiguous for e in bm.edges);vol=bm.calc_volume(signed=True);assert vol>0;bm.free()
tree=BVHTree.FromPolygons(p,[q.vertices[:] for q in m.polygons])
for x,y in [(0,0),(.028,0),(-.028,0),(0,.026),(0,-.026)]:
 assert tree.ray_cast(Vector((x,y,-.06)),Vector((0,0,1)),.13)[0] is None
r={}
for name,d in [('left',(-1,0,0)),('right',(1,0,0)),('front',(0,-1,0)),('rear',(0,1,0))]:
 h,nn,i,dist=tree.ray_cast(Vector((0,0,0)),Vector(d),.10)
 assert h is not None and .031<dist<.057;r[name]=dist
F=[v.z for v in p if abs(v.x)<1e-6 and v.y<-.03];B=[v.z for v in p if abs(v.x)<1e-6 and v.y>.03]
vf=max(F)-min(F);vb=max(B)-min(B);assert vf/vb>2.4
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
obs=[q for q in bpy.context.scene.objects if q.type=='MESH'];assert len(obs)==1 and len(obs[0].data.materials)==3
gp,gn,gb=geom(obs[0]);e=max(min((x-y).length for y in p) for x in gp)
assert n==gn and e<1e-6 and list(obs[0].matrix_world.translation)==[0,0,0]
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,front_depth_m=vf,rear_depth_m=vb,depth_ratio=vf/vb,opening_z0_axis_rays_m=r,aperture_clear_vertical_rays=5,closed_positive_volume_m3=vol,glb_geometry_error_m=e,glb_external_uris=False,unity_tested=False),open('verification.json','w'),indent=2)
