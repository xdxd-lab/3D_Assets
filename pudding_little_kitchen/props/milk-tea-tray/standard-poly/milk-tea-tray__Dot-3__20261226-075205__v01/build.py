import bpy,math,os,bmesh
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,rgb,rough=.4,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
vanilla=mat('Warm vanilla lacquer',(.80,.60,.35),.4)
honey=mat('Honey satin cup retainers',(.66,.35,.12),.38,.18)
mint=mat('QA mint cup',(.43,.74,.73),.4);pink=mat('QA rose cup',(.85,.48,.43),.4);milk=mat('QA milk tea',(.55,.29,.12),.53)
root=bpy.data.objects.new('Tray_Origin',None);s.collection.objects.link(root)
def rect(w,h,r):
 a=[]
 for sx,sy,base in [(1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)]:
  for i in range(6):
   t=math.radians(base+i*18);a.append((sx*(w/2-r)+r*math.cos(t),sy*(h/2-r)+r*math.sin(t)))
 return a
def make(name,rings,closed,cap,m):
 N=len(rings[0]);V=[q for r in rings for q in r];F=[]
 for k in range(len(rings) if closed else len(rings)-1):
  l=(k+1)%len(rings)
  for i in range(N):
   j=(i+1)%N;F.append((k*N+i,k*N+j,l*N+j,l*N+i))
 if cap:F.extend([tuple(range(N-1,-1,-1)),tuple(range((len(rings)-1)*N,len(rings)*N))])
 me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.update()
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();me.update()
 o=bpy.data.objects.new(name,me);s.collection.objects.link(o);me.materials.append(m);o.parent=root
 for p in me.polygons:p.use_smooth=True
 bpy.context.view_layer.objects.active=o;mo=o.modifiers.new('Face normals','WEIGHTED_NORMAL');bpy.ops.object.modifier_apply(modifier=mo.name)
 return o
profile=[(.352,.242,.046,0),(.360,.250,.05,.004),(.360,.250,.05,.026),(.356,.246,.048,.031),(.332,.222,.036,.031),(.326,.216,.033,.026),(.320,.210,.030,.014)]
tray=make('Rounded tray - solid base and rim',[[(x,y,z) for x,y in rect(w,h,r)] for w,h,r,z in profile],False,True,vanilla)
def ring(x):
 profile=[(.043,.013),(.052,.013),(.055,.017),(.052,.024),(.043,.024)]
 return make('Cup seat '+('L' if x<0 else 'R'),[[(x+r*math.cos(2*math.pi*i/24),r*math.sin(2*math.pi*i/24),z) for i in range(24)] for r,z in profile],True,False,honey)
asset=[tray,ring(-.08),ring(.08)]
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.adaptive_threshold=.02;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX';s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.35,.35,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.3
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
d=bpy.data.cameras.new('Studio camera');cam=bpy.data.objects.new('Studio camera',d);s.collection.objects.link(cam);s.camera=cam;d.type='ORTHO'
for name,pos,power,size in [('Key',(-.6,.7,.9),42,.7),('Fill',(.6,.4,.5),22,.7),('Rim',(0,-.6,.8),31,.7)]:
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;o=bpy.data.objects.new(name,l);s.collection.objects.link(o);o.location=pos;aim(o,(0,0,0))
def camera(pos,target,scale):
 cam.location=pos;aim(cam,target);d.ortho_scale=scale
def render(name,pos,target,scale,res=840):
 camera(pos,target,scale);s.render.resolution_x=s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
camera((.45,.7,.55),(0,0,.02),.53);s.render.resolution_x=s.render.resolution_y=840
bpy.ops.object.select_all(action='DESELECT')
for o in [root]+asset:o.select_set(True)
bpy.context.view_layer.objects.active=root;bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('milk-tea-tray.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('milk-tea-tray.glb'),use_selection=True,export_format='GLB',export_animations=False)
render('preview.png',(.45,.7,.55),(0,0,.02),.53)
render('top.png',(0,0,1),(0,0,.02),.48)
render('side.png',(.45,.7,.10),(0,0,.02),.53)
# Exact 80 mm flat-bottom, 105 mm height reference cylinders; diagnostic only.
for x,m in [(-.08,mint),(.08,pink)]:
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.04,depth=.105,location=(x,0,.014+.0525));o=bpy.context.object;o.name='QA_Cup_80mm';o.data.materials.append(m)
 for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
 # contrasting top disk represents tea, not required asset
 bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.035,depth=.002,location=(x,0,.120));bpy.context.object.name='QA_Tea';bpy.context.object.data.materials.append(milk)
render('qa-two-cups.png',(.38,.7,.57),(0,0,.06),.53,900)
render('qa-two-cups-top.png',(0,0,1),(0,0,.05),.48,900)
print('BUILD_OK',[(o.name,len(o.data.vertices),len(o.data.polygons)) for o in asset])
