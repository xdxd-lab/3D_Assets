import bpy,bmesh,math,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='apprentice-hat-shell'
def geo(obs):
 pts=[];n=0
 for o in obs:
  m=o.data;m.calc_loop_triangles();n+=len(m.loop_triangles);pts.extend(o.matrix_world@v.co for v in m.vertices)
 return pts,n,[[min(v[i] for v in pts) for i in range(3)],[max(v[i] for v in pts) for i in range(3)]]
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
A=bpy.data.collections['ASSET | Cheng apprentice hat shell'];obs=[o for o in A.objects if o.type=='MESH']
o=bpy.data.objects['CHENG_HAT_SHELL'];r=bpy.data.objects['CHENG_HAT_SOCKET_RING'];e=o.parent
assert len(obs)==2 and r.parent==e and list(e.matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
vol={}
for q in obs:
 bm=bmesh.new();bm.from_mesh(q.data)
 assert all(i.is_manifold and i.is_contiguous for i in bm.edges) and bm.calc_volume(signed=True)>0
 vol[q.name]=bm.calc_volume(signed=True);bm.free()
p,n,bb=geo(obs);assert n<=1000
vs=[q.co for q in r.data.vertices];pol=[f.vertices[:] for f in r.data.polygons]
tree=BVHTree.FromPolygons(vs,pol)
inners=[v for v in vs if abs((v.x/.086)**2+(v.y/.075)**2-1)<1e-6]
assert len(inners)==40
hits=[]
for j in range(20):
 t=2*math.pi*j/20;dir=Vector((.086*math.cos(t),.075*math.sin(t),0));target=dir.copy();target.z=.009
 pos,no,ix,dist=tree.ray_cast(Vector((0,0,.009)),dir.normalized(),.10)
 assert pos is not None
 hits.append((pos-target).length)
assert max(hits)<1e-6
for x,y in [(0,0),(.05,0),(-.05,0),(0,.05),(0,-.05)]:
 assert tree.ray_cast(Vector((x,y,-.02)),Vector((0,0,1)),.06)[0] is None
shell=BVHTree.FromPolygons([v.co for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
h=shell.ray_cast(Vector((0,0,-.015)),Vector((0,0,1)),.33)[0];assert h is not None and h.z>.12
tip=o.data.vertices[400].co.copy();assert tip.x<-.12 and tip.z>.22 and bb[1][2]-tip.z>.01
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
o2=[q for q in bpy.context.scene.objects if q.type=='MESH'];g,gn,gb=geo(o2)
err=max(min((x-y).length for y in p) for x in g)
assert len(o2)==2 and gn==n and err<1e-6 and sorted(len(x.data.materials) for x in o2)==[1,3]
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,closed_parts_volume_m3=vol,ring_inner_diameter_mm=[172,150],ring_height_mm=18,ring_radial_ray_count=len(hits),ring_max_residual_m=max(hits),open_aperture_vertical_rays=5,center_cavity_depth_m=h.z,bent_tip_xyz_m=list(tip),glb_geometry_error_m=err,glb_external_uris=False,unity_tested=False),open('verification.json','w'),indent=2)
