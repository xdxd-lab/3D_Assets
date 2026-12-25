import bpy, math, os, bmesh, json
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.unit_settings.system='METRIC'
def material(name, rgb, rough=.42, metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 return m
cream=material('Warm vanilla lacquer',(.80,.60,.35),.39)
icing=material('Cloud porcelain',(.97,.87,.73),.43)
gold=material('Honey satin pull',(.66,.35,.12),.32,.35)
cab=material('QA cabinet ivory',(.66,.51,.36),.51)
wood=material('QA drawer interior',(.48,.29,.16),.6)
root=bpy.data.objects.new('DrawerSlide_Y',None);s.collection.objects.link(root);root.empty_display_type='ARROWS';root.empty_display_size=.08
def box(name,loc,dim,bevel,mat,segments=3,parent=None):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  mod=o.modifiers.new('Soft edge','BEVEL');mod.width=bevel;mod.segments=segments;bpy.ops.object.modifier_apply(modifier=mod.name)
  for p in o.data.polygons:p.use_smooth=True
  mod=o.modifiers.new('Face normals','WEIGHTED_NORMAL');mod.keep_sharp=True;bpy.ops.object.modifier_apply(modifier=mod.name)
 o.data.materials.append(mat);o.parent=parent;return o
panel=box('Vanilla Panel', (0,-.008,0),(.45,.024,.22),.010,cream,3,root)
# Original hand-drawn cloud shape, sampled using closed Catmull-Rom splines.
pts=[(-.092,-.033),(-.132,-.020),(-.143,.007),(-.125,.035),(-.089,.039),(-.064,.065),(-.026,.068),(.004,.048),(.038,.058),(.069,.045),(.086,.022),(.119,.023),(.141,.001),(.122,-.031),(.074,-.037),(-.065,-.037)]
outline=[]
for i in range(len(pts)):
 a,b,c,d=[Vector(pts[j%len(pts)]) for j in (i-1,i,i+1,i+2)]
 for j in range(3):
  t=j/3;v=.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t);outline.append(tuple(v))
verts=[];faces=[];N=len(outline)
for y,scale in [(.002,.965),(.004,1),(.010,1),(.013,.95)]:
 verts.extend([(x*scale,y,z*scale) for x,z in outline])
for j in range(3):
 for i in range(N):
  u=(i+1)%N;faces.append((j*N+i,j*N+u,(j+1)*N+u,(j+1)*N+i))
faces.extend([tuple(range(N-1,-1,-1)),tuple(range(3*N,4*N))])
m=bpy.data.meshes.new('Cloud solid relief');m.from_pydata(verts,[],faces);m.update()
bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free();m.update()
cloud=bpy.data.objects.new('Cloud relief',m);s.collection.objects.link(cloud);cloud.parent=root;m.materials.append(icing)
for p in m.polygons:p.use_smooth=len(p.vertices)==4
pull=box('Honey capsule pull',(0,.0145,-.013),(.086,.011,.024),.0045,gold,3,root)
# Back is solid. Drawer box is a separate fit proxy, not part of this asset.
asset=[panel,cloud,pull]
for frame,y in [(1,0),(25,.18),(49,0)]:
 root.location=(0,y,0);root.keyframe_insert(data_path='location',frame=frame)
s.frame_start=1;s.frame_end=49;s.render.fps=24;s.frame_set(1)
for fc in root.animation_data.action.fcurves:
 for k in fc.keyframe_points:k.interpolation='LINEAR'
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.use_denoising=False;s.cycles.adaptive_threshold=.02
s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
s.view_settings.view_transform='AgX';s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.35,.35,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.3
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
d=bpy.data.cameras.new('Studio camera');cam=bpy.data.objects.new('Studio camera',d);s.collection.objects.link(cam);s.camera=cam;d.type='ORTHO';d.ortho_scale=.72
def camera(pos,target=(0,0,0),scale=.72):
 cam.location=pos;aim(cam,target);d.ortho_scale=scale
for name,pos,power,size in [('Key',(-.65,1.1,1.4),55,.9),('Fill',(.9,.65,.5),25,.8),('Rim',(0,-.65,.9),40,.8)]:
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;o=bpy.data.objects.new(name,l);s.collection.objects.link(o);o.location=pos;aim(o,(0,0,0))
def render(name,pos,target=(0,0,0),scale=.72,res=840):
 camera(pos,target,scale);s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
camera((.53,1.3,.52))
s.render.resolution_x=s.render.resolution_y=840
bpy.ops.object.select_all(action='DESELECT')
for o in [root]+asset:o.select_set(True)
bpy.context.view_layer.objects.active=root
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cloud-drawer-front.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('cloud-drawer-front.glb'),use_selection=True,export_format='GLB',export_animations=True)
render('preview.png',(.53,1.3,.52))
render('front.png',(0,1.5,0))
render('back-side.png',(.85,-1,.32))
# Canonical fit fixture: recess 454mm wide and 224mm tall, 2mm each side.
# Drawer bottom and side walls move with panel; all proxies outside delivered BLEND and GLB.
for name,loc,dim in [('QA_Left_jamb',(-.252,-.19,0),(.05,.34,.31)),('QA_Right_jamb',(.252,-.19,0),(.05,.34,.31)),('QA_Top',(0,-.19,.137),(.454,.34,.05)),('QA_Bottom',(0,-.19,-.137),(.454,.34,.05)),('QA_Back',(0,-.365,0),(.454,.025,.224))]:
 box(name,loc,dim,.002,cab)
for name,loc,dim in [('QA_DrawerBottom',(0,-.154,-.088),(.418,.264,.018)),('QA_DrawerLeft',(-.20,-.154,-.017),(.018,.264,.124)),('QA_DrawerRight',(.20,-.154,-.017),(.018,.264,.124)),('QA_DrawerBack',(0,-.279,-.017),(.418,.018,.124))]:
 box(name,loc,dim,.002,wood,parent=root)
for frame,name in [(1,'qa-closed.png'),(25,'qa-open-180mm.png')]:
 s.frame_set(frame);render(name,(.77,1.35,.77),(0,-.095,0),.86,900)
print('BUILD_OK',[(o.name,len(o.data.vertices),len(o.data.polygons)) for o in asset])
