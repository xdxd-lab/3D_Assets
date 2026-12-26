import bpy,math,os,bmesh
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,c,r=.55,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=metal;return m
sand=mat('Pale sandstone',(.72,.49,.25),.63);deep=mat('Sun-warmed stone',(.52,.30,.134),.65);gold=mat('Champagne gold',(.694,.418,.098),.34,.48);face=mat('Deep twilight teal enamel',(.045,.115,.135),.30,.15)
root=bpy.data.objects.new('Waymarker_Origin',None);s.collection.objects.link(root)
dirroot=bpy.data.objects.new('DirectionFace_Pivot',None);s.collection.objects.link(dirroot);dirroot.parent=root;dirroot.location=(0,.045,1.2)
def make(name,V,F,mats,parent=root):
 m=bpy.data.meshes.new(name);m.from_pydata(V,[],F);m.update();bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free();m.update()
 o=bpy.data.objects.new(name,m);s.collection.objects.link(o);o.parent=parent
 for x in mats:m.materials.append(x)
 return o
def rect(w,d,c,z):return [(-w/2+c,-d/2,z),(w/2-c,-d/2,z),(w/2,-d/2+c,z),(w/2,d/2-c,z),(w/2-c,d/2,z),(-w/2+c,d/2,z),(-w/2,d/2-c,z),(-w/2,-d/2+c,z)]
def ringmesh(name,rings,closed,mats,parent=root):
 N=len(rings[0]);V=[v for r in rings for v in r];F=[]
 for k in range(len(rings) if closed else len(rings)-1):
  l=(k+1)%len(rings)
  for i in range(N):
   j=(i+1)%N;F.append((k*N+i,k*N+j,l*N+j,l*N+i))
 if not closed:F.extend([tuple(range(N-1,-1,-1)),tuple(range((len(rings)-1)*N,len(rings)*N))])
 return make(name,V,F,mats,parent)
prof=[(.62,.25,.025,0),(.62,.25,.025,.055),(.58,.23,.025,.075),(.58,.23,.025,.10),(.51,.21,.02,.13),(.44,.20,.02,.15),(.40,.18,.018,.18),(.40,.18,.018,.21)]
base=ringmesh('Carved plinth',[rect(*r) for r in prof],False,[sand,deep,gold]);N=8
for p in base.data.polygons:
 if p.index<56:p.material_index=[0,1,2,0,1,0,2][p.index//N]
S=[(.36,.18,.018,.21),(.36,.18,.018,.27),(.29,.15,.015,.31),(.21,.13,.012,.84),(.26,.16,.016,.92),(.35,.16,.02,1.06)]
stem=ringmesh('Tapered sandstone stela',[[(x,y+(-.04 if r[3]>=.92 else 0),z) for x,y,z in rect(*r)] for r in S],False,[sand,deep,gold])
for p in stem.data.polygons:
 if p.index<40:p.material_index=[0,2,0,1,0][p.index//N]
# Sun wheel ring, four cardinal tips plus diagonal rays; exact radius .4.
def wheel(y,scale,inner=False):
 return [((.225 if inner else (.4 if i%4==0 else .324 if i%4 in (1,3) else .30))*scale*math.cos(math.tau*i/32),y,1.2+(.225 if inner else (.4 if i%4==0 else .324 if i%4 in (1,3) else .30))*scale*math.sin(math.tau*i/32)) for i in range(32)]
wheelrings=[wheel(-.060,.98),wheel(-.050,1),wheel(.056,1),wheel(.068,.98),wheel(.068,1,True),wheel(-.060,1,True)]
rim=ringmesh('Sunwheel eight-ray bezel',wheelrings,True,[deep,gold,sand])
for p in rim.data.polygons:p.material_index=[0,0,2,1,1,0][p.index//32]
def disk(name,r,lo,hi,parent,m,z=0,N=32):
 return ringmesh(name,[[(r*math.cos(math.tau*i/N),y,z+r*math.sin(math.tau*i/N)) for i in range(N)] for y in (lo,hi)],False,[m],parent)
back=disk('Fixed stone backing',.29,-.085,.045,root,deep,1.2)
carrier=disk('Replaceable direction disk',.218,0,.030,dirroot,face)
# Upward arrow in local X/Z plane — independent geometric glyph, no lettering.
points=[(-.155,.056),(-.062,.056),(-.062,-.145),(.062,-.145),(.062,.056),(.155,.056),(0,.171)]
arrow=ringmesh('Gold direction arrow',[[(x,y,z) for x,z in points] for y in (.029,.045)],False,[gold],dirroot)
A=[base,stem,rim,back,carrier,arrow]
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.adaptive_threshold=.02;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX';s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.26,.25,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.3
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
d=bpy.data.cameras.new('Studio camera');cam=bpy.data.objects.new('Studio camera',d);s.collection.objects.link(cam);s.camera=cam;d.type='ORTHO'
for name,pos,power,size,col in [('Key',(-1.6,2.5,2.8),270,1.6,(1,.93,.83)),('Fill',(1.6,1.5,1.1),120,1.3,(.85,.92,1)),('Rim',(0,-1.5,2.3),220,1.4,(1,.97,.9))]:
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;l.color=col;o=bpy.data.objects.new(name,l);s.collection.objects.link(o);o.location=pos;aim(o,(0,0,.8))
def camera(pos,target,scale):
 cam.location=pos;aim(cam,target);d.ortho_scale=scale
def render(name,pos,target=(0,0,.8),scale=1.9,res=900):
 camera(pos,target,scale);s.render.resolution_x=s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
def select(obs):
 bpy.ops.object.select_all(action='DESELECT')
 for o in obs:o.select_set(True)
camera((1.1,3.1,1.65),(0,0,.8),1.9);s.render.resolution_x=s.render.resolution_y=900
select([root,dirroot]+A);bpy.context.view_layer.objects.active=root
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('dune-sunwheel-waymarker.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('dune-sunwheel-waymarker.glb'),use_selection=True,export_format='GLB',export_animations=False)
# Standalone replacement face in its own anchor coordinate.
dirroot.parent=None;dirroot.location=(0,0,0);select([dirroot,carrier,arrow]);bpy.ops.export_scene.gltf(filepath=os.path.abspath('direction-face.glb'),use_selection=True,export_format='GLB',export_animations=False);dirroot.parent=root;dirroot.location=(0,.045,1.2)
render('preview.png',(1.1,3.1,1.65));render('front.png',(0,3,.8));render('side.png',(3,0,.8))
for deg,name in [(90,'qa-dir-plusX.png'),(-90,'qa-dir-minusX.png'),(180,'qa-dir-down.png')]:
 dirroot.rotation_euler.y=math.radians(deg);render(name,(0,3,.8))
dirroot.rotation_euler.y=0;dirroot.location.y+=.25;render('qa-face-removal.png',(2,3,1.6),(0,.12,.8),2.0,960)
dirroot.location.y-=.25
# Separate collision bounds, not a visible decorative model.
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.8));o=bpy.context.object;o.name='COL_Waymarker_bounds';o.dimensions=(.8,.25,1.6);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);select([o]);bpy.ops.export_scene.gltf(filepath=os.path.abspath('dune-sunwheel-waymarker-collision.glb'),use_selection=True,export_format='GLB',export_animations=False)
print('BUILD_OK',[(o.name,len(o.data.vertices),len(o.data.polygons)) for o in A])
