import bpy,math,pathlib,json
from mathutils import Vector
P=pathlib.Path(__file__).parent;O=P if not (P/'delivery').is_dir() and (P/'metadata.md').exists() else P/'delivery';O.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
c=bpy.data.collections.new('VISUAL_BUBBLE_LAYERS');s.collection.children.link(c)
# Each tuple: center x,y,z, radii x,y,z. Independent editable bands, no collision geometry.
spec=[
('Lower',(.18,.62,.85),.40,[(-.110,.035,.070,.065,.060,.070),(.076,-.075,.190,.068,.100,.085),(-.030,.090,.318,.068,.085,.065),(.086,.020,.450,.067,.060,.045)]),
('Middle',(.28,.76,.94),.55,[(.095,-.018,.565,.080,.068,.058),(-.075,-.04,.675,.064,.070,.066),(.032,.090,.787,.060,.071,.060),(-.060,-.090,.925,.052,.070,.055)]),
('Upper',(.55,.88,.98),.68,[(-.084,.061,1.057,.052,.046,.051),(.060,-.048,1.191,.046,.042,.050),(-.024,.014,1.314,.036,.038,.041),(.050,.016,1.465,.032,.030,.035)])]
objects=[]
for label,color,alpha,bubbles in spec:
    mat=bpy.data.materials.new('Bubble_'+label+'_Alpha');mat.use_nodes=True
    p=mat.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=.23;p.inputs['Metallic'].default_value=0;p.inputs['Alpha'].default_value=alpha
    p.inputs['Coat Weight'].default_value=.24
    mat.diffuse_color=(*color,alpha);mat.surface_render_method='DITHERED';mat.use_transparency_overlap=True
    v=[];f=[]
    for x,y,z,rx,ry,rz in bubbles:
        k=len(v);v.append((x,y,z-rz))
        for t in (-math.pi/4,0,math.pi/4):
            for i in range(8):
                a=i*math.tau/8;v.append((x+rx*math.cos(t)*math.cos(a),y+ry*math.cos(t)*math.sin(a),z+rz*math.sin(t)))
        top=len(v);v.append((x,y,z+rz))
        for i in range(8):
            q=(i+1)%8;f.append((k,k+1+q,k+1+i))
            for j in range(2):
                a=k+1+j*8+i;b=k+1+j*8+q;f.extend([(a,b,b+8),(a,b+8,a+8)])
            f.append((top,k+17+i,k+17+q))
    m=bpy.data.meshes.new('Bubble_'+label);m.from_pydata(v,[],f);m.update();m.materials.append(mat)
    for poly in m.polygons:poly.use_smooth=True
    o=bpy.data.objects.new('Bubble_'+label,m);c.objects.link(o);o['layer_alpha']=alpha;o['collision']=False
    o['role']='visual-only independent alpha band';objects.append(o)
    m.calc_loop_triangles();print(label,len(m.loop_triangles),flush=True)
s.unit_settings.system='METRIC'
def aim(a,t):a.rotation_euler=(Vector(t)-a.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('QA_Camera');cam=bpy.data.objects.new('QA_Camera',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO';cd.ortho_scale=1.74
def camset(loc):cam.location=loc;aim(cam,(0,0,.75))
def lamp(n,loc,p,size):
    d=bpy.data.lights.new('QA_'+n,'AREA');d.energy=p;d.shape='DISK';d.size=size
    o=bpy.data.objects.new('QA_'+n,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,0,.75))
lamp('Key',(-1.1,1.3,1.65),80,1.1);lamp('Fill',(1.5,.4,1.05),45,1.3);lamp('Rim',(.1,-1.2,1.4),65,.8)
s.world=bpy.data.worlds.new('World');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.22,.27,.35,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.65
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.resolution_x=s.render.resolution_y=960;s.render.resolution_percentage=100;s.render.threads_mode='FIXED';s.render.threads=4;s.view_settings.view_transform='AgX'
def render(n,loc):
    camset(loc);s.render.filepath=str(O/n);bpy.ops.render.render(write_still=True)
camset((1.3,2.5,1.25));bpy.ops.object.select_all(action='DESELECT')
for o in objects:o.select_set(True)
bpy.context.view_layer.objects.active=objects[0];s['collision_policy']='None; never generate colliders from visual meshes'
bpy.ops.wm.save_as_mainfile(filepath=str(O/'ice-lake-bubble-column.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'ice-lake-bubble-column.glb'),use_selection=True,export_format='GLB',export_animations=False,export_yup=True)
render('three-quarter.png',(1.3,2.5,1.25));render('front.png',(0,3,.75));render('side.png',(3,0,.75))
for index,o in enumerate(objects):
    for other in objects:other.hide_render=other!=o
    render('layer-'+o.name.split('_')[-1].lower()+'.png',(1.3,2.5,1.25))
