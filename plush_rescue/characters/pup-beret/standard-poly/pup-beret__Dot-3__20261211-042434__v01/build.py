import bpy as b, math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.78):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r
 return m
felt=mat('Mulberry felt',(.31,.047,.104)); band=mat('Dark mulberry binding',(.083,.020,.044));lining=mat('Warm woven lining',(.37,.17,.1));st=mat('Neutral slate',(.11,.146,.175));plush=mat('Neutral plush test head',(.51,.35,.23));ear=mat('Neutral buff ears',(.293,.155,.079));muzzle=mat('Neutral pale muzzle',(.66,.49,.31));eye=mat('Matte black fabric',(.043,.024,.024))
parts=[]
def profile(n,rows,N,mats,assign):
 v=[]
 for a,c,z,dx,dy,w in rows:
  for j in range(N):
   t=j*2*math.pi/N
   v.append((dx+a*math.cos(t)*(1+w*.48*math.cos(3*t+.8)),dy+c*math.sin(t)*(1+w*.36*math.cos(3*t+.8)),z+w*(.020*math.sin(t+.6)+.008*math.cos(3*t))))
 f=[tuple(range(N))]
 for k in range(len(rows)-1):
  f.extend([(k*N+j,k*N+(j+1)%N,(k+1)*N+(j+1)%N,(k+1)*N+j) for j in range(N)])
 end=N*(len(rows)-1);f.append(tuple(range(end,end+N)))
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 for m in mats:me.materials.append(m)
 for k in range(len(rows)-1):
  for j in range(N):
   poly=me.polygons[1+k*N+j];poly.material_index=assign[k];poly.use_smooth=True
 me.polygons[0].material_index=assign[0];me.polygons[-1].material_index=assign[-1]
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
profile('Beret shell with open lining',[
 (.063,.051,.061,.008,0,.10),(.113,.098,.053,.004,0,.12),(.125,.112,.027,0,0,.08),
 (.128,.115,-.009,0,0,0),(.136,.123,-.009,0,0,0),(.137,.124,.011,0,0,0),
 (.145,.127,.019,.004,0,.10),(.17,.143,.031,.017,.002,.42),(.173,.145,.055,.022,.003,.66),
 (.146,.123,.076,.025,.001,.84),(.106,.091,.089,.024,0,.72),(.052,.040,.094,.022,0,.28),
 ],32,[felt,band,lining],[2,2,2,1,1,1,0,0,0,0,0])
profile('Soft crown stem',[(.010,.009,.091,.025,0,0),(.009,.008,.100,.026,0,0),(.007,.006,.113,.030,0,0),(.004,.004,.116,.032,0,0)],10,[felt],[0,0,0])
root=b.data.objects.new('BERET_headband_datum',None);s.collection.objects.link(root)
root['inner_ring_XY_mm']=[256,230]
for o in parts:o.parent=root
demo=[]
def shape(n,location,scale,m,rot=0):
 b.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=location)
 o=b.context.object;o.name='FIT_DEMO '+n;o.scale=scale;o.rotation_euler.y=rot;o.data.materials.append(m);demo.append(o)
 for q in o.data.polygons:q.use_smooth=True
 o.hide_render=True
shape('head ellipsoid',(0,0,-.068),(.144,.126,.115),plush)
for sign in (-1,1):
 shape('soft ear',(sign*.122,.01,-.100),(.032,.047,.074),ear,-sign*.20)
 shape('eye',(sign*.054,-.120,-.064),(.008,.007,.011),eye)
shape('muzzle',(0,-.108,-.107),(.065,.041,.036),muzzle)
shape('nose',(0,-.146,-.099),(.021,.010,.012),eye)
b.ops.mesh.primitive_plane_add(size=20,location=(0,0,-.235));b.context.object.data.materials.append(st)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=.47
for pos,pow,size in [((-.31,-.45,.48),13,.42),((.43,-.12,.22),8,.41),((.09,.47,.25),14,.44)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=pow;o.data.size=size;look(o,(0,0,.02))
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.22,.26,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.38
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(.37,-.72,.29);look(cam,(.02,0,.048))
b.ops.object.select_all(action='DESELECT')
for o in demo:o.hide_set(True)
root.select_set(True)
for o in parts:o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-beret123/'
b.ops.wm.save_as_mainfile(filepath=base+'pup-beret.blend',compress=True);b.ops.export_scene.gltf(filepath=base+'pup-beret.glb',use_selection=True,export_format='GLB')
for name,pos,ct in [('front',(.02,-.75,.16),(.02,0,.048)),('oblique',(.37,-.72,.29),(.02,0,.048)),('fit',(.31,-.71,.17),(0,0,-.032))]:
 if name=='fit':
  for o in demo:o.hide_render=False
 cam.location=pos;look(cam,ct);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
