import bpy,pathlib,math,json,struct
P=pathlib.Path(__file__).parent;O=P if (P/'metadata.md').exists() else P/'delivery'
def inspect(objs,label):
 vs=[];tris=0;materials=set();em=[];invalid=[]
 for ob in objs:
  m=ob.data;m.calc_loop_triangles()
  for v in m.vertices:
   p=ob.matrix_world@v.co;vs.append(tuple(p));assert all(math.isfinite(k) for k in p)
  assert all(slot.material is not None for slot in ob.material_slots),ob.name
  materials.update(slot.material.name for slot in ob.material_slots)
  for t in m.loop_triangles:
   a,b,c=[ob.matrix_world@m.vertices[i].co for i in t.vertices]
   if (b-a).cross(c-a).length<1e-10:invalid.append(ob.name)
   tris+=1
  if ob.name.startswith('EMISSIVE'):
   p=ob.material_slots[0].material.node_tree.nodes.get('Principled BSDF')
   em.append(dict(object=ob.name,strength=p.inputs['Emission Strength'].default_value,color=list(p.inputs['Emission Color'].default_value)))
 assert not invalid,invalid
 mn=[min(v[i] for v in vs) for i in range(3)];mx=[max(v[i] for v in vs) for i in range(3)]
 exp=[[-.275,0,0],[.275,.25,.9]]
 assert all(abs(x-y)<1e-5 for u,v in zip([mn,mx],exp) for x,y in zip(u,v)),(mn,mx)
 return dict(label=label,meshes=len(objs),triangles=tris,vertices=len(vs),materials=sorted(materials),bounds_m=[mn,mx],invalid_triangles=len(invalid),emissive=em)
bpy.ops.wm.open_mainfile(filepath=str(O/'starlane-lantern-niche.blend'))
a=inspect(list(bpy.data.collections['VISUAL_BODY'].objects)+list(bpy.data.collections['VISUAL_EMISSIVE'].objects),'blend_visual')
b=inspect(list(bpy.data.collections['COLLISION_PROXY'].objects),'blend_collision')
out=[a,b]
assert a['triangles']<=900 and len(a['emissive'])==1
for file,label,expected,num in [('starlane-lantern-niche.glb','glb_visual',a,2),('starlane-lantern-niche-collision.glb','glb_collision',b,1)]:
 bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/file));obs=list(bpy.context.scene.objects)
 assert all(o.type=='MESH' for o in obs),[(o.name,o.type) for o in obs]
 got=inspect(obs,label);out.append(got)
 assert got['meshes']==num and got['triangles']==expected['triangles'] and len(got['materials'])==len(expected['materials'])
 assert len(got['emissive'])==len(expected['emissive'])
 if got['emissive']:assert abs(got['emissive'][0]['strength']-2.5)<1e-5
# Independently parse GLB material extension and light references.
raw=(O/'starlane-lantern-niche.glb').read_bytes();length,tag=struct.unpack_from('<II',raw,12);j=json.loads(raw[20:20+length]);assert 'KHR_lights_punctual' not in j.get('extensionsUsed',[]);emits=[m for m in j['materials'] if max(m.get('emissiveFactor',[0]))>0];assert len(emits)==1;assert emits[0]['extensions']['KHR_materials_emissive_strength']['emissiveStrength']>1
out.append(dict(glb_emissive_material=emits[0],glb_light_count=0))
(O/'numeric-verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2));print('VERIFY_OK')
