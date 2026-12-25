import bpy, pathlib,json,math
from mathutils import Vector
P=pathlib.Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
shapes={}
# Original bust test contained these twelve source parts, not all 24.
BUST_ISSUES = [302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 314]
for p in [P/'inputs'/f'issue-{i}.glb' for i in BUST_ISSUES]:
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(p))
    objs=set(bpy.data.objects)-before
    print('ASSET',p.name,[(o.name, list(o.location),list(o.dimensions)) for o in objs],flush=True)
    shapes[p.stem]=[o.name for o in objs if o.type=='MESH']
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Shared camera');cam=bpy.data.objects.new('Shared camera',cd);s.collection.objects.link(cam);cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
def light(name,loc,power,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,0,.65))
light('Key softbox',(-2,3,3),180,3);light('Fill softbox',(2,2,1.5),105,3);light('Edge softbox',(0,-2,2.5),120,2)
s.world=bpy.data.worlds.new('Neutral ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.35,.35,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.45
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=16;s.cycles.use_denoising=False
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True
s.render.resolution_x=s.render.resolution_y=1024;s.render.resolution_percentage=100;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=-.55;s.view_settings.gamma=1;s.render.threads_mode='FIXED';s.render.threads=4
l=bpy.data.objects['LeftEar_Pivot'];r=bpy.data.objects['RightEar_Pivot']
def set_shape(name,key=None):
    o=bpy.data.objects[name]
    blocks=o.data.shape_keys.key_blocks
    for b in blocks:
        if b.name!='Basis':b.value=int(b.name==key)
def setup(ear='none',blink=False,mouth=None):
    l.rotation_euler=tuple(math.radians(v) for v in ((20,35,-10) if ear in ['left','both'] else (0,0,0)))
    r.rotation_euler=tuple(math.radians(v) for v in ((20,-35,10) if ear in ['right','both'] else (0,0,0)))
    for eye in ['CC_Eye_L','CC_Eye_R']:set_shape(eye,'Closed' if blink else None)
    set_shape('CC_Mouth_Forms',mouth)
    bpy.context.view_layer.update()
def render(name,az=0):
    a=math.radians(az);cam.location=(3*math.sin(a),3*math.cos(a),.5);aim(cam,(0,0,.5));s.render.filepath=str(P/(name+'.png'));bpy.ops.render.render(write_still=True)
setup();render('neutral');render('neutral-minus15',-15);render('neutral-plus15',15)
setup(ear='left');render('ear-left')
setup(ear='right');render('ear-right')
setup(ear='both',blink=True,mouth='A');render('both-blink-A')
setup(mouth='A');render('mouth-A')
# diagnostic only: hide muzzle/nose to see the existing mouth layer distinct from occlusion
for n in ['CC_Muzzle_Base','CC_Nose']:bpy.data.objects[n].hide_render=True
render('mouth-A-muzzle-hidden')
print('DONE')
