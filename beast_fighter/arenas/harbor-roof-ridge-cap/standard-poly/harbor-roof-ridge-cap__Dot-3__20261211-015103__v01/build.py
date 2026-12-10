import bpy,bmesh,math,os
from mathutils import Vector
root=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,col,metal,rough):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=m.diffuse_color;p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 return m
teal=mat('Harbor teal enamel',(.048,.24,.28),.36,.37)
gold=mat('Brushed bronze trim',(.42,.245,.085),.62,.36)
slate=mat('Slate dark underside',(.044,.075,.099),.32,.52)
def extrude(name,sections,mats,choose):
 N=len(sections[0]);v=sum(sections,[]);f=[tuple(range(N-1,-1,-1))]
 for i in range(len(sections)-1):
  a=i*N;b=a+N
  for j in range(N):
   k=(j+1)%N;f.append((a+j,a+k,b+k,b+j))
 f.append(tuple(range(len(v)-N,len(v))))
 me=bpy.data.meshes.new(name);me.from_pydata(v,[],f)
 for m in mats:me.materials.append(m)
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
 o=bpy.data.objects.new(name,me);s.collection.objects.link(o)
 for f in me.polygons:f.material_index=choose(f.index,N)
 return o
# Y,Z cross section. Inner roof slopes have rise/run 0.60, with 4mm clearance.
shell=[(-.22,.008),(-.224,.019),(-.212,.034),(-.035,.146),(-.014,.158),(0,.162),(.014,.158),(.035,.146),(.212,.034),(.224,.019),(.22,.008),(.204,.0136),(0,.136),(-.204,.0136)]
def shellrow(x,sy,sz):return [(x,y*sy,z*sz) for y,z in shell]
shellrows=[shellrow(x,sy,sz) for x,sy,sz in [(-.42,.99,.99),(-.40,1,1),(-.36,1,1),(.31,1,1),(.36,1.025,1.03),(.391,1.025,1.03),(.40,1,1)]]
def surf(i,n):
 if i==0:return 2
 row,edge=divmod(i-1,n)
 if row==4 or edge in (1,8):return 1
 return 2 if edge>=10 else 0
o=extrude('HarborRidgeCap_Saddle',shellrows,[teal,gold,slate],surf)
# Standalone removable terminal plate. Its inner face starts exactly at the end plane.
cover=[(-.218,.010),(-.213,.027),(-.020,.150),(0,.156),(.020,.150),(.213,.027),(.218,.010),(.202,.004),(-.202,.004)]
def caprow(x,sy,sz):return [(x,y*sy,z*sz) for y,z in cover]
c=extrude('HarborRidgeCap_EndPlate',[caprow(x,a,b) for x,a,b in [(.400,1,1),(.419,1.022,1.025),(.433,1,1),(.438,.94,.94)]],[teal,gold],lambda i,n:0 if i in (0,3*n+1) else 1)
for a in (o,c):a.select_set(True)
bpy.context.view_layer.objects.active=o
bpy.ops.export_scene.gltf(filepath=os.path.join(root,'harbor-roof-ridge-cap.glb'),export_format='GLB',use_selection=True)
s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.13,.18,.25,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.55
target=Vector((0,0,.076))
def aim(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,w,sz):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=sz;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o)
light('Key',(.55,-.75,1.2),85,.75)
light('Fill',(-.8,-.6,.5),40,.63)
light('Rim',(.25,.7,1.1),110,.65)
def cam(name,pos,scale):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=scale;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;aim(o);return o
a=cam('Front | roof cross section',(-1.7,0,.076),.540);b=cam('Three Quarter | finished end',(1.02,-1.14,.70),1.045)
s.camera=a
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'harbor-roof-ridge-cap.blend'),compress=True)
for c,nm in [(a,'front'),(b,'oblique')]:
 bpy.data.objects['HarborRidgeCap_EndPlate'].hide_render=(nm=='front')
 s.camera=c;s.render.filepath=os.path.join(root,'preview-'+nm+'.png');bpy.ops.render.render(write_still=True)

