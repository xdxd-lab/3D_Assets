import bpy as b,math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.77):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Sheen Weight'].default_value=.22
 return m
palm=mat('Dusty blueberry palm felt',(.155,.246,.42));toe=mat('Periwinkle toe felt',(.26,.365,.55));pipe=mat('Cloud blue welt',(.40,.56,.67));contact=mat('Uncolored back fabric',(.14,.17,.22));bg=mat('Studio blue graphite',(.076,.089,.13))
parts=[]
def pad(n,N,ctr,rx,ry,h,angle,main=False):
 ring=[(.92,0),(1,.0027),(.989,h*.48),(.775,h*.84),(.37,h)]
 v=[]
 for scale,z in ring:
  for j in range(N):
   t=j*2*math.pi/N;x=rx*math.cos(t);y=ry*math.sin(t)
   if main:
    x*=1+.19*math.sin(t)-.055*math.cos(2*t)
    y-=.007*max(math.sin(t),0)**6
   x,y=(x*math.cos(angle)-y*math.sin(angle),x*math.sin(angle)+y*math.cos(angle))
   v.append((ctr[0]+x*scale,ctr[1]+y*scale,z))
 f=[tuple(range(N))]
 for k in range(len(ring)-1):
  f.extend([(k*N+j,k*N+(j+1)%N,(k+1)*N+(j+1)%N,(k+1)*N+j) for j in range(N)])
 end=N*(len(ring)-1);f.append(tuple(range(end,end+N)))
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 for m in (palm if main else toe,pipe,contact):me.materials.append(m)
 me.polygons[0].material_index=2
 for j in range(1,len(me.polygons)-1):me.polygons[j].use_smooth=True;me.polygons[j].material_index=1 if j<=N else 0
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
pad('Central palm cushion',24,(0,-.026),.055,.043,.018,0,True)
spec=[(-.055,.036,.010,.015,.012,-.42),(-.031,.056,.011,.018,.014,-.22),(-.002,.065,.0115,.020,.015,0),(.027,.061,.0108,.0188,.014,.20),(.053,.043,.0102,.0156,.0125,.40)]
for i,(x,y,rx,ry,h,ang) in enumerate(spec):pad('Toe pad %02d'%(i+1),14,(x,y),rx,ry,h,ang)
root=b.data.objects.new('PAW_pad_install_XY_Z0',None);s.collection.objects.link(root)
for o in parts:o.parent=root
b.ops.mesh.primitive_plane_add(size=10,location=(0,0,-.011));b.context.object.data.materials.append(bg)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(0,.009,.006)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.201
for pos,e,sz in [((-.17,-.20,.24),2.45,.17),((.19,-.01,.16),1.15,.14),((-.01,.20,.19),1.8,.17)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=sz;look(o,ctr)
s.world=b.data.worlds.new('Studio soft fill');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.22,.25,.3,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.45
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8;s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(.115,-.18,.28);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');root.select_set(True)
for o in parts:o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-pads127/'
b.ops.wm.save_as_mainfile(filepath=base+'rescue-bear-paw-pad.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'rescue-bear-paw-pad.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(0,.006,.37)),('oblique',(.115,-.18,.28))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
