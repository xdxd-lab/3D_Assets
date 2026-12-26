import bpy,math,os,json,bmesh
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,rgb,rough,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
fabric=mat('Aurora woven cloth - vertex color',(1,1,1),.82);fabric.use_backface_culling=False
nodes=fabric.node_tree.nodes;vcol=nodes.new('ShaderNodeVertexColor');vcol.layer_name='AuroraColor';fabric.node_tree.links.new(vcol.outputs['Color'],nodes.get('Principled BSDF').inputs['Base Color'])
gold=mat('Satin pale gold hangers',(.68,.46,.23),.4,.4)
root=bpy.data.objects.new('Curtain_Origin',None);s.collection.objects.link(root)
def obj(name,V,F,material):
 m=bpy.data.meshes.new(name);m.from_pydata(V,[],F);m.update();o=bpy.data.objects.new(name,m);s.collection.objects.link(o);o.parent=root;m.materials.append(material);return o
def coord(side,u,v,open):
 x=side*(.3-(.30-.15*open)*u)
 y=.025+(.014+.010*open)*math.sin(8*math.pi*u)*(.92+.08*v)
 z=.864*v+.010*(1-v)*(1+math.sin(4*math.pi*u))/2
 return x,y,z
def color(u,v):
 # pastel aurora waves across the fabric; no image texture; linear RGB.
 t=max(0,min(1,v+.10*math.sin(2*math.pi*u+.7*math.sin(5*v))))
 stops=[(0,(.13,.18,.38)),(.25,(.26,.25,.62)),(.56,(.19,.57,.62)),(.80,(.47,.78,.67)),(1,(.78,.88,.81))]
 for (a,c),(b,d) in zip(stops,stops[1:]):
  if t<=b:
   f=max(0,min(1,(t-a)/(b-a)));return tuple(c[i]*(1-f)+d[i]*f for i in range(3))+(1,)
 return (*stops[-1][1],1)
A=[]
for side in (-1,1):
 N,M=17,8;V=[coord(side,i/(N-1),j/(M-1),0) for j in range(M) for i in range(N)];F=[]
 for j in range(M-1):
  for i in range(N-1):
   k=j*N+i;q=(k,k+1,k+1+N,k+N);F.append(q[::-1] if side<0 else q)
 o=obj('Aurora cloth '+('L' if side<0 else 'R'),V,F,fabric);A.append(o)
 for p in o.data.polygons:p.use_smooth=True
 c=o.data.color_attributes.new(name='AuroraColor',type='FLOAT_COLOR',domain='POINT');o.data.color_attributes.active_color=c
 for j in range(M):
  for i in range(N):c.data[j*N+i].color=color(i/(N-1),j/(M-1))
 o.shape_key_add(name='Basis');key=o.shape_key_add(name='HalfOpen')
 for j in range(M):
  for i in range(N):key.data[j*N+i].co=coord(side,i/(N-1),j/(M-1),1)
 for frame,val in [(1,0),(25,1),(49,0)]:key.value=val;key.keyframe_insert(data_path='value',frame=frame)
 for f in o.data.shape_keys.animation_data.action.fcurves:
  for k in f.keyframe_points:k.interpolation='LINEAR'
 for u in (1/8,.5,7/8):
  # 8x4 ring, section radius 4 mm; axis X around curtain rod.
  V=[];F=[]
  for i in range(8):
   a=math.tau*i/8
   for j in range(4):
    b=math.tau*j/4;r=.016+.004*math.cos(b);V.append((.004*math.sin(b),r*math.cos(a),r*math.sin(a)))
  for i in range(8):
   for j in range(4):F.append((4*i+j,4*((i+1)%8)+j,4*((i+1)%8)+(j+1)%4,4*i+(j+1)%4))
  r=obj('Hanger '+('L' if side<0 else 'R')+' '+str(u),V,F,gold);A.append(r)
  bm=bmesh.new();bm.from_mesh(r.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(r.data);bm.free()
  for p in r.data.polygons:p.use_smooth=True
  for frame,f in [(1,0),(25,1),(49,0)]:
   x,y,z=coord(side,u,1,f);r.location=(x,.025,.88);r.keyframe_insert(data_path='location',frame=frame)
  for fc in r.animation_data.action.fcurves:
   for k in fc.keyframe_points:k.interpolation='LINEAR'
bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.008,depth=.6,location=(0,.025,.88),rotation=(0,math.pi/2,0));rod=bpy.context.object;rod.name='Curtain rod';bpy.ops.object.transform_apply(location=False,rotation=True,scale=True);rod.parent=root;rod.data.materials.append(gold);A.append(rod)
for p in rod.data.polygons:p.use_smooth=len(p.vertices)==4
s.frame_start=1;s.frame_end=49;s.render.fps=24;s.frame_set(1)
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.adaptive_threshold=.02;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX';s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.24,.24,.24,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.25
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
d=bpy.data.cameras.new('Studio camera');cam=bpy.data.objects.new('Studio camera',d);s.collection.objects.link(cam);s.camera=cam;d.type='ORTHO'
for name,pos,power,size in [('Key',(-1.1,1.4,1.5),120,1.3),('Fill',(1,1,.6),55,1),('Rim',(0,-.9,1.1),80,1)]:
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;o=bpy.data.objects.new(name,l);s.collection.objects.link(o);o.location=pos;aim(o,(0,0,.45))
def camera(pos,target,scale):
 cam.location=pos;aim(cam,target);d.ortho_scale=scale
def render(name,pos,target=(0,.025,.45),scale=1.12,res=840):
 camera(pos,target,scale);s.render.resolution_x=s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
camera((0,2,.45),(0,.025,.45),1.12);s.render.resolution_x=s.render.resolution_y=840
bpy.ops.object.select_all(action='DESELECT')
for o in [root]+A:o.select_set(True)
bpy.context.view_layer.objects.active=root;bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('snowhut-window-curtain.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('snowhut-window-curtain.glb'),use_selection=True,export_format='GLB',export_animations=True,export_animation_mode='SCENE')
exec(compile(open("merge_clip.py").read(),"merge_clip.py","exec"))
render('closed.png',(0,2,.45))
render('closed-side.png',(.95,2,.65))
s.frame_set(25);render('half-open.png',(0,2,.45));render('half-open-side.png',(.95,2,.65))
def box(name,loc,dim,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
wood=mat('QA white wood',(.57,.66,.71),.65);sky=mat('QA winter window',(.12,.26,.46),.6)
for name,loc,dim in [('QA_Left',(-.328,-.055,.45),(.055,.065,.95)),('QA_Right',(.328,-.055,.45),(.055,.065,.95)),('QA_Top',(0,-.055,.927),(.6,.065,.055)),('QA_Bottom',(0,-.055,-.027),(.6,.065,.055))]:box(name,loc,dim,wood)
box('QA_WindowBack',(0,-.10,.45),(.6,.012,.9),sky)
render('qa-half-open.png',(.75,2,.62),(0,0,.45),1.22,900)
print('BUILD_OK',[(o.name,len(o.data.vertices),len(o.data.polygons)) for o in A])
