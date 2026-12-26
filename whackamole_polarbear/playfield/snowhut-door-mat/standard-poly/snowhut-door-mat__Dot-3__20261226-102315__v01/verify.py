import bpy,math,os,json,struct
from collections import Counter
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
f=open('snowhut-door-mat.glb','rb');f.read(12);n,t=struct.unpack('<II',f.read(8));g=json.loads(f.read(n));f.close()
ma=next(m for m in g['materials'] if m['name']=='Baked aurora woven surface');assert 'normalTexture' in ma and 'baseColorTexture' in ma['pbrMetallicRoughness'];assert len(g['images'])==2 and all('bufferView'in i for i in g['images'])
assert all('TEXCOORD_0' in p['attributes'] for m in g['meshes'] for p in m['primitives'])
R={'embedded_images':len(g['images']),'basecolor_normal_maps':True}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':bpy.ops.wm.open_mainfile(filepath=os.path.abspath('snowhut-door-mat.blend'))
 else:bpy.ops.import_scene.gltf(filepath=os.path.abspath('snowhut-door-mat.glb'))
 obs=[q for q in bpy.context.scene.objects if q.type=='MESH'];assert len(obs)==1;o=obs[0];m=o.data;m.calc_loop_triangles()
 v=[o.matrix_world@p.co for p in m.vertices];t=[tuple(f.vertices) for f in m.loop_triangles];assert len(t)<=600 and len(m.materials)==2
 assert all(math.isfinite(a) for p in v for a in p);assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t)
 def key(p):return tuple(round(a,6) for a in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in edges.values())
 bounds=[[min(p[i] for p in v),max(p[i] for p in v)] for i in range(3)];assert max(abs(x-y) for x,y in zip(sum(bounds,[]),[-.375,.375,-.225,.225,0,.04]))<1e-5
 tex=[im for im in bpy.data.images if im.size[0]==1024 and im.size[1]==614];assert len(tex)==2
 if kind=='blend':assert all(im.packed_file is not None for im in tex)
 uv=m.uv_layers.active;assert uv
 # All top material triangles have nonzero planar UV area.
 toptris=[]
 for q in m.loop_triangles:
  if 'Baked aurora' not in m.materials[q.material_index].name:continue
  a,b,c=[uv.data[i].uv for i in q.loops];area=abs((b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x));assert area>1e-8
  toptris.append(area)
 assert toptris
 B=BVHTree.FromPolygons(v,t,all_triangles=True);err=[]
 for i in range(31):
  for j in range(17):
   x=-.32+.64*i/30;y=-.18+.36*j/16
   p,*_=B.ray_cast(Vector((x,y,-.1)),Vector((0,0,1)),.2);q,*_=B.ray_cast(Vector((x,y,.1)),Vector((0,0,-1)),.2)
   assert p and q and abs(p.z)<1e-6 and abs(q.z-.04)<1e-6,(x,y,p,q)
   err.append(max(abs(p.z),abs(q.z-.04)))
 R[kind]={'vertices':len(v),'triangles':len(t),'materials':len(m.materials),'bounds':bounds,'texture_size':[1024,614],'textured_triangles':len(toptris),'min_uv_double_area':min(toptris),'ground_samples':len(err),'max_height_error_m':max(err)}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',R)
