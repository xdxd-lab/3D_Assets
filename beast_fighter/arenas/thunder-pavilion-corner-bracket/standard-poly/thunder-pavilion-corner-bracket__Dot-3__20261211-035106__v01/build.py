import bpy as b, math
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC'
def mat(n,c,r=.43,metal=0):
 m=b.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=metal
 return m
wood=mat('Indigo lacquered wood',(.052,.071,.133))
bottom=mat('Independent turquoise underside',(.028,.33,.293),.30)
brass=mat('Warm bronze studs',(.35,.19,.065),.3,.62)
chamfer=mat('Blue corner bead',(.105,.156,.27))
floor=mat('Neutral studio',(.12,.143,.183))
parts=[]
def mesh(n,v,f,mi):
 me=b.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
 o=b.data.objects.new(n,me);s.collection.objects.link(o);parts.append(o)
 for m in (wood,bottom,brass,chamfer):me.materials.append(m)
 for i,j in mi.items():me.polygons[i].material_index=j
 b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
 return o
def arm(swap):
 p=[(.11,0),(.60,0),(.60,-.047),(.549,-.079),(.481,-.079),(.415,-.111),(.361,-.111),(.295,-.162),(.231,-.188),(.181,-.260),(.11,-.297)]
 n=len(p)
 def xyz(x,y,z):return (y,x,z) if swap else (x,y,z)
 v=[xyz(x,y,z) for y in (-.103,.103) for x,z in p]
 f=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
 mesh('Beam seat '+('Y' if swap else 'X'),v,f,{i+2:1 for i in range(2,n-1)})
def ringblock():
 stations=[(0,.11),(-.295,.11),(-.326,.092),(-.36,.072),(-.379,.055)]
 v=[(a*w,c*w,z) for z,w in stations for a,c in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 f=[(0,1,2,3)]+[(j*4+i,j*4+(i+1)%4,(j+1)*4+(i+1)%4,(j+1)*4+i) for j in range(len(stations)-1) for i in range(4)]+[(16,17,18,19)]
 mesh('Corner keystone',v,f,{**{i:3 for i in range(5,9)},**{i:1 for i in range(9,18)}})
arm(False);arm(True);ringblock()
for i,(x,z,r) in enumerate([(.205,-.111,.021),(.269,-.09,.016),(.35,-.073,.014),(.465,-.046,.012)]):
 for swap in (False,True):
  for side in (-1,1):
   a=side*.104
   b.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=4,radius=1,location=(a,x,z) if swap else (x,a,z))
   o=b.context.object;o.name='Bronze inlay %d'%(i+1);o.scale=(.009,r,r) if swap else (r,.009,r);o.data.materials.append(brass)
   parts.append(o);o.select_set(False)
root=b.data.objects.new('BRACKET_90deg_beam_datum',None);s.collection.objects.link(root)
root['mount_plane_Z']=0.;root['beam_seat_width_m']=.206
for o in parts:o.parent=root
b.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.92));b.context.object.data.materials.append(floor)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
ctr=(.18,.18,-.13)
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=1.14
for pos,e,r in [((1.0,-1.3,.84),86,1.1),((-.5,1.15,.63),62,1.0),((1.05,1.35,-.65),55,.75)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=e;o.data.size=r;look(o,ctr)
s.world=b.data.worlds.new('Soft ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.18,.22,.27,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.43
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
cam.location=(1.3,1.55,-.58);look(cam,ctr)
b.ops.object.select_all(action='DESELECT');root.select_set(True)
for o in parts:o.select_set(True)
b.context.view_layer.objects.active=root
base='/tmp/dot3-bracket121/'
b.ops.wm.save_as_mainfile(filepath=base+'thunder-pavilion-corner-bracket.blend',compress=True)
b.ops.export_scene.gltf(filepath=base+'thunder-pavilion-corner-bracket.glb',use_selection=True,export_format='GLB')
for name,pos in [('front',(.18,-2.0,.38)),('oblique',(1.30,1.55,-.58))]:
 cam.location=pos;look(cam,ctr);s.render.filepath=base+'raw-'+name+'.png';b.ops.render.render(write_still=True)
