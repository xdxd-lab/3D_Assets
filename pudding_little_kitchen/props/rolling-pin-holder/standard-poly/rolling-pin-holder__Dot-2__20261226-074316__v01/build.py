import bpy, math, pathlib, json
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def color(hex):
 v=[int(hex[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(n,hex,rough=.68,metal=0):
 m=bpy.data.materials.new(n);m.diffuse_color=color(hex);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=color(hex);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
cream=mat('Vanilla lacquer F4E3C4','F4E3C4');wood=mat('Honey maple B98559','B98559',.77);brass=mat('Soft brass D5AF70','D5AF70',.48,.25);test=mat('QA mint cylinder 45mm','6DADAD',.54)
def solid(n,points,low,high,axis,material,loc=(0,0,0)):
 N=len(points);v=[]
 for a in (low,high):
  for u,w in points:
   v.append((a,u,w) if axis=='X' else (u,a,w))
 faces=[tuple(range(N-1,-1,-1)),tuple(range(N,2*N))]
 for i in range(N):
  j=(i+1)%N;faces.append((i,j,j+N,i+N))
 mesh=bpy.data.meshes.new(n);mesh.from_pydata(v,[],faces);mesh.update();mesh.materials.append(material)
 o=bpy.data.objects.new(n,mesh);s.collection.objects.link(o);o.location=loc
 bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
 bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
 return o
# rounded board, exact width 320 mm; origin at wall plane, center bottom
pts=[]
for cx,cz,a0 in [(.145,.085,0),(-.145,.085,90),(-.145,.015,180),(.145,.015,270)]:
 for j in range(6):
  a=math.radians(a0+j*18);pts.append((cx+.015*math.cos(a),cz+.015*math.sin(a)))
plate=solid('Wall_Plate',pts,0,.014,'Y',cream);plate['role']='wall mounting panel; rear Y=0';plate['pivot_m']=[0,0,0]
# U saddle inner radius 26mm; open upwards, 180° plus 8° lips.
cy=.047;cz=.055;rin=.026;rout=.036
angles=[math.radians(172+i*196/16) for i in range(17)]
curve=[(cy+rout*math.cos(a),cz+rout*math.sin(a)) for a in angles]+[(cy+rin*math.cos(a),cz+rin*math.sin(a)) for a in reversed(angles)]
hooks=[]
for sign,n in [(-1,'Left'),(1,'Right')]:
 o=solid('Saddle_'+n,curve,-.012,.012,'X',wood,(sign*.105,0,0));o['role']='independent open saddle';o['support_center_m']=[sign*.105,cy,cz];hooks.append(o)
def screw(x,z):
 bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.0045,depth=.003,location=(x,.015,z),rotation=(math.pi/2,0,0));o=bpy.context.object;o.name='Mount_Screw';o.data.materials.append(brass)
 for f in o.data.polygons:
  if len(f.vertices)==4:f.use_smooth=True
 return o
screws=[screw(x,z) for x in (-.143,.143) for z in (.023,.077)]
assets=[plate,*hooks,*screws]
for o in assets:
 o.data.calc_loop_triangles()
tri=sum(len(o.data.loop_triangles) for o in assets);assert tri<=700,tri
# Rig neutral mock: rolling pin diameter 45mm, horizontal length 280mm.
bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.0225,depth=.28,rotation=(0,math.pi/2,0),location=(0,cy,cz-.003))
pin=bpy.context.object;pin.name='QA_ONLY_D45_ROLLING_PIN';pin.data.materials.append(test)
for f in pin.data.polygons:
 if len(f.vertices)==4:f.use_smooth=True
pin.hide_render=True
# Camera, soft shadows, consistent warm scene
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Camera');cam=bpy.data.objects.new('Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO';cd.ortho_scale=.42
def light(name,loc,power,size):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,.035,.055))
light('Key',(-.4,.7,.8),8,.6);light('Fill',(.5,.5,.25),4.5,.5);light('Rim',(0,-.2,.55),3,.4)
s.world=bpy.data.worlds.new('Ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.22,.22,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.4
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=40;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=1024;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=-.4;s.unit_settings.system='METRIC'
def camera(loc,scale=.42):cam.location=loc;aim(cam,(0,.027,.055));cd.ortho_scale=scale
def render(name,loc,scale=.42):
 camera(loc,scale);s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
# only final objects in saved model/export; proxy rendered then deleted
pin.hide_render=False
render('qa-seated.png',(.34,.62,.38))
render('qa-side.png',(.70,.04,.12),.18)
pin.hide_render=True
bpy.data.objects.remove(pin,do_unlink=True)
camera((.28,.6,.33))
bpy.ops.object.select_all(action='DESELECT')
for a in assets:a.select_set(True)
bpy.context.view_layer.objects.active=plate
bpy.ops.wm.save_as_mainfile(filepath=str(O/'rolling-pin-holder.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'rolling-pin-holder.glb'),use_selection=True,export_format='GLB',export_animations=False)
render('front.png',(0,.8,.055))
render('three-quarter.png',(.30,.65,.35))
render('side.png',(.8,.03,.1),.18)
print('BUILD_OK',tri,len(assets),flush=True)
