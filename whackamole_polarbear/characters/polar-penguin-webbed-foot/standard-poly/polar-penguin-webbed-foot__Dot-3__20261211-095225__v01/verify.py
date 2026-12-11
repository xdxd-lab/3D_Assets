import bpy,bmesh,math,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='polar-penguin-webbed-foot'
def shape(o):
 m=o.data;m.calc_loop_triangles()
 pts=[o.matrix_world@v.co for v in m.vertices]
 bounds=[[min(v[i] for v in pts) for i in range(3)],[max(v[i] for v in pts) for i in range(3)]]
 return pts,bounds,len(m.loop_triangles)
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
o=bpy.data.objects['PENGUIN_WEBBED_FOOT'];m=o.data
pts,bb,n=shape(o)
assert n<=1000 and list(o.matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
bm=bmesh.new();bm.from_mesh(m);assert all(e.is_manifold and e.is_contiguous for e in bm.edges);volume=bm.calc_volume(signed=True);assert volume>0;bm.free()
assert min(v.z for v in pts)==0 and sum(v.z==0 for v in pts)==225
flat=sum(p.area for p in m.polygons if all(m.vertices[i].co.z==0 for i in p.vertices))
assert flat>.02
bvh=BVHTree.FromPolygons(pts,[p.vertices[:] for p in m.polygons])
dz=[]
for j in range(1,8):
 for i in range(1,24):
  p=pts[25*j+i];loc,no,idx,dist=bvh.ray_cast(Vector((p.x,p.y,-.01)),Vector((0,0,1)),.04)
  assert loc is not None and no.z<-.99;dz.append(abs(loc.z))
assert max(dz)<1e-7
row=[v for v in pts[7*25:8*25]]
val=[row[8].z,row[16].z];toes=[row[4].z,row[12].z,row[20].z]
depth=min(min(toes[0:2])-val[0],min(toes[1:3])-val[1]);assert depth>.009
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));data=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON'
assert all('uri' not in q for q in data.get('buffers',[])+data.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
obs=[q for q in bpy.context.scene.objects if q.type=='MESH'];assert len(obs)==1
gp,gb,gn=shape(obs[0]);err=max(min((p-q).length for q in pts) for p in gp)
assert n==gn and err<1e-6 and len(obs[0].data.materials)==3 and list(obs[0].matrix_world.translation)==[0,0,0]
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,flat_sole_m2=flat,sole_ray_samples=len(dz),sole_max_z_error_m=max(dz),web_min_relief_m=depth,toe_peak_sample_m=toes,web_valley_sample_m=val,closed_blend_positive_volume_m3=volume,glb_geometry_error_m=err,glb_external_uris=False,engine_tested=False),open('verification.json','w'),indent=2)
