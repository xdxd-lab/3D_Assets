import bpy,json,math,os,struct
from collections import Counter
from mathutils import Matrix,Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def mesh(o):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@p.co for p in m.vertices];t=[tuple(f.vertices) for f in m.loop_triangles];e.to_mesh_clear()
 assert all(math.isfinite(a) for p in v for a in p)
 assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t),o.name
 def key(p):return tuple(round(a,6) for a in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]));assert all(n==2 for n in edges.values()),(o.name,Counter(edges.values()))
 return v,t
def bounds(P):return [[min(p[i] for p in P),max(p[i] for p in P)] for i in range(3)]
f=open('cream-cupboard-glass.glb','rb');f.read(12);n,typ=struct.unpack('<II',f.read(8));j=json.loads(f.read(n));g=next(m for m in j['materials'] if m['name']=='Mint-tinted transparent glass');assert g['alphaMode']=='BLEND' and abs(g['pbrMetallicRoughness']['baseColorFactor'][3]-.18)<1e-6
R={'glb_alpha_mode':g['alphaMode'],'glass_alpha':g['pbrMetallicRoughness']['baseColorFactor'][3]}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':bpy.ops.wm.open_mainfile(filepath=os.path.abspath('cream-cupboard-glass.blend'))
 else:bpy.ops.import_scene.gltf(filepath=os.path.abspath('cream-cupboard-glass.glb'))
 s=bpy.context.scene;root=bpy.data.objects.get('Hinge_Z');obs=[o for o in s.objects if o.type=='MESH'];assert len(obs)==7 and root and all(o.parent==root for o in obs);assert all(not o.name.startswith('QA') for o in obs)
 start=round(min(a.frame_range[0] for a in bpy.data.actions));end=round(max(a.frame_range[1] for a in bpy.data.actions));assert end-start==48
 rows=[]
 for fr in range(start,end+1):
  s.frame_set(fr);bpy.context.view_layer.update();expected=math.pi/2*(1-abs(fr-start-24)/24)
  assert root.matrix_world.translation.length<1e-7
  u=root.matrix_world.to_3x3()@Vector((1,0,0));assert (u-Vector((math.cos(expected),math.sin(expected),0))).length<1e-4,(fr,u,expected)
  P=[];tri=0;verts=0;mats=set()
  for o in obs:
   v,t=mesh(o);P+=v;tri+=len(t);verts+=len(v);mats.update(m.name for m in o.data.materials if m)
  assert tri<=1100 and len(mats)==3,(tri,len(mats))
  local=[root.matrix_world.inverted()@q for q in P];b=bounds(local)
  for i,lim in enumerate(((0,.42),(-.05,0),(-.31,.31))):assert max(abs(x-y) for x,y in zip(b[i],lim))<1e-5,(kind,b)
  world=bounds(P);clear=world[1][0]+.055;assert clear>.00499
  rows.append({'frame':fr,'rotation_deg':math.degrees(expected),'world_bounds':world,'proxy_front_plane_clearance_m':clear})
 R[kind]={'meshes':len(obs),'triangles':tri,'vertices':verts,'materials':len(mats),'local_bounds':b,'pose_checks':rows}
json.dump(R,open('readback.json','w'),indent=2)
print('VERIFY_OK',[(k,v['triangles'],v['vertices'],min(r['proxy_front_plane_clearance_m'] for r in v['pose_checks'])) for k,v in R.items() if isinstance(v,dict)])
