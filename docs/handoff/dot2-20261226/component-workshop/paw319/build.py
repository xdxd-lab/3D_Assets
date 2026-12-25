import bpy, math, pathlib, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
from bpy_extras.object_utils import world_to_camera_view
P=pathlib.Path(__file__).parent;O=P/'delivery'
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def rgba(h):
    v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,h):
    m=bpy.data.materials.new(name);m.diffuse_color=rgba(h);m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=rgba(h);bs.inputs['Roughness'].default_value=.87;bs.inputs['Sheen Weight'].default_value=.2
    return m
m=mat('Apricot plush and softly colored paw pad','E5BA70');nt=m.node_tree;vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='COLOR_0';nt.links.new(vc.outputs['Color'],nt.nodes.get('Principled BSDF').inputs['Base Color'])
gray=mat('QA gray actual forearm','959BA1')
root=Vector((-.24,0,.27))
# Wrist cap overlaps actual forearm; palm expands toward distal three lobe contour.
controls=[(.028,0,0,.014,.015),(.020,0,0,.023,.020),(.009,-.001,0,.030,.026),(0,-.002,.001,.033,.027),(-.012,-.005,.002,.039,.030),(-.027,-.007,.004,.047,.031),(-.040,-.008,.007,.050,.030),(-.052,-.009,.009,.048,.027),(-.064,-.008,.011,.041,.021),(-.075,-.006,.013,.027,.015),(-.080,-.003,.014,.013,.008)]
N=20;R=18
def sample(i):
    q=i/(R-1)*(len(controls)-1); k=min(int(q),len(controls)-2); u=q-k
    return [(1-u)*a+u*b for a,b in zip(controls[k],controls[k+1])]
def ease(a,b,x):
    q=max(0,min(1,(x-a)/(b-a)));return q*q*(3-2*q)
verts=[];openverts=[];faces=[]
for i in range(R):
    z,x,y,rx,ry=sample(i);t=i/(R-1); spread=ease(.35,.78,t)
    for k in range(N):
        a=2*math.pi*k/N;cx=math.cos(a);cy=math.sin(a)
        # subtle toe scallop towards bottom: depression between rounded toe lobes.
        toe=.0038*ease(.65,.85,t)*math.cos(3*math.pi*cx)**2
        p=Vector((x+rx*cx,y+ry*cy,z-toe))
        verts.append(tuple(p))
        # Open fans distal toe contour and gently extends paw (no wrist movement).
        q=Vector((x+rx*cx*(1+.32*spread),y+ry*cy-.010*spread,z-toe-.010*spread))
        openverts.append(tuple(q))
for i in range(R-1):
    for k in range(N):
        q=(k+1)%N;faces.append((i*N+k,i*N+q,(i+1)*N+q,(i+1)*N+k))
top=len(verts);verts.append((0,0,.031));openverts.append((0,0,.031));bot=len(verts);verts.append((-.003,.014,-.086));openverts.append((-.003,.004,-.096))
for k in range(N):
    q=(k+1)%N;faces.extend([(top,q,k),(bot,(R-1)*N+k,(R-1)*N+q)])
mesh=bpy.data.meshes.new('left-paw-plush-solid');mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(m)
paw=bpy.data.objects.new('LeftPaw_WristPivot',mesh);s.collection.objects.link(paw);paw.location=root
col=mesh.color_attributes.new(name='COLOR_0',type='FLOAT_COLOR',domain='POINT');outer=rgba('E5BA70');cream=rgba('F6E6C4');cocoa=rgba('694B37')
for i in range(R):
    t=i/(R-1)
    for k in range(N):
        ang=2*math.pi*k/N;front=max(0,math.sin(ang));pad=.74*ease(.28,.55,t)*(1-ease(.84,.98,t))*front**4
        c=tuple(a+(b-a)*pad for a,b in zip(outer,cream))
        # faint plush toe grooves rather than hard claws.
        crease=.10*ease(.63,.79,t)*(1-ease(.92,.99,t))*front**5*(math.cos(3*math.pi*math.cos(ang))**2)
        col.data[i*N+k].color=tuple(a+(b-a)*crease for a,b in zip(c,cocoa))
col.data[top].color=col.data[bot].color=outer
for q in mesh.polygons:q.use_smooth=True
bpy.context.view_layer.objects.active=paw;paw.select_set(True)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
basis=paw.shape_key_add(name='Basis');shape=paw.shape_key_add(name='Open')
for i,p in enumerate(openverts):shape.data[i].co=p
shape.slider_min=0;shape.slider_max=1;shape.value=0
paw['asset_part']='character left front paw (X<0)';paw['live2d_parameter']='ParamPawLOpen';paw['wrist_m']=list(root);paw['hidden_fill_m']=.031
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('Common layered orthographic 1.25m');cam=bpy.data.objects.new('Camera_CommonFront',cd);s.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;s.camera=cam
def light(name,loc,power,size):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=loc;aim(o,(0,0,.65))
light('Key softbox',(-2,3,3),180,3);light('Fill softbox',(2,2,1.5),105,3);light('Edge softbox',(0,-2,2.5),120,2)
s.world=bpy.data.worlds.new('Neutral ambient');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.35,.35,.35,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.45
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=True;s.render.resolution_x=s.render.resolution_y=2048;s.render.resolution_percentage=100
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=-.55;s.view_settings.gamma=1
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1;s.render.threads_mode='FIXED';s.render.threads=4
with bpy.data.libraries.load(str(P.parent/'fore317/delivery/custard-courier-forearm-l.blend'),link=False) as (a,b):b.objects=['LeftForearm_ElbowPivot']
fore=b.objects[0];s.collection.objects.link(fore);fore.name='QA_ONLY actual forearm 317';fore.animation_data_clear();fore.rotation_euler=(0,0,0);fore.data=fore.data.copy();fore.data.materials.clear();fore.data.materials.append(gray);fore.hide_render=True;fore.hide_viewport=False
bpy.context.view_layer.update();tree=BVHTree.FromObject(fore,bpy.context.evaluated_depsgraph_get())
def inside(p,d):
    p=fore.matrix_world.inverted()@p;d=Vector(d).normalized();n=0
    for i in range(20):
        hit,_,_,_=tree.ray_cast(p,d)
        if hit is None:break
        n+=1;p=hit+d*1e-6
    return n%2==1
mesh.calc_loop_triangles();edges=Counter(tuple(sorted((q.vertices[k],q.vertices[(k+1)%len(q.vertices)]))) for q in mesh.polygons for k in range(len(q.vertices)))
assert all(n==2 for n in edges.values()) and len(mesh.loop_triangles)==720
stats=[]
for i in range(11):
    v=i/10;shape.value=v;bpy.context.view_layer.update();ev=paw.evaluated_get(bpy.context.evaluated_depsgraph_get())
    pts=[ev.matrix_world@q.co for q in ev.data.vertices]
    c=sum(inside(p,(.831,.371,.191)) for p in pts);d=sum(inside(p,(-.261,1,.311)) for p in pts)
    assert c==d and c>10
    width=max(p.x for p in pts)-min(p.x for p in pts)
    stats.append({'open':v,'actual_forearm_overlap_vertices':c,'width_m':width,'dimensions_m':list(ev.dimensions)})
shape.value=0;bpy.context.view_layer.update();q=world_to_camera_view(s,cam,root)
(O/'validation-geometry.json').write_text(json.dumps({'triangles':720,'vertices':362,'faces':380,'edges':len(edges),'pivot':list(root),'pivot_px_top_left':[q.x*2048,(1-q.y)*2048],'stroke':stats},indent=2))
print('STATS',stats,flush=True)
def select_paw():
    bpy.ops.object.select_all(action='DESELECT');paw.select_set(True);bpy.context.view_layer.objects.active=paw
fore.hide_viewport=True;select_paw();bpy.ops.wm.save_as_mainfile(filepath=str(O/'custard-courier-paw-l.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=str(O/'custard-courier-paw-l.glb'),export_format='GLB',use_selection=True,export_morph=True,export_animations=False)
def render(name,deg=0,pct=100,samples=32):
    a=math.radians(deg);cam.location=(3*math.sin(a),3*math.cos(a),.5);aim(cam,(0,0,.5));s.render.resolution_percentage=pct;s.cycles.samples=samples;s.render.filepath=str(O/name);bpy.ops.render.render(write_still=True)
render('front.png');render('angle-minus15.png',-15);render('angle-plus15.png',15)
shape.value=1;render('open-front.png')
fore.hide_render=False;fore.hide_viewport=False;shape.value=0;render('qa-relaxed.png',0,50,16);shape.value=1;render('qa-open.png',0,50,16)
