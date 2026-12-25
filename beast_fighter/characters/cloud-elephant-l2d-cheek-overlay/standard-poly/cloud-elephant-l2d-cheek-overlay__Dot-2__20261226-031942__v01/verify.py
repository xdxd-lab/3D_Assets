import bpy,math,pathlib,json,struct,hashlib
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=pathlib.Path(__file__).parent;O=P/'delivery'
def validate(label):
 obs=sorted([o for o in bpy.context.scene.objects if o.type=='MESH'],key=lambda o:o.name);assert len(obs)==2
 records=[]
 for o in obs:
  bpy.context.view_layer.update();o.data.calc_loop_triangles();assert len(o.data.loop_triangles)==120 and len(o.data.materials)==1
  assert all(p.area>0 for p in o.data.polygons) and all(math.isfinite(c) for v in o.data.vertices for c in v.co)
  assert abs(abs(o.location.x)-.165)<1e-6 and abs(o.location.z-.742)<1e-6
  c=o.data.color_attributes.active_color
  assert c is not None,(label,o.name)
  a=[v.color[3] for v in c.data];assert min(a)<.001 and .47<=max(a)<=.49,(label,min(a),max(a))
  records.append({'name':o.name,'triangles':120,'dimensions_m':list(o.dimensions),'pivot_m':list(o.location),'materials':len(o.data.materials),'alpha_min':min(a),'alpha_max':max(a)})
 assert obs[0].data.materials[0]!=obs[1].data.materials[0]
 return records
bpy.ops.wm.open_mainfile(filepath=str(O/'cloud-elephant-cheeks.blend'));a=validate('blend')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'cloud-elephant-cheeks.glb'));b=validate('glb')
raw=(O/'cloud-elephant-cheeks.glb').read_bytes();length,typ=struct.unpack_from('<II',raw,12);j=json.loads(raw[20:20+length]);assert len(j['materials'])==2
for mat in j['materials']:assert mat.get('alphaMode')=='BLEND',mat
for mesh in j['meshes']:
 for p in mesh['primitives']:
  accessor=j['accessors'][p['attributes']['COLOR_0']];assert accessor['type']=='VEC4',accessor
print('GLB_ALPHA_OK',[(m['name'],m.get('alphaMode')) for m in j['materials']])
(O/'readback.json').write_text(json.dumps({'blend':a,'glb':b,'gltf_alpha_modes':[m.get('alphaMode') for m in j['materials']]},indent=2))
# Prove independent opacity on actual right/left data and intact head with a separate temporary scene.
bpy.ops.wm.open_mainfile(filepath=str(O/'cloud-elephant-cheeks.blend'))
s=bpy.context.scene;obs=sorted([o for o in s.objects if o.type=='MESH'],key=lambda o:o.name)
bpy.ops.import_scene.gltf(filepath=str(P/'head.glb'));head=next(o for o in bpy.context.selected_objects if o.type=='MESH')
def imprint(o):return hashlib.sha256(str([(tuple(v.co),v.index) for v in o.data.vertices]).encode()+str([m.name for m in o.data.materials]).encode()).hexdigest()
stamp=imprint(head);right=obs[1].data.color_attributes['COLOR_0'];left=obs[0].data.color_attributes['COLOR_0']
before=[v.color[3] for v in right.data];lbefore=[v.color[3] for v in left.data]
for v in left.data:v.color=(*v.color[:3],v.color[3]*.5)
assert [v.color[3] for v in right.data]==before and imprint(head)==stamp
for v in right.data:v.color=(*v.color[:3],0)
assert max(v.color[3] for v in right.data)==0 and abs(max(v.color[3] for v in left.data)-max(lbefore)/2)<1e-6 and imprint(head)==stamp
(O/'opacity-check.json').write_text(json.dumps({'head_unchanged_sha256':stamp,'left_before_max':max(lbefore),'left_after_max':max(v.color[3] for v in left.data),'right_before_max':max(before),'right_after_max':0,'right_unchanged_after_left_change':True},indent=2))
s.render.resolution_x=s.render.resolution_y=768;s.cycles.samples=32;s.render.filepath=str(O/'qa-opacity-left-half-right-zero.png');bpy.ops.render.render(write_still=True)
print('PASS')
