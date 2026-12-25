import bpy,math,os,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import sin,cos,pi
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
def imp(f):
 bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));return [o for o in bpy.context.selected_objects if o.type=='MESH']
head=imp('custard-courier-head.glb')[0]
H=BVHTree.FromPolygons([head.matrix_world@v.co for v in head.data.vertices],[tuple(p.vertices) for p in head.data.polygons])
def surface(x,z):
 p,*_=H.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
 if p is None:raise ValueError((x,z))
 return p.y
def lin(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
rgb=tuple(lin(int(c,16)/255) for c in ('D9','84','77'))
N=28
def cheek(sign,side):
 cx=sign*.139;cz=.740;pivot=Vector((cx,surface(cx,cz)+.0035,cz))
 verts=[];alpha=[];faces=[]
 for r,a in [(0,.58),(.30,.53),(.63,.24),(1.,0.)]:
  for j in range(1 if r==0 else N):
   t=2*pi*j/N;x=cx+.034*r*cos(t);z=cz+.0165*r*sin(t)
   verts.append(Vector((x,surface(x,z)+.0035,z))-pivot);alpha.append(a)
 for j in range(N):faces.append((0,1+(j+1)%N,1+j))
 for k in range(2):
  a=1+k*N;b=a+N
  for j in range(N):faces.extend([(a+j,a+(j+1)%N,b+j),(a+(j+1)%N,b+(j+1)%N,b+j)])
 m=bpy.data.meshes.new('Cheek_'+side);m.from_pydata(verts,[],faces);m.update()
 import bmesh
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
 # Force front-facing normals (+Y). Decal deliberately open, not a closed opaque object.
 if sum(p.normal.y for p in m.polygons)<0:
  bm=bmesh.new();bm.from_mesh(m);bmesh.ops.reverse_faces(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
 for p in m.polygons:p.use_smooth=True
 c=m.color_attributes.new(name='BlushRGBA',type='FLOAT_COLOR',domain='POINT')
 for i,a in enumerate(alpha):c.data[i].color=(*rgb,a)
 m.color_attributes.active_color=c
 o=bpy.data.objects.new('CC_Cheek_'+side,m);bpy.context.collection.objects.link(o);o.location=pivot;o.visible_shadow=False
 mat=bpy.data.materials.new('Blush_'+side);mat.use_nodes=True;mat.surface_render_method='BLENDED'
 n=mat.node_tree.nodes.new('ShaderNodeVertexColor');n.layer_name='BlushRGBA';bs=mat.node_tree.nodes.get('Principled BSDF')
 mat.node_tree.links.new(n.outputs['Color'],bs.inputs['Base Color']);mat.node_tree.links.new(n.outputs['Alpha'],bs.inputs['Alpha'])
 bs.inputs['Roughness'].default_value=.9;bs.inputs['Specular IOR Level'].default_value=.15
 m.materials.append(mat);return o
left=cheek(-1,'L');right=cheek(1,'R');bpy.data.objects.remove(head,do_unlink=True)
s=bpy.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=160;s.cycles.adaptive_threshold=.012;s.render.film_transparent=True;s.render.dither_intensity=0
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Layer camera');cam=bpy.data.objects.new('Layer camera',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
for name,pos,power,size,color in [('Key',(-1.8,2,2.8),115,3.5,(1,.96,.90)),('Fill',(1.5,2,1.25),66,3,(.88,.94,1)),('Rim',(0,-1.7,2.2),72,2.8,(1,.95,.9))]:
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;l=bpy.data.objects.new(name,d);s.collection.objects.link(l);l.location=pos;aim(l,(0,0,.75))
def render(name,res):
 s.render.resolution_x=res;s.render.resolution_y=res;s.render.resolution_percentage=100;s.render.filepath=os.path.abspath(name);bpy.ops.render.render(write_still=True)
bpy.ops.object.select_all(action='DESELECT');left.select_set(True);right.select_set(True);bpy.context.view_layer.objects.active=left;s.render.resolution_x=2048;s.render.resolution_y=2048
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('custard-courier-cheeks.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.abspath('custard-courier-cheeks.glb'),use_selection=True,export_format='GLB')
render('cheeks-front.png',2048);right.hide_render=True;render('cheek-l-front.png',2048);right.hide_render=False;left.hide_render=True;render('cheek-r-front.png',2048);left.hide_render=False
for deg in (-15,15):
 rad=math.radians(deg);cam.location=(3*sin(rad),3*cos(rad),.5);aim(cam,(0,0,.5));render('cheeks-yaw-'+str(deg)+'.png',768)
cam.location=(0,3,.5);aim(cam,(0,0,.5))
for suffix in ('head','eye-l','eye-r','brow-l','brow-r','ear-l','ear-r','muzzle'):imp('custard-courier-'+suffix+'.glb')
mouth=imp('custard-courier-mouth.glb')[0];mouth.data.shape_keys.key_blocks['Smile'].value=1
original={o.name:[list(v.color) for v in o.data.color_attributes['BlushRGBA'].data] for o in (left,right)}
def opacity(o,scale):
 for v,c in zip(o.data.color_attributes['BlushRGBA'].data,original[o.name]):v.color=(*c[:3],c[3]*scale)
for a,b,label in [(0,0,'off'),(1,0,'left'),(0,1,'right'),(.5,.5,'half'),(1,1,'both')]:
 opacity(left,a);opacity(right,b);render('qa-face-cheeks-'+label+'.png',768)
print('BUILD_OK',[(o.name,len(o.data.vertices),len(o.data.polygons),list(o.location)) for o in (left,right)])
