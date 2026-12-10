import bpy, math
from mathutils import Vector
b=bpy
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC'
assets=[]
def mat(name,c,metal=0):
 m=b.data.materials.new(name); m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=.54;p.inputs['Metallic'].default_value=metal
 return m
wood=mat('Smoked oak',(.18,.074,.038)); trim=mat('Dark bronze',(.25,.13,.052),.55); end=mat('Endgrain',(.28,.124,.057)); floor=mat('Studio grey',(.104,.12,.145))
def mesh(name,v,f,mats):
 me=b.data.meshes.new(name);me.from_pydata(v,[],f);me.update()
 ob=b.data.objects.new(name,me);s.collection.objects.link(ob)
 for m in mats:me.materials.append(m)
 b.context.view_layer.objects.active=ob;ob.select_set(True);b.ops.object.mode_set(mode='EDIT');b.ops.mesh.select_all(action='SELECT');b.ops.mesh.normals_make_consistent(inside=False);b.ops.object.mode_set(mode='OBJECT');ob.select_set(False);assets.append(ob);return ob
def box(n,loc,dim,m):
 b.ops.mesh.primitive_cube_add(size=1,location=loc);o=b.context.object;o.name=n;o.dimensions=dim;b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m);assets.append(o);o.select_set(False);return o
R=.45;Z=.65
xs=[R*math.sin(math.radians(a)) for a in range(-48,49,8)]
for y in [-.31,.31]:
 profile=[(-.365,.095),(.365,.095),(.365,.348)]+[(x,Z-math.sqrt(R*R-x*x)) for x in xs[::-1]]+[(-.365,.348)]
 n=len(profile)
 o=mesh(('Front' if y<0 else 'Rear')+' concave saddle',[(x,y+dy,z) for dy in (-.07,.07) for x,z in profile],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],[wood,end])
 o.data.polygons[0].material_index=1;o.data.polygons[1].material_index=1
 box('Ground skid', (0,y,.0475),(.85,.21,.095),wood)
 for x in [-.314,.314]:
  box('Outer bronze strap',(x,y,.052),(.064,.218,.075),trim)
for x in [-.235,.235]:
 box('Longitudinal stretcher',(x,0,.104),(.103,.49,.082),wood)
root=b.data.objects.new('CRADLE_origin_ground_center',None);s.collection.objects.link(root)
for o in assets:o.parent=root
root['design_drum_radius_m']=R;root['design_axis_center_z_m']=Z;root['design_drum_axis']='Y'
box('Studio ground',(0,0,-.04),(100,100,.08),floor);assets.pop()
def look(o,v):o.rotation_euler=(Vector(v)-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=1.3
for loc,power,size in [((-.9,-1.7,2.4),125,1.4),((1.55,-.28,1.35),75,1.1),((.1,1.65,2),150,1.3)]:
 b.ops.object.light_add(type='AREA',location=loc);l=b.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=size;look(l,(0,0,.15))
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.22,.29,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.37
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=8
s.render.resolution_x=s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
cam.location=(1.20,-1.65,1.05);look(cam,(0,0,.145))
b.ops.object.select_all(action='DESELECT')
root.select_set(True)
for o in assets:o.select_set(True)
b.context.view_layer.objects.active=root
b.ops.wm.save_as_mainfile(filepath='/tmp/dot3-cradle117/thunder-drum-cradle.blend',compress=True)
b.ops.export_scene.gltf(filepath='/tmp/dot3-cradle117/thunder-drum-cradle.glb',use_selection=True,export_format='GLB')
for name,loc in [('front',(0,-2.0,.66)),('oblique',(1.20,-1.65,1.05))]:
 cam.location=loc;look(cam,(0,0,.145));s.render.filepath=f'/tmp/dot3-cradle117/raw-{name}.png';b.ops.render.render(write_still=True)
