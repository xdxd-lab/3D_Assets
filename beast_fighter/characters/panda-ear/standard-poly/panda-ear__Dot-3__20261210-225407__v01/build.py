import bpy, math, os
from mathutils import Vector
from math import sin, cos, pi
root=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.unit_settings.system='METRIC'
def mat(name,col,rough):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough
 return m
shell=mat('Charcoal | outer fur',(0.026,0.033,0.044),.72)
inner=mat('Warm plum | inner pad',(0.24,0.125,0.16),.83)
def form(name,width,height,zc,depth,front,N,R,material):
 # closed radial surface, local shared origin at ear root
 vs=[(0,front(0),zc)];fs=[]
 for i in range(1,R+1):
  r=i/R
  for j in range(N):
   q=2*pi*j/N
   x=width*r*cos(q)*(1+.19*r*sin(q));z=zc+height*r*sin(q)
   vs.append((x,front(r),z))
 for j in range(N):fs.append((0,1+j,1+(j+1)%N))
 for i in range(R-1):
  a=1+i*N;b=a+N
  for j in range(N):
   k=(j+1)%N;fs.append((a+j,b+j,b+k,a+k))
 rim=1+(R-1)*N;back=len(vs)
 for j in range(N):
  q=2*pi*j/N
  vs.append((width*.83*cos(q)*(1+.14*sin(q)),depth,zc+height*.83*sin(q)))
 for j in range(N):
  k=(j+1)%N;fs.append((rim+j,back+j,back+k,rim+k))
 pole=len(vs);vs.append((0,depth+.007,zc))
 for j in range(N):fs.append((back+j,pole,back+(j+1)%N))
 # choose exterior normals via edit-mode recalc
 m=bpy.data.meshes.new(name);m.from_pydata(vs,[],fs);m.materials.append(material);m.update()
 o=bpy.data.objects.new(name,m);s.collection.objects.link(o)
 bpy.context.view_layer.objects.active=o;o.select_set(True)
 bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
 o.select_set(False)
 for f in m.polygons:f.use_smooth=True
 return o
outer=form('PandaEar_OuterShell',.064,.065,.065,.022,lambda r:-.006-.026*sin(pi*r*.78)**2+.011*r**8,32,5,shell)
insert=form('PandaEar_InnerInsert',.038,.039,.072,-.013,lambda r:-.026-.010*r*r+.003*r**8,24,4,inner)
asset=[outer,insert]
for o in asset:o.select_set(True)
bpy.context.view_layer.objects.active=outer
bpy.ops.export_scene.gltf(filepath=os.path.join(root,'panda-ear.glb'),export_format='GLB',use_selection=True)
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False
s.render.resolution_x=720;s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.threads_mode='FIXED';s.render.threads=8
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.12,.15,.21,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.4
target=Vector((0,0,.065))
def aim(obj,t):obj.rotation_euler=(Vector(t)-obj.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,w,size):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o,target)
light('Key',(-.26,-.30,.33),12,.27)
light('Fill',(.28,-.18,.18),7,.24)
light('Rim',(.10,.22,.24),16,.22)
def cam(name,pos):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=.172;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;aim(o,target);return o
a=cam('Preview Front',(0,-.48,.065));b=cam('Preview Three Quarter',(.24,-.43,.16));s.camera=a
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'panda-ear.blend'))
for c,n in [(a,'preview-front'),(b,'preview-oblique')]:
 s.camera=c;s.render.filepath=os.path.join(root,n+'.png');bpy.ops.render.render(write_still=True)

