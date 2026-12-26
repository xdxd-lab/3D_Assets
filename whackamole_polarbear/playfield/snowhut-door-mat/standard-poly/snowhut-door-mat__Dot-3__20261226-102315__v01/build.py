import bpy,math,os,bmesh
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,c,r):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
top=mat('Baked aurora woven surface',(.07,.21,.32),.86);n=top.node_tree.nodes;p=n.get('Principled BSDF')
for filename,kind in [('woven-basecolor.png','color'),('woven-normal.png','normal')]:
 im=bpy.data.images.load(os.path.abspath(filename));im.pack();tex=n.new('ShaderNodeTexImage');tex.image=im
 if kind=='color':top.node_tree.links.new(tex.outputs['Color'],p.inputs['Base Color'])
 else:
  im.colorspace_settings.name='Non-Color';nm=n.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=.95;top.node_tree.links.new(tex.outputs['Color'],nm.inputs['Color']);top.node_tree.links.new(nm.outputs['Normal'],p.inputs['Normal'])
edge=mat('Slate blue fabric binding',(.035,.095,.145),.9)
def rect(w,h,r,z):
 P=[]
 for sx,sy,base in [(1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)]:
  for i in range(6):
   a=math.radians(base+i*18);P.append((sx*(w/2-r)+r*math.cos(a),sy*(h/2-r)+r*math.sin(a),z))
 return P
profile=[(.73,.43,.036,0),(.75,.45,.046,.009),(.75,.45,.046,.029),(.74,.44,.041,.036),(.728,.428,.035,.04)]
V=[p for x,y,r,z in profile for p in rect(x,y,r,z)];F=[];N=24
for k in range(len(profile)-1):
 for i in range(N):
  j=(i+1)%N;F.append((k*N+i,k*N+j,(k+1)*N+j,(k+1)*N+i))
F.extend([tuple(range(N-1,-1,-1)),tuple(range((len(profile)-1)*N,len(profile)*N))])
m=bpy.data.meshes.new('Rounded woven mat');m.from_pydata(V,[],F);m.update();bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(m);bm.free();m.update()
o=bpy.data.objects.new('Woven door mat',m);s.collection.objects.link(o);m.materials.append(edge);m.materials.append(top)
uv=m.uv_layers.new(name='Woven planar UV')
for p in m.polygons:
 p.material_index=1 if p.index==len(F)-1 or 3*N<=p.index<4*N else 0
 p.use_smooth=(p.index<len(F)-2)
 for idx in p.loop_indices:
  v=m.vertices[m.loops[idx].vertex_index].co;uv.data[idx].uv=(v.x/.75+.5,v.y/.45+.5)
bpy.context.view_layer.objects.active=o;mo=o.modifiers.new('Face normals','WEIGHTED_NORMAL');bpy.ops.object.modifier_apply(modifier=mo.name)
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.adaptive_threshold=.02;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.dither_intensity=0;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='AgX';s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.30,.34,.4,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.3
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
d=bpy.data.cameras.new('Studio camera');cam=bpy.data.objects.new('Studio camera',d);s.collection.objects.link(cam);s.camera=cam;d.type='ORTHO'
for name,pos,power,size,col in [('Key',(-.6,1.2,1.3),80,.8,(1,.96,.88)),('Fill',(.9,.6,.7),50,.8,(.85,.94,1)),('Rim',(0,-1,1.3),70,.8,(.95,.98,1))]:
 l=bpy.data.lights.new(name,'AREA');l.energy=power;l.shape='DISK';l.size=size;l.color=col;q=bpy.data.objects.new(name,l);s.collection.objects.link(q);q.location=pos;aim(q,(0,0,0))
def camera(pos,target,scale):
 cam.location=pos;aim(cam,target);d.ortho_scale=scale
def render(name,pos,target=(0,0,.02),scale=1.0,res=900):
 camera(pos,target,scale);s.render.resolution_x=s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
camera((.7,1.1,.95),(0,0,.02),1.0);s.render.resolution_x=s.render.resolution_y=900
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('snowhut-door-mat.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('snowhut-door-mat.glb'),use_selection=True,export_format='GLB',export_animations=False)
render('preview.png',(.7,1.1,.95));render('top.png',(0,0,1.6),(0,0,.02),.88);render('side.png',(.8,1.5,.16),(0,0,.02),.95)
render('weave-detail.png',(.22,.4,.5),(0,0,.04),.26,900)
def box(name,loc,dim,ma):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);q=bpy.context.object;q.name=name;q.dimensions=dim;q.data.materials.append(ma)
snow=mat('QA Snow',(.80,.88,.94),.8);wood=mat('QA Warm door',(.32,.19,.11),.6);stone=mat('QA Threshold',(.47,.50,.54),.65)
box('QA Snow ground',(0,0,-.045),(1.25,1.0,.09),snow);box('QA Threshold',(0,-.31,.06),(.92,.17,.12),stone);box('QA Door',(0,-.41,.60),(.83,.09,1.1),wood)
render('qa-door-fit.png',(.95,1.75,1.05),(0,-.10,.32),1.75,960)
print('BUILD_OK',len(o.data.vertices),len(o.data.polygons))
