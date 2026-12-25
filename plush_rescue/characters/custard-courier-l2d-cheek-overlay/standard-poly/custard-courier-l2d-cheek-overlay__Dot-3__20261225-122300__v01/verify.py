import bpy,math,os,json,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();vs=[e.matrix_world@v.co for v in m.vertices];ts=[tuple(t.vertices) for t in m.loop_triangles];e.to_mesh_clear();assert all(math.isfinite(c) for v in vs for c in v);assert all((vs[b]-vs[a]).cross(vs[c]-vs[a]).length>1e-12 for a,b,c in ts);return vs,ts
def tree(o):
 v,t=mesh(o);return BVHTree.FromPolygons(v,t,all_triangles=True)
def vertalpha(o):
 m=o.data;c=m.color_attributes.active_color
 assert c is not None
 if c.domain=='POINT':return [v.color[3] for v in c.data]
 r=[None]*len(m.vertices)
 for l,v in zip(m.loops,c.data):
  if r[l.vertex_index] is not None:assert abs(r[l.vertex_index]-v.color[3])<1e-5
  r[l.vertex_index]=v.color[3]
 return r
R={}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':
  bpy.ops.wm.open_mainfile(filepath=os.path.abspath('custard-courier-cheeks.blend'));obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 else:obs=imp('custard-courier-cheeks.glb')
 assert len(obs)==2;assert obs[0].data.materials[0]!=obs[1].data.materials[0]
 h=imp('custard-courier-head.glb')[0];H=tree(h);headmat=h.data.materials[0];headalpha=headmat.node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value
 eyes=imp('custard-courier-eye-l.glb')+imp('custard-courier-eye-r.glb')
 mu=imp('custard-courier-muzzle.glb')
 ex=max(abs(v.x) for o in mu for v in mesh(o)[0]);eye_min=min(v.z for o in eyes for v in mesh(o)[0])
 rows={}
 for o in obs:
  vs,ts=mesh(o);assert len(ts)==140;assert len(o.data.materials)==1
  ca=vertalpha(o);assert len(ca)==len(vs)
  cx=o.location.x;cz=.740
  for v,a in zip(vs,ca):
   rad=math.sqrt(((v.x-cx)/.034)**2+((v.z-cz)/.0165)**2)
   exp=min([(0,.58),(.30,.53),(.63,.24),(1.,0.)],key=lambda t:abs(t[0]-rad))[1]
   assert abs(a-exp)<.006,(rad,a,exp)
  xmin=min(abs(v.x) for v in vs);zmax=max(v.z for v in vs)
  assert xmin>ex+.01 and zmax<eye_min-.004,(xmin,ex,zmax,eye_min)
  count=0;minc=99;maxc=-99
  for a,b,c in ts:
   for x in range(9):
    for y in range(9-x):
     p=(vs[a]*(8-x-y)+vs[b]*x+vs[c]*y)/8
     q,*_=H.ray_cast(Vector((p.x,1,p.z)),Vector((0,-1,0)));assert q is not None
     minc=min(minc,p.y-q.y);maxc=max(maxc,p.y-q.y);count+=1
  assert minc>.0005,(o.name,minc)
  # independent color layer write; ensure head geometry and material not altered, then restore.
  before=[v.co.copy() for v in h.data.vertices];other=next(x for x in obs if x!=o)
  other_alpha=vertalpha(other)
  attr=o.data.color_attributes.active_color;old=[list(v.color) for v in attr.data]
  for v in attr.data:v.color=(*v.color[:3],0)
  assert max(vertalpha(o))==0 and vertalpha(other)==other_alpha
  assert headmat.node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value==headalpha and all((v.co-p).length==0 for v,p in zip(h.data.vertices,before))
  for v,c in zip(attr.data,old):v.color=c
  rows[o.name]={'triangles':len(ts),'vertex_count':len(vs),'alpha_min':min(ca),'alpha_max':max(ca),'pivot':list(o.location),'dimensions':[max(v[d] for v in vs)-min(v[d] for v in vs) for d in range(3)],'samples':count,'clearance':[minc,maxc],'muzzle_gap':xmin-ex,'eye_gap':eye_min-zmax}
 R[kind]=rows
buf=open('custard-courier-cheeks.glb','rb').read();length=struct.unpack_from('<I',buf,12)[0];d=json.loads(buf[20:20+length])
assert len(d['materials'])==2 and all(m['alphaMode']=='BLEND' for m in d['materials'])
assert all('COLOR_0' in p['attributes'] and d['accessors'][p['attributes']['COLOR_0']]['type']=='VEC4' for m in d['meshes'] for p in m['primitives'])
R['glb_alpha_mode']='BLEND with RGBA COLOR_0 on both materials'
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',R)
