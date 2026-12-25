import bpy, math, pathlib,json
from mathutils import Vector
from collections import Counter
from bpy_extras.object_utils import world_to_camera_view
P=pathlib.Path(__file__).parent; O=P/'delivery'
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
def rgba(h):
    v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,h):
    m=bpy.data.materials.new(name);m.diffuse_color=rgba(h);m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=rgba(h);bs.inputs['Roughness'].default_value=.87;bs.inputs['Sheen Weight'].default_value=.2
    return m
m=mat('Apricot plush with cream gradient','E5BA70')
nt=m.node_tree;vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='COLOR_0';nt.links.new(vc.outputs['Color'],nt.nodes.get('Principled BSDF').inputs['Base Color'])
gray=mat('QA neutral torso','959BA1');gray2=mat('QA forearm proxy','B7BDC4')
root=Vector((-.18,0,.57)); elbow=Vector((-.225,0,.40)); v=elbow-root
L=v.length;axis=v.normalized();side=Vector((-axis.z,0,axis.x));front=Vector((0,1,0))
# Parameterized rounded plush capsule: center at shoulder and elbow as exact joint anchors,
# 25 mm or more of material beyond both anchors. Width is full nominal shoulder .116 m.
# Hidden root cap t < 0 plus broad inner half near shoulder to cross torso frame.
controls=[(-.025,.025,.027),(-.015,.044,.039),(0,.058,.047),(.023,.060,.049),(.055,.055,.047),(.088,.052,.045),(.122,.048,.043),(.151,.046,.041),(L,.043,.038),(L+.014,.032,.030),(L+.025,.015,.016)]
N=20;R=18
def sample(i):
    q=i/(R-1)*(len(controls)-1); k=min(int(q),len(controls)-2); u=q-k
    return [(1-u)*a+u*b for a,b in zip(controls[k],controls[k+1])]
verts=[];faces=[]
for i in range(R):
    d,rw,rd=sample(i)
    for k in range(N):
        a=2*math.pi*k/N
        # asymmetric soft plush volume (front is +Y); no hard edges or clothing marks.
        p=axis*d+side*(rw*math.cos(a))+front*(rd*math.sin(a))
        verts.append(tuple(p))
for i in range(R-1):
    for k in range(N):
        q=(k+1)%N;faces.append((i*N+k,i*N+q,(i+1)*N+q,(i+1)*N+k))
top=len(verts);verts.append(tuple(axis*-.031));bot=len(verts);verts.append(tuple(axis*(L+.030)))
for k in range(N):
    q=(k+1)%N;faces.extend([(top,q,k),(bot,(R-1)*N+k,(R-1)*N+q)])
verts=[(-x,y,z) for x,y,z in verts];faces=[tuple(reversed(f)) for f in faces]
root.x*=-1;elbow.x*=-1;v.x*=-1
mesh=bpy.data.meshes.new('right-upper-arm-plush-solid');mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(m)
arm=bpy.data.objects.new('RightUpperArm_ShoulderPivot',mesh);s.collection.objects.link(arm);arm.location=root
col=mesh.color_attributes.new(name='COLOR_0',type='FLOAT_COLOR',domain='POINT')
a=rgba('E5BA70');b=rgba('F6E6C4')
for i in range(R):
    d,_,_=sample(i)
    for k in range(N):
        theta=2*math.pi*k/N
        f=.4*max(0,math.sin(theta))**3*math.sin(math.pi*i/(R-1))**2
        col.data[i*N+k].color=tuple(x+(y-x)*f for x,y in zip(a,b))
col.data[top].color=col.data[bot].color=a
for p in mesh.polygons:p.use_smooth=True
bpy.context.view_layer.objects.active=arm;arm.select_set(True)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
arm['asset_part']='character right upper arm (X>0)';arm['live2d_parameter']='ParamUpperArmRAngle';arm['shoulder_pivot_m']=list(root);arm['elbow_local_m']=list(v)
arm.rotation_mode='XYZ'
for f,deg in [(1,0),(10,30),(20,-30),(30,0)]:
    arm.rotation_euler=(0,math.radians(deg),0);arm.keyframe_insert(data_path='rotation_euler',frame=f)
s.frame_start=1;s.frame_end=30;s.frame_set(1)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Common layered orthographic 1.25m');cam=bpy.data.objects.new('Camera_CommonFront',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
def light(name,loc,power,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,0,.65))
light('Key softbox',(-2,3,3),180,3);light('Fill softbox',(2,2,1.5),105,3);light('Edge softbox',(0,-2,2.5),120,2)
s.world=bpy.data.worlds.new('Neutral ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.35,.35,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.45
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True
s.render.resolution_x=s.render.resolution_y=2048;s.render.resolution_percentage=100
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=-.55;s.view_settings.gamma=1
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1;s.render.threads_mode='FIXED';s.render.threads=4
def uv(name,loc,scale,material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;o.data.materials.append(material)
    for f in o.data.polygons:f.use_smooth=True
    return o
torso=uv('QA_ONLY torso 0.36x0.29x0.42',(0,0,.46),(.18,.145,.21),gray)
# Forearm proxy attaches to elbow and follows upper arm; 25mm overlap at joint.
fore=uv('QA_ONLY forearm', (0,0,0),(.041,.038,.085),gray2);fore.parent=arm;fore.location=v+Vector((.008,0,-.055));fore.rotation_euler=(0,math.radians(-6),0)
for o in [torso,fore]:o.hide_render=True;o.hide_viewport=False
def select_arm():
    bpy.ops.object.select_all(action='DESELECT');arm.select_set(True);bpy.context.view_layer.objects.active=arm
def render(name,deg=0,pct=100,samples=32):
    a=math.radians(deg);cam.location=(3*math.sin(a),3*math.cos(a),.5);aim(cam,(0,0,.5));s.render.resolution_percentage=pct;s.cycles.samples=samples;s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
# Numeric joint tests over -30..30: mesh vertex containment in torso & forearm proxy.
mesh.calc_loop_triangles();edges=Counter(tuple(sorted((p.vertices[k],p.vertices[(k+1)%len(p.vertices)]))) for p in mesh.polygons for k in range(len(p.vertices)))
assert all(n==2 for n in edges.values()) and len(mesh.loop_triangles)==720
def inside(o,p):
    # normalize to primitive unit sphere
    a=o.matrix_world.inverted()@p;return a.length_squared<1
rows=[]
# Clear action influence during numeric sweep, restore original action after.
action=arm.animation_data.action;arm.animation_data.action=None
for deg in range(-30,31,5):
    arm.rotation_euler=(0,math.radians(deg),0);bpy.context.view_layer.update()
    pts=[arm.matrix_world@p.co for p in mesh.vertices]
    a=sum(inside(torso,p) for p in pts);b=sum(inside(fore,p) for p in pts)
    rows.append({'angle_y_deg':deg,'torso_overlap_vertices':a,'forearm_overlap_vertices':b,'elbow_world':list(arm.matrix_world@v)})
    assert a>=6 and b>=6,(deg,a,b)
arm.animation_data.action=action;s.frame_set(1);bpy.context.view_layer.update()
px=lambda p:[world_to_camera_view(s,cam,p).x*2048,(1-world_to_camera_view(s,cam,p).y)*2048]
stats={'triangles':len(mesh.loop_triangles),'vertices':len(mesh.vertices),'faces':len(mesh.polygons),'material_count':len(mesh.materials),'dimensions_m':list(arm.dimensions),'shoulder_m':list(root),'elbow_m':list(elbow),'joint_distance_m':L,'shoulder_px':px(root),'elbow_px':px(elbow),'manifold_edges':len(edges),'pose_overlap':rows}
(O/'validation-geometry.json').write_text(json.dumps(stats,indent=2));print('STATS',json.dumps(stats))
for o in [torso,fore]:o.hide_viewport=True
select_arm();bpy.ops.wm.save_as_mainfile(filepath=str(O/'custard-courier-upper-arm-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'custard-courier-upper-arm-r.glb'),export_format='GLB',use_selection=True,export_animations=False)
render('front.png');render('angle-minus15.png',-15);render('angle-plus15.png',15)
for o in [torso,fore]:o.hide_render=False;o.hide_viewport=False
for f,name in [(1,'qa-neutral.png'),(10,'qa-plus30.png'),(20,'qa-minus30.png')]:
    s.frame_set(f);render(name,0,50,16)
