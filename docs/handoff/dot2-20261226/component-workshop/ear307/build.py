import bpy, math, json, pathlib, os
from mathutils import Vector, Matrix
P=pathlib.Path(__file__).parent
OUT=P/'delivery'; OUT.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
def rgba(h):
    v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,h,rough=.87):
    m=bpy.data.materials.new(name);m.diffuse_color=rgba(h);m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=rgba(h);bs.inputs['Roughness'].default_value=rough
    bs.inputs['Sheen Weight'].default_value=.2
    return m
outer=mat('Apricot plush E5BA70','E5BA70')
inner=mat('Warm cream inner F6E6C4','F6E6C4')
fold=mat('Cocoa recessed fold 694B37','694B37')
gray=mat('QA neutral head proxy','959BA1',.9)
# Closed tapered patch, with a sculpted crease along the front. Entire geometry relative to root.
N=20; R=18
root=Vector((.235,0,.78))
# Control tuples center x, y, z, x-radius, y-radius. Root fill reaches under head.
controls=[
 (.030,0,.014,.015,.019),
 (.013,0,.004,.028,.024),
 (-.006,.001,-.014,.034,.024),
 (-.019,.005,-.037,.036,.025),
 (-.029,.008,-.066,.039,.024),
 (-.033,.010,-.095,.041,.023),
 (-.034,.010,-.124,.039,.022),
 (-.032,.012,-.151,.031,.019),
 (-.027,.015,-.170,.022,.014),
 (-.024,.018,-.183,.011,.008),
]
def sample(t):
    k=t*(len(controls)-1);i=min(int(k),len(controls)-2);f=k-i
    return [(1-f)*a+f*b for a,b in zip(controls[i],controls[i+1])]
verts=[];faces=[];mats=[]
for i in range(R):
    t=i/(R-1);x,y,z,rx,ry=sample(t)
    for k in range(N):
        a=2*math.pi*k/N
        # gentle inner cup on front (+Y), smooth edge roll
        front=max(0,math.sin(a));cup=.005*(front**6)*math.sin(math.pi*t)**2
        verts.append((x+rx*math.cos(a),y+ry*math.sin(a)-cup,z))
for i in range(R-1):
    t=(i+.5)/(R-1)
    for k in range(N):
        k2=(k+1)%N;faces.append((i*N+k,i*N+k2,(i+1)*N+k2,(i+1)*N+k))
        a=2*math.pi*(k+.5)/N
        mats.append(1 if .20<t<.84 and math.sin(a)>.40 else 2 if .12<t<.25 and math.sin(a)>.82 else 0)
verts += [tuple(Vector(verts[k] for k in []))] if False else []
# Endcaps taper to single points. Distal tip is exactly 0.19 m below pivot.
top=len(verts);verts.append((.031,0,.018));bot=len(verts);verts.append((-.022,.019,-.190))
for k in range(N):
    k2=(k+1)%N
    faces.append((top,k2,k));mats.append(0)
    faces.append((bot,(R-1)*N+k,(R-1)*N+k2));mats.append(0)
verts=[(-x,y,z) for x,y,z in verts]
faces=[tuple(reversed(f)) for f in faces]
mesh=bpy.data.meshes.new('right-ear-plush-solid');mesh.from_pydata(verts,[],faces);mesh.update()
ear=bpy.data.objects.new('RightEar_Pivot',mesh);scene.collection.objects.link(ear);ear.location=root
earmat=mat('Plush color gradient','E5BA70')
nt=earmat.node_tree;vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='COLOR_0';nt.links.new(vc.outputs['Color'],nt.nodes.get('Principled BSDF').inputs['Base Color'])
mesh.materials.append(earmat)
colors=mesh.color_attributes.new(name='COLOR_0',type='FLOAT_COLOR',domain='POINT')
co=rgba('E5BA70');ci=rgba('F6E6C4');cf=rgba('694B37')
def smooth(a,b,x):
    q=max(0,min(1,(x-a)/(b-a)));return q*q*(3-2*q)
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
for i in range(R):
    t=i/(R-1)
    for k in range(N):
        a=2*math.pi*k/N
        f=smooth(.58,.96,math.sin(a))*smooth(.12,.29,t)*(1-smooth(.72,.93,t))
        f*=.78
        c=mix(co,ci,f)
        # small diffuse crease toward buried ear root
        crease=.36*math.exp(-((t-.14)/.065)**2)*smooth(.78,.99,math.sin(a))
        colors.data[i*N+k].color=mix(c,cf,crease)
colors.data[top].color=colors.data[bot].color=co
for p in mesh.polygons:p.material_index=0;p.use_smooth=True
# Ensure orientated manifold normals.
bpy.context.view_layer.objects.active=ear;ear.select_set(True)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
ear['asset_part']='character right ear (X>0)';ear['live2d_parameter']='ParamEarRAngle';ear['pivot_xyz_m']=list(root)
ear['hidden_fill']='Root cap extends -X into common head proxy'
# Pivoted flip pose as editable animation keyframes (not exported as animation).
ear.rotation_mode='XYZ';ear.rotation_euler=(0,0,0);ear.keyframe_insert(data_path='rotation_euler',frame=1)
ear.rotation_euler=(math.radians(20),math.radians(-35),math.radians(10));ear.keyframe_insert(data_path='rotation_euler',frame=20)
scene.frame_set(1)
scene.frame_end=20
# Camera +Y means X<0 projects to right side of canvas.
def aim(obj,target):obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
camdata=bpy.data.cameras.new('Common layered orthographic 1.25m');cam=bpy.data.objects.new('Camera_CommonFront',camdata);scene.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));camdata.type='ORTHO';camdata.ortho_scale=1.25;scene.camera=cam
def light(name,loc,power,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);scene.collection.objects.link(o);o.location=loc;aim(o,(0,0,.65))
light('Key softbox',(-2,3,3),180,3);light('Fill softbox',(2,2,1.5),105,3);light('Edge softbox',(0,-2,2.5),120,2)
scene.world=bpy.data.worlds.new('Neutral ambient');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.35,.35,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.45
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=32;scene.cycles.use_denoising=False
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA';scene.render.image_settings.color_depth='8';scene.render.film_transparent=True
scene.render.resolution_x=scene.render.resolution_y=2048;scene.render.resolution_percentage=100
scene.view_settings.view_transform='Standard';scene.view_settings.look='None';scene.view_settings.exposure=-.55;scene.view_settings.gamma=1
scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1
scene.render.threads_mode='FIXED';scene.render.threads=4
def render(name,deg=0,pct=100):
    angle=math.radians(deg);cam.location=(3*math.sin(angle),3*math.cos(angle),.5);aim(cam,(0,0,.5));scene.render.resolution_percentage=pct;scene.render.filepath=str(OUT/name);bpy.ops.render.render(write_still=True)
def clean_select():
    bpy.ops.object.select_all(action='DESELECT');ear.select_set(True);bpy.context.view_layer.objects.active=ear
clean_select();scene.frame_set(1)
# head proxy in self-contained .blend, excluded from main renders and GLB.
bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,location=(0,0,.78));head=bpy.context.object;head.name='QA_ONLY common head 0.50x0.38x0.43';head.scale=(.25,.19,.215);head.data.materials.append(gray);head.hide_render=True;head.hide_viewport=True
clean_select()
mesh.calc_loop_triangles()
# verify manifold using edge face incidence
from collections import Counter
edges=Counter(tuple(sorted((p.vertices[k],p.vertices[(k+1)%len(p.vertices)]))) for p in mesh.polygons for k in range(len(p.vertices)))
assert all(v==2 for v in edges.values())
assert len(mesh.loop_triangles)<=900
from bpy_extras.object_utils import world_to_camera_view
v=world_to_camera_view(scene,cam,root)
stats={'triangles':len(mesh.loop_triangles),'vertices':len(mesh.vertices),'faces':len(mesh.polygons),'materials':len(mesh.materials),'dimensions_m':list(ear.dimensions),'pivot_m':list(root),'pivot_px_top_left':[v.x*2048,(1-v.y)*2048],'manifold_edges':len(edges),'mesh_bbox':[[min(p.co[a] for p in mesh.vertices),max(p.co[a] for p in mesh.vertices)] for a in range(3)]}
# Need actual world intersection with ellipsoid proxy. Hidden fill points counted inside head through all frames at neutral & flip.
pts=[1,10,20]
for f in pts:
    scene.frame_set(f);bpy.context.view_layer.update();world=[ear.matrix_world@p.co for p in mesh.vertices]
    inside=sum((w.x/.25)**2+(w.y/.19)**2+((w.z-.78)/.215)**2<1 for w in world);stats[f'head_overlap_vertices_frame_{f}']=inside;assert inside>0
scene.frame_set(1);bpy.context.view_layer.update()
clean_select()
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'custard-courier-ear-r.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(OUT/'custard-courier-ear-r.glb'),export_format='GLB',use_selection=True,export_animations=False)
render('front.png')
render('angle-minus15.png',-15)
render('angle-plus15.png',15)
head.hide_render=False;head.hide_viewport=False
scene.frame_set(1);render('qa-neutral.png',0,50)
scene.frame_set(20);render('qa-flipped.png',-15,50)
(P/'stats.json').write_text(json.dumps(stats,indent=2))
print('STATS',json.dumps(stats))
