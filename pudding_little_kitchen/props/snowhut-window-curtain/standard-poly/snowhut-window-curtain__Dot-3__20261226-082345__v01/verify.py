import bpy,math,os,json,struct
from collections import Counter
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def mesh(o,cloth):
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@p.co for p in m.vertices];t=[tuple(f.vertices) for f in m.loop_triangles];e.to_mesh_clear()
 assert all(math.isfinite(a) for p in v for a in p);assert all((v[b]-v[a]).cross(v[c]-v[a]).length>1e-12 for a,b,c in t),o.name
 def key(p):return tuple(round(a,6) for a in p)
 edges=Counter(tuple(sorted((key(v[a]),key(v[b])))) for f in t for a,b in zip(f,f[1:]+f[:1]))
 assert all(n in (1,2) if cloth else n==2 for n in edges.values()),o.name
 if cloth:assert sum(n==1 for n in edges.values())==46,(o.name,Counter(edges.values()))
 return v,t
def bounds(P):return [[min(p[i] for p in P),max(p[i] for p in P)] for i in range(3)]
f=open('snowhut-window-curtain.glb','rb');f.read(12);n,t=struct.unpack('<II',f.read(8));j=json.loads(f.read(n));a=j['animations'];assert len(a)==1 and len(a[0]['channels'])==8;assert Counter(c['target']['path'] for c in a[0]['channels'])=={'weights':2,'translation':6}
m=next(m for m in j['materials'] if m['name'].startswith('Aurora'));assert m['doubleSided']
R={'clip':a[0]['name'],'morph_channels':2,'slide_channels':6,'doubleSided_cloth':True}
for kind in ('blend','glb'):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 if kind=='blend':bpy.ops.wm.open_mainfile(filepath=os.path.abspath('snowhut-window-curtain.blend'))
 else:bpy.ops.import_scene.gltf(filepath=os.path.abspath('snowhut-window-curtain.glb'))
 s=bpy.context.scene;obs=[o for o in s.objects if o.type=='MESH'];root=bpy.data.objects.get('Curtain_Origin');assert root and len(obs)==9 and all(o.parent==root for o in obs);assert all(not o.name.startswith('QA') for o in obs)
 L,Rt=[bpy.data.objects['Aurora cloth '+side] for side in ('L','R')]
 for o in (L,Rt):
  assert o.data.shape_keys and len(o.data.shape_keys.key_blocks)==2
  c=o.data.color_attributes.active_color;assert c and len(c.data)>0
  assert max(d.color[1] for d in c.data)-min(d.color[1] for d in c.data)>.4
 start=round(min(a.frame_range[0] for a in bpy.data.actions));end=round(max(a.frame_range[1] for a in bpy.data.actions));assert end-start==48
 rows=[]
 for fr in range(start,end+1):
  s.frame_set(fr);bpy.context.view_layer.update();factor=1-abs(fr-start-24)/24
  P=[];tri=0;verts=0;mats=set();cloth={}
  for o in obs:
   iscloth=o.name.startswith('Aurora cloth');v,t=mesh(o,iscloth);P+=v;tri+=len(t);verts+=len(v);mats.update(m.name for m in o.data.materials if m)
   if iscloth:cloth[o.name[-1]]=v
  assert tri<=900 and len(mats)==2
  b=bounds(P);assert max(abs(x-y) for x,y in zip(b[0],[-.3,.3]))<1e-5 and max(abs(x-y) for x,y in zip(b[2],[0,.9]))<1e-5,(kind,b)
  left,right=cloth['L'],cloth['R'];gap=min(q.x for q in right)-max(q.x for q in left);assert abs(gap-.3*factor)<1e-5,(fr,gap,factor)
  maxerr=0
  for side,S in [('L',-1),('R',1)]:
   for u in (.125,.5,.875):
    o=bpy.data.objects['Hanger '+side+' '+str(u)];p=o.matrix_world.translation
    expected=Vector((S*(.3-(.30-.15*factor)*u),.025,.88));assert (p-expected).length<1e-5,(fr,o.name,p,expected)
    # Actual top edge vertex meets ring bottom band, between 0.860 and 0.868.
    target=Vector((p.x,p.y,.864));err=min((q-target).length for q in cloth[side]);assert err<1e-5
    maxerr=max(maxerr,err)
  rows.append({'frame':fr,'x_gap_m':gap,'hanger_to_cloth_top_error_m':maxerr,'rod_clearance_theoretical_m':.012*math.cos(math.pi/8)-.008,'bounds':b})
 R[kind]={'triangles':tri,'vertices':verts,'materials':len(mats),'mesh_count':len(obs),'poses':rows}
json.dump(R,open('readback.json','w'),indent=2);print('VERIFY_OK',[(k,v['triangles'],v['vertices'],max(r['x_gap_m'] for r in v['poses']),max(r['hanger_to_cloth_top_error_m'] for r in v['poses'])) for k,v in R.items() if isinstance(v,dict)])
