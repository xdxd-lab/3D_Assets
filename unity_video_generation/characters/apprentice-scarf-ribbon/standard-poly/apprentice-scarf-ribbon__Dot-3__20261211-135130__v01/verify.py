import bpy,bmesh,json,struct
from mathutils.bvhtree import BVHTree
f='apprentice-scarf-ribbon'
def obj():
 return [bpy.data.objects['RIBBON_LONG'],bpy.data.objects['RIBBON_SHORT']]
def mesh(o):
 m=o.data;m.calc_loop_triangles()
 pt=[o.matrix_world@v.co for v in m.vertices]
 return pt,len(m.loop_triangles),BVHTree.FromPolygons(pt,[q.vertices[:] for q in m.polygons])
def bounds(p):
 return [[min(v[i] for v in p) for i in range(3)],[max(v[i] for v in p) for i in range(3)]]
bpy.ops.wm.open_mainfile(filepath=f+'.blend')
a,b=obj();pa,na,ba=mesh(a);pb,nb,bb=mesh(b);n=na+nb
assert n<=1000 and not ba.overlap(bb) and a.parent!=b.parent
assert list(bpy.data.objects['SCARF_MOUNT_ORIGIN'].matrix_world.translation)==[0,0,0]
assert not any(im.source in {'FILE','SEQUENCE','MOVIE'} and not im.packed_file for im in bpy.data.images)
for o in (a,b):
 bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold and e.is_contiguous for e in bm.edges) and bm.calc_volume(signed=True)>0;bm.free()
paths=json.load(open('ribbon-paths.json'));curl={}
for k,o in [('LONG',a),('SHORT',b)]:
 v=paths[k]['nominal_centers_m'];zmin=min(x[2] for x in v)
 curl[k]=v[-1][2]-zmin;assert curl[k]>.005 and o.parent.name=='SCARF_ATTACH_'+k
msep=min(bb.find_nearest(p)[3] for p in pa);assert msep>.008
mpos={o.parent.name:o.parent.matrix_world.translation.copy() for o in (a,b)}
with open(f+'.glb','rb') as fd:
 magic,ver,total=struct.unpack('<4sII',fd.read(12));ln,typ=struct.unpack('<I4s',fd.read(8));d=json.loads(fd.read(ln));fd.seek(0,2);assert fd.tell()==total
assert magic==b'glTF' and ver==2 and typ==b'JSON' and all('uri' not in q for q in d.get('buffers',[])+d.get('images',[]))
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f+'.glb')
x,y=obj();px,nx,_=mesh(x);py,ny,_=mesh(y)
assert nx+ny==n and sum(o.type=='MESH' for o in bpy.context.scene.objects)==2
assert [len(x.data.materials),len(y.data.materials)]==[3,3]
err=max(min((z-w).length for w in pa+pb) for z in px+py);assert err<1e-6
ep=max((bpy.data.objects[name].matrix_world.translation-pos).length for name,pos in mpos.items());assert ep<1e-6
json.dump(dict(triangles=n,bounds_m=bounds(pa+pb),glb_bounds_m=bounds(px+py),nominal_tip_rise_from_lowest_center_m=curl,closed_ribbon_meshes=2,mesh_overlap=False,min_sample_vertex_to_other_surface_m=msep,glb_mount_error_m=ep,glb_geometry_error_m=err,glb_external_uris=False,unity_tested=False),open('verification.json','w'),indent=2)
