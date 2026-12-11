import bpy,bmesh,math,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
f='apprentice-robe-hem'
def ob():
 return [bpy.data.objects[n] for n in ('ROBE_HEM_ARC','ROBE_HEM_STAR_EMBROIDERY')]
def geom(obs):
 p=[];n=0
 for o in obs:
  o.data.calc_loop_triangles();n+=len(o.data.loop_triangles);p.extend(o.matrix_world@v.co for v in o.data.vertices)
 return p,n,[[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
def bv(o):
 return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[f.vertices[:] for f in o.data.polygons])
bpy.ops.wm.open_mainfile(filepath=f+'.blend');o,s=ob();p,n,bb=geom([o,s])
assert n<=1000 and list(o.matrix_world.translation)==[0,0,0] and s.parent==o
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
components=[]
for obj in (o,s):
 bm=bmesh.new();bm.from_mesh(obj.data)
 assert all(e.is_manifold and e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0
 unseen=set(bm.verts);ct=0
 while unseen:
  stack=[unseen.pop()];ct+=1
  while stack:
   for ed in stack.pop().link_edges:
    for v in ed.verts:
     if v in unseen:unseen.remove(v);stack.append(v)
 components.append(ct);bm.free()
assert components==[1,7]
R=.220;T=math.radians(64)
trim=bv(o);star=bv(s);rays=[]
for i in range(41):
 t=math.radians(-60+i*3);d=Vector((math.sin(t),-math.cos(t),0));z=.046*(t/T)**2+.020
 h,no,idx,dist=trim.ray_cast(Vector((0,R,z)),d,.27);assert h is not None and no.dot(d)<-.98
 rays.append(abs(dist-R))
assert max(rays)<.00016
for i in range(7):
 t=math.radians((i-3)*17.6);d=Vector((math.sin(t),-math.cos(t),0));origin=Vector((0,R,.046*(t/T)**2+.0196))+.25*d
 h1,no,ix,d1=trim.ray_cast(origin,-d,.06);h2,no,ix,d2=star.ray_cast(origin,-d,.06)
 assert h1 is not None and h2 is not None and d2<d1
with open(f+'.glb','rb') as fd:
 magic,v,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and v==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
x,y=ob();gp,gn,gb=geom([x,y]);ge=max(min((v-w).length for w in p) for v in gp)
assert gn==n and ge<1e-6 and sum(z.type=='MESH' for z in bpy.context.scene.objects)==2 and y.parent==x
json.dump(dict(triangles=n,bounds_m=bb,glb_bounds_m=gb,mate_radius_m=R,arc_degrees=128,inner_mate_ray_count=len(rays),max_mate_error_m=max(rays),independent_star_islands=7,visible_star_center_rays=7,glb_geometry_error_m=ge,glb_external_uris=False,unity_tested=False),open('verification.json','w'),indent=2)
