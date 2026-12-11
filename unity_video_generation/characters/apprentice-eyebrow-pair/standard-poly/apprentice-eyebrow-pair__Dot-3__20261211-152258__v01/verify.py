import bpy,bmesh,json,math,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='apprentice-eyebrow-pair'
def obj():return [bpy.data.objects['CHENG_BROW_L'],bpy.data.objects['CHENG_BROW_R']]
def geo(obs):
 p=[];n=0
 for o in obs:
  o.data.calc_loop_triangles();n+=len(o.data.loop_triangles);p.extend(o.matrix_world@v.co for v in o.data.vertices)
 return p,n,[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
bpy.ops.wm.open_mainfile(filepath=f+'.blend');a,b=obj();p,n,bbox=geo([a,b]);assert n<=1000 and a.parent==b.parent and a.parent.name=='BROW_PAIR_ORIGIN'
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
err=[];arch=[]
for o,l,asc,sgn in [(a,.033,.00385,-1),(b,.039,.00415,1)]:
 bm=bmesh.new();bm.from_mesh(o.data)
 assert all(e.is_manifold and e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
 v=[x.co for x in o.data.vertices];tree=BVHTree.FromPolygons(v,[q.vertices[:] for q in o.data.polygons])
 for i in range(11):
  t=.24+i*.05;x=sgn*l*(t-.5);z=asc*math.sin(math.pi*t)-.0011*t
  for dz in (-.00055,0,.00055):
   h,no,j,d=tree.ray_cast(Vector((x,.01,z+dz)),Vector((0,-1,0)),.015)
   assert h is not None and no.y>.99 and o.data.polygons[j].material_index==1
   err.append(abs(h.y))
 arch.append(max(x.z for x in v));assert .004<arch[-1]<.008
assert max(err)<1e-7
poses=[o.matrix_world.translation.copy() for o in (a,b)]
def gap():
 return min((b.matrix_world@v.co).x for v in b.data.vertices)-max((a.matrix_world@v.co).x for v in a.data.vertices)
oldgap=gap()
a.location.x-=.008;b.location.x+=.008;bpy.context.view_layer.update()
newgap=gap();assert abs(newgap-oldgap-.016)<1e-7
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
x,y=obj();gp,gn,gb=geo([x,y]);ge=max(min((v-w).length for w in p) for v in gp)
assert gn==n and ge<1e-6 and sum(z.type=='MESH' for z in bpy.context.scene.objects)==2
assert max((o.matrix_world.translation-v).length for o,v in zip((x,y),poses))<1e-6
json.dump(dict(triangles=n,bounds_m=bbox,glb_bounds_m=gb,neutral_mount_spacing_m=poses[1].x-poses[0].x,neutral_gap_m=oldgap,wide_example_gap_m=newgap,arched_top_heights_from_pivot_m=arch,back_plane='Y=0',back_rays=len(err),back_max_residual_m=max(err),glb_geometry_error_m=ge,glb_external_uris=False,unity_tested=False),open('verification.json','w'),indent=2)
