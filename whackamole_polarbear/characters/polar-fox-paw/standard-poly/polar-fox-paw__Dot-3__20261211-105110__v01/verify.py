import bpy,bmesh,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='polar-fox-paw'
def geom(obs):
 allp=[];pol=[];labels=[];n=0
 for o in obs:
  m=o.data;m.calc_loop_triangles();shift=len(allp)
  allp.extend(o.matrix_world@p.co for p in m.vertices)
  pol.extend(tuple(i+shift for i in p.vertices) for p in m.polygons)
  labels.extend([o.name]*len(m.polygons));n+=len(m.loop_triangles)
 bounds=[[min(p[i] for p in allp) for i in range(3)],[max(p[i] for p in allp) for i in range(3)]]
 return allp,pol,labels,n,bounds
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
A=bpy.data.collections['ASSET | arctic fox winter forepaw'];obs=[o for o in A.objects if o.type=='MESH'];assert len(obs)==8
assert list(bpy.data.objects['PAW_ORIGIN | ankle over ground'].matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
for o in obs:
 bm=bmesh.new();bm.from_mesh(o.data)
 assert all(e.is_manifold and e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0
 bm.free()
p,pol,labels,n,bb=geom(obs)
assert n<=1000 and bb[0][2]>=-.0001
tree=BVHTree.FromPolygons(p,pol)
def hit(pos,d):
 hit,no,idx,dist=tree.ray_cast(Vector(pos),Vector(d),.30)
 assert hit is not None
 return labels[idx]
toes=[]
for x in [-.038,-.014,.013,.038]:
 toes.append(hit((x,-.18,.025),(0,1,0)))
assert len(set(toes))==4 and all(t.startswith('Toe') for t in toes)
tufts=[]
for x,y in [(-.024,.005),(0,.014),(.024,.008)]:
 tufts.append(hit((x,y,-.04),(0,0,1)))
assert len(set(tufts))==3 and all(t.startswith('Fur tuft') for t in tufts)
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON'
assert all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(obs)==8
gp,pol2,lb,gn,gb=geom(obs);err=max(min((v-w).length for w in p) for v in gp)
assert gn==n and err<1e-6 and all(abs(gb[a][i]-bb[a][i])<1e-6 for a in range(2) for i in range(3))
json.dump(dict(triangles=n,editable_closed_components=8,bounds_m=bb,glb_bounds_m=gb,front_toe_ray_hits=toes,underside_tuft_ray_hits=tufts,glb_geometry_error_m=err,glb_external_uris=False,engine_tested=False),open('verification.json','w'),indent=2)
