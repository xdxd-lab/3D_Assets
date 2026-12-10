import bpy,bmesh,math,os
from mathutils import Vector
R=.145;n=48
root=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,col,rough):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
 p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=m.diffuse_color;p.inputs['Roughness'].default_value=rough
 return m
main=mat('Dusty blue | woven panel',(.105,.275,.36),.75)
rim=mat('Soft pale mint | binding',(.32,.56,.48),.65)
# Neck has a shallow scoop; shoulders taper to a broad, rounded bottom.
outline=[(0,.057),(.039,.062),(.080,.079),(.094,.054),(.089,-.014),(.070,-.067),(.035,-.087),(0,-.092),(-.035,-.087),(-.070,-.067),(-.089,-.014),(-.094,.054),(-.080,.079),(-.039,.062)]
def path(i):
 k,u=divmod(i*len(outline)/n,1);k=int(k)
 a,b,c,d=[outline[(k+j)%len(outline)] for j in (-1,0,1,2)]
 return tuple(.5*(2*b[j]+(-a[j]+c[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u*u+(-a[j]+3*b[j]-3*c[j]+d[j])*u*u*u) for j in range(2))
def back(x,z):return R-math.sqrt(R*R-x*x)+.35*z*z
v=[];f=[]
rings=[(.27,-.004),(.60,-.004),(.86,-.004),(.92,-.004),(.98,-.0034),(1,-.0016),(.99,0),(.68,0),(.29,0)]
for k,h in rings:
 for i in range(n):
  x,z=path(i);x*=k;z*=k
  v.append((x,back(x,z)+h,z))
for i in range(len(rings)-1):
 for j in range(n):
  a=i*n;b=a+n;k=(j+1)%n;f.append((a+j,a+k,b+k,b+j))
for off,y in [(0,-.004),((len(rings)-1)*n,0)]:
 p=len(v);v.append((0,y,0))
 for j in range(n):f.append((off+j,off+(j+1)%n,p))
mesh=bpy.data.meshes.new('Elephant bib | curved shell')
mesh.from_pydata(v,[],f);mesh.materials.append(main);mesh.materials.append(rim)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
o=bpy.data.objects.new('ElephantBib_Panel',mesh);s.collection.objects.link(o)
for p in mesh.polygons:
 p.use_smooth=True
 if n*3<=p.index<n*6:p.material_index=1
o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.export_scene.gltf(filepath=os.path.join(root,'elephant-bib.glb'),export_format='GLB',use_selection=True)
s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.12,.16,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.4
target=Vector((0,.01,-.005))
def aim(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,w,sz):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=sz;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o)
light('Key',(-.26,-.29,.28),8,.24)
light('Fill',(.18,-.22,-.17),3,.20)
light('Rim',(.12,.24,.22),10,.19)
def cam(name,pos):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=.232;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;aim(o);return o
a=cam('Front',(0,-.50,-.005));b=cam('Three Quarter',(.32,-.40,.105))
s.camera=a
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'elephant-bib.blend'),compress=True)
for c,nm in [(a,'front'),(b,'oblique')]:
 s.camera=c;s.render.filepath=os.path.join(root,'preview-'+nm+'.png');bpy.ops.render.render(write_still=True)

