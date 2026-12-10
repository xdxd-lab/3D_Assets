import bpy, bmesh, math, os
from mathutils import Vector
from math import sin,cos,pi,sqrt
root=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.unit_settings.system='METRIC'
m=bpy.data.materials.new('Panda eye mark | charcoal violet')
m.diffuse_color=(.026,.022,.038,1);m.use_nodes=True
p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=m.diffuse_color;p.inputs['Roughness'].default_value=.72
# Shared ring cross-section around a true see-through opening. Front is -Y.
n=48
R=.105
v=[];f=[]
def outline(q,t):
 ux,uz=cos(q),sin(q)
 ix,iz=.0155*ux,.013*uz+.008
 ox=.036*ux*(1-.15*uz)
 oz=.044*uz-.003
 x=ix+(ox-ix)*t;z=iz+(oz-iz)*t
 a=-23*pi/180
 return (x*cos(a)-z*sin(a),x*sin(a)+z*cos(a))
# five front rings, edge bevels, matching concave rear surface
levels=[(0,-.0010),(.10,-.0026),(.28,-.0034),(.63,-.0037),(.89,-.0026),(1,-.0008),(.94,0),(.64,0),(.28,0),(.07,0)]
for t,h in levels:
 for j in range(n):
  x,z=outline(2*pi*j/n,t)
  v.append((x,R-sqrt(R*R-x*x-z*z)+h,z))
for ring in range(len(levels)):
 a=ring*n;b=((ring+1)%len(levels))*n
 for j in range(n):
  k=(j+1)%n;f.append((a+j,a+k,b+k,b+j))
me=bpy.data.meshes.new('Curved eye patch')
me.from_pydata(v,[],f);me.materials.append(m);me.update()
bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
o=bpy.data.objects.new('PandaEyeMark_Patch',me);s.collection.objects.link(o)
for face in me.polygons:face.use_smooth=True
o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.export_scene.gltf(filepath=os.path.join(root,'panda-eye-mark.glb'),export_format='GLB',use_selection=True)
s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.38,.46,.55,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.4
target=Vector((0,.004,-.001))
def aim(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,w,sz):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=sz;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o)
light('Key',(-.14,-.21,.16),2,.15)
light('Fill',(.14,-.10,-.10),.8,.10)
light('Rim',(.11,.15,.14),3,.12)
def cam(name,pos):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=.113;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;aim(o);return o
a=cam('Front',(0,-.34,-.001));b=cam('Three Quarter',(.20,-.27,.058))
s.camera=a
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'panda-eye-mark.blend'),compress=True)
for c,n in [(a,'front'),(b,'oblique')]:
 s.camera=c;s.render.filepath=os.path.join(root,'preview-'+n+'.png');bpy.ops.render.render(write_still=True)

