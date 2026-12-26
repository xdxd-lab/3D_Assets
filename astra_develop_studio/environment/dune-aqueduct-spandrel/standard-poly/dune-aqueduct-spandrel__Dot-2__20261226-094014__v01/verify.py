import bpy,pathlib,math,json
P=pathlib.Path(__file__).parent;O=P if (P/'metadata.md').exists() else P/'delivery'
arc=sorted((2*math.cos(math.pi*i/14),1.25*math.sin(math.pi*i/14)) for i in range(15))
def clip(poly,b,keepGreater):
 if not poly:return []
 out=[]
 for i,p in enumerate(poly):
  q=poly[(i+1)%len(poly)];ip=(p[0]>=b-1e-7) if keepGreater else (p[0]<=b+1e-7);iq=(q[0]>=b-1e-7) if keepGreater else (q[0]<=b+1e-7)
  if ip:out.append(p)
  if ip!=iq and abs(q[0]-p[0])>1e-12:
   t=(b-p[0])/(q[0]-p[0]);out.append((b,p[1]+t*(q[1]-p[1])))
 return out
def inspect(objs,label,isclear=False):
 vs=[];tris=0;materials=set();invalid=[];errs=[];tests=0;support=[0,0];min_margin=99999
 for ob in objs:
  m=ob.data;m.calc_loop_triangles()
  for v in m.vertices:
   p=ob.matrix_world@v.co;vs.append(tuple(p));assert all(math.isfinite(k) for k in p)
  assert all(slot.material is not None for slot in ob.material_slots),ob.name
  materials.update(slot.material.name for slot in ob.material_slots)
  for t in m.loop_triangles:
   a,b,c=[ob.matrix_world@m.vertices[i].co for i in t.vertices];area=(b-a).cross(c-a).length/2
   if area<1e-10:invalid.append(ob.name)
   if not isclear:
    if all(abs(p.z)<1e-5 for p in (a,b,c)):
     if min(p.x for p in (a,b,c))>=2-1e-5:support[1]+=area
     if max(p.x for p in (a,b,c))<=-2+1e-5:support[0]+=area
    for (x0,z0),(x1,z1) in zip(arc,arc[1:]):
     q=clip(clip([(p.x,p.z) for p in (a,b,c)],x0,True),x1,False)
     for x,z in q:
      h=z0+(z1-z0)*(x-x0)/(x1-x0);tests+=1;min_margin=min(min_margin,z-h)
      if z<h-1e-5:errs.append((ob.name,x,z,h))
   tris+=1
 assert not invalid and not errs,(invalid,errs[:5])
 mn=[min(v[i] for v in vs) for i in range(3)];mx=[max(v[i] for v in vs) for i in range(3)]
 ex=[[-2,-.45,-4],[2,.45,1.25]] if isclear else [[-2.45,-.45,0],[2.45,.45,1.98]]
 assert all(abs(x-y)<1e-5 for u,v in zip([mn,mx],ex) for x,y in zip(u,v)),(mn,mx)
 if not isclear:assert all(abs(a-.405)<1e-5 for a in support),support
 return dict(label=label,meshes=len(objs),triangles=tris,vertices=len(vs),materials=sorted(materials),bounds_m=[mn,mx],invalid_triangles=len(invalid),clearance_violations=len(errs),triangle_piecewise_profile_checks=tests,min_profile_margin_m=None if isclear else min_margin,column_cap_flat_contact_area_m2=None if isclear else support)
bpy.ops.wm.open_mainfile(filepath=str(O/'dune-aqueduct-spandrel.blend'))
a=inspect(list(bpy.data.collections['VISUAL_SPANDREL'].objects),'blend_visual');b=inspect(list(bpy.data.collections['COLLISION_SEPARATE_CONVEX_SECTIONS'].objects),'blend_collision');c=inspect(list(bpy.data.collections['PASSAGE_CLEARANCE_NOT_COLLISION'].objects),'blend_positive_clearance',True);out=[a,b,c]
for file,label,expected,n,cl in [('dune-aqueduct-spandrel.glb','glb_visual',a,1,False),('dune-aqueduct-spandrel-collision.glb','glb_collision',b,16,False),('dune-aqueduct-spandrel-clearance.glb','glb_positive_clearance',c,1,True)]:
 bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/file));obs=list(bpy.context.scene.objects)
 assert all(o.type=='MESH' for o in obs)
 got=inspect(obs,label,cl);out.append(got)
 assert got['meshes']==n and got['triangles']==expected['triangles'] and len(got['materials'])==len(expected['materials'])
assert a['triangles']<=1400
(O/'numeric-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));print('VERIFY_OK')
