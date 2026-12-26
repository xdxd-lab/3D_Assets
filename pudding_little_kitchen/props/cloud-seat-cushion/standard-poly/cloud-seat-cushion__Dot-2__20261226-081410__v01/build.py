import bpy,math,pathlib,json
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def col(h):
 a=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in a)+(1,)
def mat(n,h,rough):
 m=bpy.data.materials.new(n);m.diffuse_color=col(h);m.use_nodes=True
 b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=col(h);b.inputs['Roughness'].default_value=rough;return m
vanilla=mat('Vanilla cloud fabric F5E9D4','F5E9D4',.88);seam=mat('Warm rose stitched band DBAE9F','DBAE9F',.87);wood=mat('QA seat proxy C6A37D','C6A37D',.75)
N=40
def shape(t):
 c=math.cos(t);q=math.sin(t);r=1+.055*math.cos(8*t)+.028*math.cos(4*t)
 return (math.copysign(abs(c)**.83,c)*r,math.copysign(abs(q)**.83,q)*r)
raw=[shape(2*math.pi*i/N) for i in range(N)]
sx=.21/max(abs(x) for x,y in raw);sy=.18/max(abs(y) for x,y in raw)
# Each radius retains the cloud scallops; upper interior rounds into a soft depressed bowl.
prof=[(.66,0),(.86,.003),(.96,.018),(1,.035),(.995,.043),(1,.047),(.975,.065),(.88,.087),(.75,.090),(.50,.072),(.22,.058)]
v=[(0,0,0)];f=[];mi=[]
for radius,z in prof:
 for x,y in raw:v.append((radius*x*sx,radius*y*sy,z))
for i in range(N):f.append((0,1+(i+1)%N,1+i));mi.append(0)
for j in range(len(prof)-1):
 a=1+j*N;b=a+N
 for i in range(N):
  k=(i+1)%N;f.append((a+i,a+k,b+k,b+i));mi.append(1 if j==4 else 0)
p=len(v);v.append((0,0,.056));a=1+(len(prof)-1)*N
for i in range(N):f.append((p,a+i,a+(i+1)%N));mi.append(0)
m=bpy.data.meshes.new('Cloud cushion radial pillow with recess');m.from_pydata(v,[],f);m.update();m.materials.append(vanilla);m.materials.append(seam)
o=bpy.data.objects.new('Cloud_Seat_Cushion',m);s.collection.objects.link(o);o['origin']='seat contact plane centre (0,0,0)';o['dimensions_m']=[.42,.36,.09];o['seat_recess_depth_m']=.034
for a,k in zip(m.polygons,mi):a.material_index=k;a.use_smooth=True
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
m.calc_loop_triangles();assert len(m.loop_triangles)==880
# Seat QA proxy: a shallow rectangular seat, removable cushion is independent.
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-.0175));proxy=bpy.context.object;proxy.name='QA_ONLY_Seat_Proxy';proxy.dimensions=(.38,.31,.035);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);proxy.data.materials.append(wood)
be=proxy.modifiers.new('Rounded seat edge','BEVEL');be.width=.014;be.segments=4
for face in proxy.data.polygons:face.use_smooth=False
def aim(a,t):a.rotation_euler=(Vector(t)-a.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Camera');cam=bpy.data.objects.new('Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def light(n,loc,power,size):
 d=bpy.data.lights.new(n,'AREA');d.energy=power;d.shape='DISK';d.size=size;l=bpy.data.objects.new(n,d);s.collection.objects.link(l);l.location=loc;aim(l,(0,0,.03))
light('Key',(-.7,.8,1.0),16,.8);light('Fill',(.8,.6,.55),8,.65);light('Back',(0,-.7,.95),6,.7)
s.world=bpy.data.worlds.new('Ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.23,.23,.23,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.35
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=36;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=1024;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=-.2;s.unit_settings.system='METRIC'
def view(loc,target=(0,0,.04),scale=.57):cam.location=loc;aim(cam,target);cd.ortho_scale=scale
def render(n,loc,target=(0,0,.04),scale=.57):
 view(loc,target,scale);s.render.filepath=str(O/n);bpy.ops.render.render(write_still=True)
render('qa-seated.png',(.65,.80,.57))
o.location.z=.10;render('qa-lifted.png',(.65,.80,.60),(0,0,.08),.62);o.location.z=0
bpy.data.objects.remove(proxy,do_unlink=True)
view((.6,.8,.65));bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.wm.save_as_mainfile(filepath=str(O/'cloud-seat-cushion.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'cloud-seat-cushion.glb'),use_selection=True,export_format='GLB',export_animations=False)
render('front.png',(0,.95,.14),(0,0,.045),.5)
render('three-quarter.png',(.6,.8,.65))
render('top.png',(0,.00001,1.0),(0,0,.04),.51)
render('side.png',(.95,0,.14),(0,0,.045),.5)
print('BUILD_OK',len(m.loop_triangles),flush=True)
