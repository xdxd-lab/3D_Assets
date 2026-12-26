import bpy,math,os,bmesh
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,c,r=.65,m=0):
 x=bpy.data.materials.new(name);x.diffuse_color=(*c,1);x.use_nodes=True;p=x.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m;return x
sand=mat('Sunlit sandstone',(.52,.30,.134));light=mat('Pale sandstone edge',(.72,.49,.25),.62);gold=mat('Antique champagne bronze',(.53,.29,.085),.37,.42);dark=mat('Shadowed socket stone',(.22,.105,.048),.74)
root=bpy.data.objects.new('Socket_Origin',None);s.collection.objects.link(root)
def ring(x,ylo,yhi,z):return [(-x,ylo,z),(x,ylo,z),(x,yhi,z),(-x,yhi,z)]
profile=[(.58,0,.6,0),(.60,0,.6,.018),(.60,0,.6,.09),(.56,0,.6,.12),(.56,0,.6,.15),(.53,0,.6,.17),(.53,0,.6,.35),(.49,0,.6,.39),(.49,0,.6,.41),(.47,0,.6,.46),(.45,0,.6,.5),(.15,.15,.45,.5),(.125,.175,.425,.5),(.12,.18,.42,.49),(.12,.18,.42,.21)]
V=[p for x,lo,hi,z in profile for p in ring(x,lo,hi,z)];F=[]
for k in range(len(profile)-1):
 for i in range(4):
  j=(i+1)%4;F.append((k*4+i,k*4+j,(k+1)*4+j,(k+1)*4+i))
F.extend([tuple(range(3,-1,-1)),tuple(range((len(profile)-1)*4,len(profile)*4))])
def make(name,V,F,mats):
 me=bpy.data.meshes.new(name);me.from_pydata(V,[],F);me.update();bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();me.update()
 o=bpy.data.objects.new(name,me);s.collection.objects.link(o);o.parent=root
 for m in mats:me.materials.append(m)
 return o
body=make('Continuous blind socket block',V,F,[sand,light,gold,dark])
bands=[1,0,1,0,2,0,1,2,0,1,0,2,1,3]
for p in body.data.polygons:p.material_index=bands[p.index//4] if p.index<(len(profile)-1)*4 else (3 if p.index==len(F)-1 else 0)
# Original small diamond marker inset on each transverse face (not a traffic sign).
A=[body]
for side in (-1,1):
 v=[]
 for x in (side*.527,side*.545):
  for y,z in [(.3,.328),(.365,.26),(.3,.192),(.235,.26)]:v.append((x,y,z))
 f=[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]+[(3,2,1,0),(4,5,6,7)]
 A.append(make('Bronze diamond '+str(side),v,f,[gold]))
# Studio
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.adaptive_threshold=.02;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX'
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.28,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.3
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
d=bpy.data.cameras.new('Studio camera');cam=bpy.data.objects.new('Studio camera',d);s.collection.objects.link(cam);s.camera=cam;d.type='ORTHO'
for name,pos,power,size,col in [('Key',(-1.8,2,2.6),170,1.5,(1,.91,.79)),('Fill',(1.4,1.1,1.4),90,1.3,(.85,.91,1)),('Rim',(0,-1.6,2),130,1.3,(1,.96,.9))]:
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;l.color=col;o=bpy.data.objects.new(name,l);s.collection.objects.link(o);o.location=pos;aim(o,(0,.3,.25))
def camera(pos,target,scale):
 cam.location=pos;aim(cam,target);d.ortho_scale=scale
def render(name,pos,target=(0,.3,.24),scale=1.65,res=900):
 camera(pos,target,scale);s.render.resolution_x=s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
camera((1.4,2.2,1.5),(0,.3,.24),1.65);s.render.resolution_x=s.render.resolution_y=900
bpy.ops.object.select_all(action='DESELECT')
for o in [root]+A:o.select_set(True)
bpy.context.view_layer.objects.active=root
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('dune-sandstone-road-socket.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('dune-sandstone-road-socket.glb'),use_selection=True,export_format='GLB',export_animations=False)
render('preview.png',(1.4,2.2,1.5))
render('top.png',(0,.3,3), (0,.3,.24),1.5)
render('side.png',(-2,.3,.7),(0,.3,.24),1.2)
def box(name,loc,dim,m=None):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if m:o.data.materials.append(m)
 return o
col=[box('COL_Base',(0,.3,.105),(1.2,.6,.21)),box('COL_L',(-.36,.3,.355),(.48,.6,.29)),box('COL_R',(.36,.3,.355),(.48,.6,.29)),box('COL_Front',(0,.09,.355),(.24,.18,.29)),box('COL_Back',(0,.51,.355),(.24,.18,.29))]
bpy.ops.object.select_all(action='DESELECT')
for o in col:o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.abspath('dune-sandstone-road-socket-collision.glb'),use_selection=True,export_format='GLB',export_animations=False)
for o in col:bpy.data.objects.remove(o,do_unlink=True)
# Two joined modules and test-fit post; only diagnostics.
for o in A:
 q=o.copy();q.data=o.data;s.collection.objects.link(q);q.parent=None;q.location.y+=.6;q.name='QA_repeat_'+o.name
postmat=mat('QA railing post',(.25,.19,.13),.5,.4);post=box('QA_Post_200mm',(0,.3,.61),(.20,.20,.80),postmat)
render('qa-socket-fit.png',(1.8,2.4,1.7),(0,.6,.40),1.9,960)
# Clear corridor with 3 cells each side, place centers x ±3.65m.
for o in list(s.objects):
 if o.type=='MESH' and o not in A:bpy.data.objects.remove(o,do_unlink=True)
for o in A:o.hide_render=True
asphalt=mat('QA road',(.16,.135,.105),.75);box('QA_6m_Road',(0,.9,-.055),(6,1.8,.10),asphalt)
for x in (-3.65,3.65):
 for j in range(3):
  for o in A:
   q=o.copy();q.data=o.data;s.collection.objects.link(q);q.parent=None;q.hide_render=False;q.location.x+=x;q.location.y+=j*.6;q.name='QA_Grid_'+o.name
render('qa-6m-clearance.png',(0,-7,6),(0,.9,0),8.8,960)
print('BUILD_OK',[(o.name,len(o.data.vertices),len(o.data.polygons)) for o in A])
