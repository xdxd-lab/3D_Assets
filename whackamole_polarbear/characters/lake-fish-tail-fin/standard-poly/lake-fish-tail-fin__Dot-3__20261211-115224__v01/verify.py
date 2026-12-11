import bpy,bmesh,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='lake-fish-tail-fin'
def geom(o):
 m=o.data;m.calc_loop_triangles()
 p=[o.matrix_world@v.co for v in m.vertices]
 bb=[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
 return p,len(m.loop_triangles),bb
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
o=bpy.data.objects['LAKE_FISH_CAUDAL_FAN'];m=o.data
assert list(o.matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
bm=bmesh.new();bm.from_mesh(m);assert all(e.is_manifold and e.is_contiguous for e in bm.edges);vol=bm.calc_volume(signed=True);assert vol>0;bm.free()
p,n,bb=geom(o);assert n<=1000
root=[v for v in p if abs(v.y)<1e-9]
assert len(root)==50
w=max(v.x for v in root)-min(v.x for v in root);ratio=(bb[1][0]-bb[0][0])/w;assert ratio>4.9
b=BVHTree.FromPolygons(p,[x.vertices[:] for x in m.polygons])
err=[]
for i in range(-7,8):
 for j in range(-2,3):
  x=i*.002;z=j*.0025
  pos,no,q,d=b.ray_cast(Vector((x,-.02,z)),Vector((0,1,0)),.03)
  assert pos is not None and no.y<-.99 and m.polygons[q].material_index==3
  err.append(abs(pos.y))
assert max(err)<1e-7
coverage=[]
for i in range(-8,9):
 x=i*.010
 hits=[z*.002 for z in range(-8,58) if b.ray_cast(Vector((x,.25,z*.002)),Vector((0,-1,0)),.26)[0] is not None]
 assert hits
 coverage.append([x,min(hits),max(hits)])
with open(f+'.glb','rb') as fd:
 magic,v,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and v==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
obs=[x for x in bpy.context.scene.objects if x.type=='MESH'];assert len(obs)==1 and len(obs[0].data.materials)==4
gp,gn,gb=geom(obs[0]);e=max(min((v-w).length for w in p) for v in gp)
assert gn==n and e<1e-6 and list(obs[0].matrix_world.translation)==[0,0,0]
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,root_width_m=w,fan_to_root_width_ratio=ratio,mount_plane='Y=0',mount_samples=len(err),mount_max_residual_m=max(err),rear_columns_m=coverage,closed_blend_positive_volume_m3=vol,glb_external_uris=False,glb_geometry_error_m=e,engine_tested=False),open('verification.json','w'),indent=2)
