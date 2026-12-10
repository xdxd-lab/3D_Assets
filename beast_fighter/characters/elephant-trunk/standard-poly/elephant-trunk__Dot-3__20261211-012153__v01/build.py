import bpy,bmesh,math,os
from mathutils import Vector
from math import sin,cos,pi
root=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,col):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
 p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=m.diffuse_color;p.inputs['Roughness'].default_value=.72
 return m
m0=mat('Elephant | dusk blue',(.10,.25,.36))
m1=mat('Tip | warm gray rose',(.24,.15,.19))
spline=[[(0,0,0),(0,-.050,0),(-.019,-.082,-.090),(.034,-.110,-.124)],[(.034,-.110,-.124),(.087,-.138,-.158),(.132,-.148,-.097),(.112,-.161,-.058)]]
def bez(s,t):
 a,b,c,d=map(Vector,s);u=1-t
 return a*u**3+3*b*u*u*t+3*c*u*t*t+d*t**3,3*(b-a)*u*u+6*(c-b)*u*t+3*(d-c)*t*t
n=20;v=[];f=[]
def ring(p,t,r,ratio=1):
 t=t.normalized();u=t.cross(Vector((0,0,1))).normalized();w=t.cross(u).normalized()
 for j in range(n):
  q=2*pi*j/n
  v.append(tuple(p+u*(r*cos(q))+w*(r*sin(q)*ratio)))
for i in range(21):
 k=min(1,i//10);p,t=bez(spline[k],(i-10*k)/10)
 u=i/20;r=.039*(1-u)**1.4+.015*u+.0014*sin(pi*7*u)*sin(pi*u)
 ring(p,t,r,.90)
p,t=bez(spline[1],1);t.normalize()
ring(p+t*.002,t,.0134,.90);ring(p+t*.0005,t,.010,.90);ring(p-t*.0018,t,.005,.90)
for i in range(23):
 a=i*n;b=a+n
 for j in range(n):
  k=(j+1)%n;f.append((a+j,a+k,b+k,b+j))
f.append(tuple(range(n)));end=len(v)-n;f.append(tuple(range(end,end+n)))
mesh=bpy.data.meshes.new('Elephant trunk | swept curl');mesh.from_pydata(v,[],f);mesh.materials.append(m0);mesh.materials.append(m1)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
o=bpy.data.objects.new('ElephantTrunk_Curved',mesh);s.collection.objects.link(o)
for q in mesh.polygons:
 q.use_smooth=q.index<23*n
 if q.index>=21*n and q.index!=23*n:q.material_index=1
o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.export_scene.gltf(filepath=os.path.join(root,'elephant-trunk.glb'),export_format='GLB',use_selection=True)
s.render.engine='CYCLES';s.cycles.samples=38;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.12,.16,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.4
target=Vector((.060,-.082,-.056))
def aim(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,w,sz):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=sz;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o)
light('Key',(-.16,-.29,.24),5,.23)
light('Fill',(.29,-.23,-.20),2.5,.21)
light('Rim',(.24,.15,.18),8,.19)
def cam(name,pos):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=.260;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;aim(o);return o
a=cam('Front',(.060,-.55,-.056));b=cam('Three Quarter',(.39,-.46,.025))
s.camera=a
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'elephant-trunk.blend'),compress=True)
for c,nm in [(a,'front'),(b,'oblique')]:
 s.camera=c;s.render.filepath=os.path.join(root,'preview-'+nm+'.png');bpy.ops.render.render(write_still=True)

