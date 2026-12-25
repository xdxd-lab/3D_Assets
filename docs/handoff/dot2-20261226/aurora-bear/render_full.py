import bpy, pathlib,json,math
from mathutils import Vector
P=pathlib.Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
shapes={}
for p in sorted((P/'inputs').glob('*.glb')):
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(p))
    objs=set(bpy.data.objects)-before
    print('ASSET',p.name,[(o.name, list(o.location),list(o.dimensions)) for o in objs],flush=True)
    shapes[p.stem]=[o.name for o in objs if o.type=='MESH']
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Shared camera');cam=bpy.data.objects.new('Shared camera',cd);s.collection.objects.link(cam);cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
def light(name,loc,power,size,color):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,0,.75))
light('Key softbox',(-1.8,2,2.8),88,3.5,(1,.99,.96));light('Fill softbox',(1.5,2,1.25),48,3,(.90,.96,1));light('Edge softbox',(0,-1.7,2.2),58,2.8,(.94,.97,1))
s.world=bpy.data.worlds.new('Neutral ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.2
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True
s.render.resolution_x=s.render.resolution_y=1024;s.render.resolution_percentage=100;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1;s.render.threads_mode='FIXED';s.render.threads=4

from mathutils import Matrix
assert len(shapes)==24
def roots(i):
    out=set()
    for n in shapes['issue-'+str(i)]:
        a=bpy.data.objects[n]
        while a.parent:a=a.parent
        out.add(a)
    return out
def transform(ids,point,axis,deg):
    T=Matrix.Translation(Vector(point))@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-Vector(point))
    for i in ids:
        for o in roots(i):o.matrix_world=T@o.matrix_world
    bpy.context.view_layer.update()
def weight(name,key,w):
    blocks=bpy.data.objects[name].data.shape_keys.key_blocks
    assert key in blocks
    blocks[key].value=w
def render(name,az=0):
    a=math.radians(az);cam.location=(3*math.sin(a),3*math.cos(a),.5);aim(cam,(0,0,.5));s.render.filepath=str(P/(name+'.png'));bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update()
pts=[(o.matrix_world@v.co) for o in bpy.context.scene.objects if o.type=='MESH' for v in o.data.vertices]
assert abs(min(p.z for p in pts))<1e-6
nose=bpy.data.objects['AB_Nose'];sniff=nose.data.shape_keys.key_blocks['Sniff'];base=nose.data.shape_keys.key_blocks[0]
delta=[nose.matrix_world.to_3x3()@(a.co-b.co) for a,b in zip(sniff.data,base.data)]
print('SNIFF',max(d.y for d in delta),max(d.length for d in delta),flush=True)
assert .0029 < max(d.y for d in delta) < .0031
render('full-neutral');render('full-plus15',15)
# Distal chain first, shoulder second. Foot stays on ground. Head and facial layers move as a group.
transform([339],(-.25,0,.27),'Y',8)
transform([341,339],(-.235,0,.40),'Y',55)
transform([342,341,339],(-.19,0,.57),'Y',33)
transform([338,340,343],(.19,0,.57),'Y',-10)
weight('AB_Paw_L','Open',1);weight('AB_Neck_Joint','TurnLeft',1)
transform([327,329,331,332,330,335,337,334,336,333],(0,0,.65),'Z',15)
weight('AB_Mouth_Forms','Smile',.625);weight('AB_Mouth_Forms','A',.375);weight('AB_Nose','Sniff',1)
weight('AB_Brow_L','Raised',.5);weight('AB_Brow_R','Raised',.5)
render('full-gesture',0)
print('COMPLETE',len(shapes),len(pts),min(p.z for p in pts),flush=True)
