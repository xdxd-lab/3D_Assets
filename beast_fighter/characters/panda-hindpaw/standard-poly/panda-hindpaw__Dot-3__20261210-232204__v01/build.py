import bpy, bmesh, math, os
from mathutils import Vector
root=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.unit_settings.system='METRIC'
def mat(name,col,rough=.78):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough
 return m
fur=mat('Charcoal fur',(.025,.032,.047))
sole=mat('Warm charcoal sole',(.08,.046,.062))
# +Y toes, flat footfall. Four lobes at the front transition to a long heel.
outline=[(-.040,-.060),(-.053,-.040),(-.056,-.010),(-.060,.022),(-.060,.055),(-.054,.071),(-.042,.076),(-.030,.070),(-.022,.081),(-.008,.085),(.003,.076),(.013,.083),(.026,.082),(.037,.073),(.044,.075),(.054,.069),(.061,.053),(.060,.026),(.053,.004),(.051,-.025),(.043,-.050),(.026,-.066),(0,-.072),(-.022,-.069)]
def mesh(name,rings,matl,depth_bias=0):
 v=[];N=len(outline)
 for rx,ry,z in rings:
  for x,y in outline:
   # Crown is higher over ankle than toe; lower rings are level.
   tail=max(0.0,min(1.0,(.055-y)/.125))
   v.append((x*rx,y*ry,z+tail*depth_bias*(max(0,z-.012)/.050)))
 f=[tuple(range(N-1,-1,-1))]
 for i in range(len(rings)-1):
  for j in range(N):
   k=(j+1)%N;n=i*N
   f.append((n+j,n+k,n+k+N,n+j+N))
 top=len(v)-N
 center=tuple(sum(v[i][k] for i in range(top,top+N))/N for k in range(3))
 pole=len(v);v.append(center)
 for j in range(N):f.append((top+j,top+(j+1)%N,pole))
 m=bpy.data.meshes.new(name);m.from_pydata(v,[],f);m.materials.append(matl)
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(m);bm.free()
 o=bpy.data.objects.new(name,m);s.collection.objects.link(o)
 for poly in m.polygons:poly.use_smooth=len(poly.vertices)!=N
 return o
body=mesh('PandaHindpaw_Fur',[(.90,.91,.008),(1,1,.015),(1,1,.023),(.93,.94,.033),(.74,.75,.041),(.46,.50,.047),(.20,.25,.049)],fur,.018)
pad=mesh('PandaHindpaw_Sole',[(.80,.83,0),(.91,.92,.002),(.94,.95,.007),(.89,.90,.012)],sole)
assets=[body,pad]
for o in assets:o.select_set(True)
bpy.context.view_layer.objects.active=body
bpy.ops.export_scene.gltf(filepath=os.path.join(root,'panda-hindpaw.glb'),export_format='GLB',use_selection=True)
s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.world=bpy.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.11,.15,.20,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.38
target=Vector((0,.004,.025))
def aim(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,w,sz):
 d=bpy.data.lights.new(name,'AREA');d.energy=w;d.shape='DISK';d.size=sz;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o)
light('Key',(-.23,.29,.34),6,.27)
light('Fill',(.25,.20,.19),3,.22)
light('Rim',(.03,-.24,.25),8,.22)
def cam(name,pos):
 d=bpy.data.cameras.new(name);d.type='ORTHO';d.ortho_scale=.195;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=pos;aim(o);return o
a=cam('Front', (0,.46,.155));b=cam('Three Quarter',(.32,.35,.24))
s.camera=a
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'panda-hindpaw.blend'),compress=True)
for c,n in [(a,'front'),(b,'oblique')]:
 s.camera=c;s.render.filepath=os.path.join(root,'preview-'+n+'.png');bpy.ops.render.render(write_still=True)

