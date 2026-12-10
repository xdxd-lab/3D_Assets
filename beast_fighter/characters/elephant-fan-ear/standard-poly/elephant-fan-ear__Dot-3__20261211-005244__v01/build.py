import bpy,bmesh,math,os
from mathutils import Vector
n=48;root=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,col):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
 p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=m.diffuse_color;p.inputs['Roughness'].default_value=.76
 return m
m0=mat('Outer ear | slate blue',(.095,.22,.32))
m1=mat('Inner ear | muted rose',(.35,.145,.20))
# The flat-ish vertical root line at X=0 is the hinge, not the visual center.
outline=[(0,.023),(.028,.077),(.083,.108),(.140,.105),(.179,.072),(.193,.023),(.180,-.029),(.143,-.072),(.099,-.084),(.055,-.066),(.021,-.035),(0,-.019),(0,0)]
def path(i):
 k,u=divmod(i*len(outline)/n,1);k=int(k)
 a,b,c,d=[outline[(k+j)%len(outline)] for j in (-1,0,1,2)]
 p=[.5*(2*b[j]+(-a[j]+c[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u*u+(-a[j]+3*b[j]-3*c[j]+d[j])*u*u*u) for j in range(2)]
 return max(0,p[0]),p[1]
center=(.098,.010)
def neutral(x,z):return .19*x+.68*x*x-.24*z*(x/.193)
def spread(x):return .66+.34*math.sin(math.pi*min(.193,x)/.193)
def surface(x,z,offset):return neutral(x,z)+offset*spread(x)
v=[];f=[]
rings=[(.26,-.007),(.55,-.009),(.74,-.010),(.81,-.012),(.94,-.010),(1,-.001),(1,.002),(.91,.009),(.54,.012)]
for k,h in rings:
 for i in range(n):
  x,z=path(i);x=center[0]+(x-center[0])*k;z=center[1]+(z-center[1])*k
  v.append((x,surface(x,z,h),z))
for i in range(len(rings)-1):
 for j in range(n):
  a=i*n;b=a+n;k=(j+1)%n;f.append((a+j,a+k,b+k,b+j))
for off,h in [(0,-.006),((len(rings)-1)*n,.013)]:
 p=len(v);x,z=center;v.append((x,surface(x,z,h),z))
 for j in range(n):f.append((off+j,off+(j+1)%n,p))
mesh=bpy.data.meshes.new('Elephant ear | fan profile');mesh.from_pydata(v,[],f);mesh.materials.append(m0);mesh.materials.append(m1)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
o=bpy.data.objects.new('ElephantFanEar_Panel',mesh);s.collection.objects.link(o)
for p in mesh.polygons:
 p.use_smooth=True
 if p.index<3*n or 8*n<=p.index<9*n:p.material_index=1
o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.export_scene.gltf(filepath=os.path.join(root,'elephant-fan-ear.glb'),export_format='GLB',use_selection=True)
s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.12,.16,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.4
target=Vector((.098,.021,.012))
def aim(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,w,sz):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=sz;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o)
light('Key',(-.16,-.29,.29),6,.23)
light('Fill',(.29,-.23,-.17),2.5,.21)
light('Rim',(.31,.25,.24),9,.19)
def cam(name,pos):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=.245;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;aim(o);return o
a=cam('Front',(.098,-.50,.012));b=cam('Three Quarter',(-.23,-.39,.12))
s.camera=a
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'elephant-fan-ear.blend'),compress=True)
for c,nm in [(a,'front'),(b,'oblique')]:
 s.camera=c;s.render.filepath=os.path.join(root,'preview-'+nm+'.png');bpy.ops.render.render(write_still=True)

