import bpy, math, os, bmesh
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,rgb,rough=.4,metal=0,alpha=1):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,alpha);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;p.inputs['Alpha'].default_value=alpha
 if alpha<1:m.surface_render_method='BLENDED'
 return m
cream=mat('Vanilla icing lacquer',(.80,.60,.35),.39);gold=mat('Honey satin brass',(.66,.35,.12),.32,.35);glass=mat('Mint-tinted transparent glass',(.56,.85,.91),.18,alpha=.18)
ivory=mat('QA Cabinet',(.67,.51,.35),.5);blue=mat('QA Tea ceramics',(.29,.57,.64),.37);pink=mat('QA Rose ceramics',(.76,.32,.35),.4)
root=bpy.data.objects.new('Hinge_Z',None);s.collection.objects.link(root);root.empty_display_type='ARROWS';root.empty_display_size=.1
def box(name,loc,dim,bevel,m,seg=2,parent=None):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  mo=o.modifiers.new('Soft edges','BEVEL');mo.width=bevel;mo.segments=seg;bpy.ops.object.modifier_apply(modifier=mo.name)
  for p in o.data.polygons:p.use_smooth=True
  mo=o.modifiers.new('Face normals','WEIGHTED_NORMAL');bpy.ops.object.modifier_apply(modifier=mo.name)
 o.data.materials.append(m);o.parent=parent;return o
def rect(w,h,r):
 # Four round corners, including their exact extremal endpoints.
 coords=[]
 for sx,sz,base in [(1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)]:
  for j in range(6):
   a=math.radians(base+90*j/5);coords.append((.21+sx*(w/2-r)+r*math.cos(a),sz*(h/2-r)+r*math.sin(a)))
 return coords
# Closed continuous ring, beveled on both inner and outer edges.
rings=[(.412,.612,.021,-.050),(.420,.620,.025,-.046),(.420,.620,.025,-.016),(.412,.612,.021,-.012),(.340,.528,.032,-.012),(.332,.520,.028,-.016),(.332,.520,.028,-.046),(.340,.528,.032,-.050)]
V=[];F=[];N=24
for w,h,r,y in rings:V.extend([(x,y,z) for x,z in rect(w,h,r)])
for k in range(len(rings)):
 for i in range(N):
  u=(i+1)%N;l=(k+1)%len(rings);F.append((k*N+i,k*N+u,l*N+u,l*N+i))
m=bpy.data.meshes.new('Icing frame ring');m.from_pydata(V,[],F);m.update();bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free()
frame=bpy.data.objects.new('Rounded icing frame',m);s.collection.objects.link(frame);frame.parent=root;m.materials.append(cream)
for p in m.polygons:p.use_smooth=True
# Preserve flat face normals while retaining soft bevel. 
bpy.context.view_layer.objects.active=frame;mo=frame.modifiers.new('Face normals','WEIGHTED_NORMAL');bpy.ops.object.modifier_apply(modifier=mo.name)
pane=box('Tinted glass pane',(.21,-.030,0),(.346,.006,.534),.002,glass,2,root)
# Delicate frosting mullions. Embedded at the glass rim.
v=box('Icing vertical mullion',(.21,-.025,0),(.016,.016,.53),.003,cream,2,root)
h=box('Icing horizontal mullion',(.21,-.023,.015),(.342,.016,.014),.003,cream,2,root)
pull=box('Honey pull',(.393,-.007,0),(.027,.014,.078),.005,gold,3,root)
hinges=[box('Honey hinge leaf '+str(i),(.019,-.008,z),(.026,.012,.046),.003,gold,1,root) for i,z in enumerate((-.22,.22))]
asset=[frame,pane,v,h,pull]+hinges
for f,a in [(1,0),(25,90),(49,0)]:
 root.rotation_euler.z=math.radians(a);root.keyframe_insert(data_path='rotation_euler',frame=f)
s.frame_start=1;s.frame_end=49;s.render.fps=24;s.frame_set(1)
for fc in root.animation_data.action.fcurves:
 for p in fc.keyframe_points:p.interpolation='LINEAR'
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.use_denoising=False;s.cycles.adaptive_threshold=.02;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX'
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.35,.35,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.3
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('Studio camera');cam=bpy.data.objects.new('Studio camera',c);s.collection.objects.link(cam);s.camera=cam;c.type='ORTHO'
for name,pos,power,size in [('Key',(-.7,1.3,1.1),65,.9),('Fill',(1,.8,.4),35,1),('Rim',(.4,-.8,.9),48,.9)]:
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;o=bpy.data.objects.new(name,l);s.collection.objects.link(o);o.location=pos;aim(o,(.21,-.08,0))
def camera(pos,target,scale):
 cam.location=pos;aim(cam,target);c.ortho_scale=scale
def render(name,pos,target,scale,res=840):
 camera(pos,target,scale);s.render.resolution_x=s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
camera((.75,1.7,.48),(.21,-.02,0),.83);s.render.resolution_x=s.render.resolution_y=840
bpy.ops.object.select_all(action='DESELECT')
for o in [root]+asset:o.select_set(True)
bpy.context.view_layer.objects.active=root
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cream-cupboard-glass.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('cream-cupboard-glass.glb'),use_selection=True,export_format='GLB',export_animations=True)
render('preview.png',(.75,1.7,.48),(.21,-.02,0),.83)
render('front.png',(.21,1.7,0),(.21,-.02,0),.83)
render('back-side.png',(.85,-1.4,.35),(.21,-.02,0),.83)
# Fit proxy: cabinet behind door y=-.055, opening [-.003,.423] and +/- .313.
for name,loc,dim in [('QA_Left',(-.028,-.20,0),(.05,.29,.676)),('QA_Right',(.448,-.20,0),(.05,.29,.676)),('QA_Top',(.21,-.20,.338),(.426,.29,.05)),('QA_Bottom',(.21,-.20,-.338),(.426,.29,.05)),('QA_Back',(.21,-.35,0),(.426,.02,.626)),('QA_Shelf',(.21,-.20,0),(.426,.29,.018))]:
 box(name,loc,dim,.002,ivory)
for x,z,r,m0 in [(.11,-.247,.060,blue),(.29,-.247,.05,pink),(.11,.058,.047,pink),(.30,.07,.057,blue)]:
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=1,location=(x,-.20,z+.005));o=bpy.context.object;o.name='QA_Ceramic';o.scale=(r,r,.059);o.data.materials.append(m0)
 for p in o.data.polygons:p.use_smooth=True
for f,name in [(1,'qa-closed.png'),(25,'qa-open-90.png')]:
 s.frame_set(f);render(name,(.94,1.5,.65),(.21,-.04,0),1.04,900)
print('BUILD_OK',[(o.name,len(o.data.vertices),len(o.data.polygons)) for o in asset])
