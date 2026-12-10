import bpy,bmesh,math,os
from mathutils import Vector
root=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.unit_settings.system='METRIC'
def mat(name,col,metal,rough):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=m.diffuse_color;p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 return m
snow=mat('Blue-white packed snow',(.57,.76,.88),0,.76)
frost=mat('Frosted upper edge',(.36,.67,.77),.10,.48)
ice=mat('Glacier cyan fracture',(.065,.31,.46),.19,.32)
deep=mat('Deep slate blue ice',(.031,.13,.25),.18,.46)
pale=mat('Packed clear-blue ice',(.16,.50,.62),.14,.39)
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
# X runs along the deck edge. End profiles are deliberately identical at 0 and 2 m.
top=[(.70,-.115),(-.63,-.115),(-.73,-.055),(-.66,0),(.70,0)]
a=extrude('SnowDeck_WalkableTop',[[(x,y,z) for y,z in top] for x in (0,2)],[snow,frost],lambda i,n:0 if i==4 else 1)
profile=[(.70,-.115),(-.63,-.115),(-.73,-.21),(-.66,-.42),(-.506,-.56),(-.34,-.62),(.70,-.62)]
xs=[0,.25,.54,.83,1.16,1.54,1.77,2]
offsets=[(0,0,0),(0.10,-.008,-.025),(-.025,.055,.03),(.075,-.02,.03),(-.06,.05,-.055),(.083,.047,.022),(.025,-.04,-.028),(0,0,0)]
rows=[]
for k,(x,(oy,oz,stripe)) in enumerate(zip(xs,offsets)):
 ring=[]
 for j,(y,z) in enumerate(profile):
  if j in (2,3,4):
   y-=oy*[.35,1,.65][j-2]
   z+=oz if j!=3 else stripe
  ring.append((x,y,z))
 rows.append(ring)
b=extrude('SnowDeck_LayeredIceEdge',rows,[ice,deep,pale],lambda i,n:1 if i in (0,7*n+1) else (([1,2,0,1,0,1,1][(i-1)%n]+(1 if ((i-1)//n in (2,4) and (i-1)%n==2) else 0))%3))
for o in (a,b):o.select_set(True)
bpy.context.view_layer.objects.active=a
bpy.ops.export_scene.gltf(filepath=os.path.join(root,'snow-arena-deck-edge.glb'),export_format='GLB',use_selection=True)
s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.12,.16,.22,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.5
target=Vector((1,0,-.23))
def aim(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,w,sz):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=sz;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o)
light('Key',(.2,-3.2,2.2),470,2)
light('Fill',(2.6,-2.5,.55),125,1.1)
light('Rim',(1.5,2,2.3),440,1.6)
def cam(name,pos,scale):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=scale;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;aim(o);return o
front=cam('Front | exposed ice',(1,-5,.35),2.45);q=cam('Three Quarter',(3.85,-4.2,2.6),2.80)
s.camera=q
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'snow-arena-deck-edge.blend'),compress=True)
for c,nm in [(front,'front'),(q,'oblique')]:
 s.camera=c;s.render.filepath=os.path.join(root,'preview-'+nm+'.png');bpy.ops.render.render(write_still=True)

