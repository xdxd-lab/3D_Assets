import bpy,bmesh,json,math,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='lake-seal-flipper'
def geom(o):
 m=o.data;m.calc_loop_triangles()
 p=[o.matrix_world@v.co for v in m.vertices]
 bb=[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
 return p,len(m.loop_triangles),bb
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
o=bpy.data.objects['SEAL_FOREFLIPPER_R'];m=o.data
assert list(o.matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
bm=bmesh.new();bm.from_mesh(m);assert all(e.is_manifold and e.is_contiguous for e in bm.edges);vol=bm.calc_volume(signed=True);assert vol>0;bm.free()
p,n,bb=geom(o);assert n<=1000
s=m.polygons[0];assert s.normal.x<-.999 and all(p[i].x==0 for i in s.vertices) and len(s.vertices)==24
byarea=s.area
tree=BVHTree.FromPolygons(p,[poly.vertices[:] for poly in m.polygons])
err=[]
for j in range(-3,4):
 for i in range(-4,5):
  y=i*.0075;z=j*.005
  if (y/.035)**2+(z/.020)**2>1:continue
  hit,no,idx,dist=tree.ray_cast(Vector((-.01,y,z)),Vector((1,0,0)),.04)
  assert hit is not None and no.x<-.999 and idx==0
  err.append(abs(hit.x))
assert len(err)>=45 and max(err)<1e-7
def breadth(k):
 return max(v.y for v in p[k*24:(k+1)*24])-min(v.y for v in p[k*24:(k+1)*24])
widths=[breadth(i) for i in range(8,16)];assert all(a>b for a,b in zip(widths,widths[1:]))
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON'
assert all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
obs=[m for m in bpy.context.scene.objects if m.type=='MESH'];assert len(obs)==1 and len(obs[0].data.materials)==3
gp,gn,gb=geom(obs[0]);ge=max(min((v-w).length for w in p) for v in gp)
assert gn==n and ge<1e-6 and list(obs[0].matrix_world.translation)==[0,0,0]
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,short_root_m=.018,shoulder_plane_axis='X',shoulder_plane_m=0,shoulder_area_m2=byarea,shoulder_ray_count=len(err),shoulder_max_residual_m=max(err),tip_section_widths_m=widths,closed_blend_positive_volume_m3=vol,glb_geometry_error_m=ge,glb_external_uris=False,engine_tested=False),open('verification.json','w'),indent=2)
