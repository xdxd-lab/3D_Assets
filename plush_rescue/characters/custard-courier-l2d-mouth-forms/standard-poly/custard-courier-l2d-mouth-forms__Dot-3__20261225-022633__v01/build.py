import bpy, os, math, json, bmesh,itertools
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
D=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene;scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1
bpy.ops.import_scene.gltf(filepath=D+'/reference-head.glb')
head=next(o for o in scene.objects if o.type=='MESH');bpy.context.view_layer.update()
hb=BVHTree.FromPolygons([head.matrix_world@v.co for v in head.data.vertices],[list(p.vertices) for p in head.data.polygons])
def surface(x,z):
    hit,*_=hb.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
    if hit is None:raise RuntimeError('head surface not found')
    return hit.y
cx,cz=0,.70;P=Vector((cx,surface(cx,cz)+.0038,cz))
N=32
params=[(0,0,0)]
for radius in [.42,.80,1.0]:
    for i in range(N):params.append((radius*math.cos(math.tau*i/N),radius*math.sin(math.tau*i/N),0))
K=len(params);params += [(u,v,1) for u,v,_ in params]
# rx, upper and lower height radius, corner lift, widening towards bottom, superellipse exponent.
forms={'Rest':(.035,.0030,.0030,.0020,0,1),
       'Smile':(.045,.0048,.0050,.0140,0,1),
       'A':(.032,.037,.024,.0010,.28,.9),
       'I':(.049,.0060,.0090,.0030,0,.78),
       'U':(.016,.020,.017,0,.10,1),
       'E':(.043,.014,.019,.0040,.08,.78),
       'O':(.026,.032,.030,0,0,1)}
def sp(v,p):return math.copysign(abs(v)**p,v)
def coords(state):
    rx,up,dn,curve,taper,exp=forms[state];out=[]
    for u,v,back in params:
        x=cx+rx*sp(u,exp)*(1-taper*v)
        z=cz+(up if v>=0 else dn)*sp(v,exp)+curve*u*u
        y=surface(x,z)+(.0019 if back else .0038)
        out.append(tuple(Vector((x,y,z))-P))
    return out
faces=[];mi=[]
for side in [0,1]:
    off=side*K
    for i in range(N):
        a=off+1+i;b=off+1+(i+1)%N;faces.append((off,a,b));mi.append(1 if side==0 else 0)
    for j in range(2):
        for i in range(N):
            a=off+1+j*N+i;b=off+1+j*N+(i+1)%N
            faces.extend([(a,a+N,b+N),(a,b+N,b)])
            mi.extend([1 if side==0 and j==0 else 0]*2)
for i in range(N):
    a=1+2*N+i;b=1+2*N+(i+1)%N;faces.extend([(a,a+K,b+K),(a,b+K,b)]);mi.extend([0,0])
mesh=bpy.data.meshes.new('CC_Mouth_VisemeMesh');mesh.from_pydata(coords('Rest'),[],faces);mesh.update()
for p,index in zip(mesh.polygons,mi):p.material_index=index
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('CC_Mouth_Forms',mesh);scene.collection.objects.link(obj);obj.location=P
for p in mesh.polygons:p.use_smooth=True
basis=obj.shape_key_add(name='Basis')
for state in list(forms)[1:]:
    k=obj.shape_key_add(name=state);k.slider_min=0;k.slider_max=1
    for v,co in zip(k.data,coords(state)):v.co=co
obj['asset_id']='L2D-120-011';obj['parameter']='ParamMouthOpenY, ParamMouthForm';obj['pivot_xyz_m']=list(P)
def lin(v):return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
for name,col in [('Cocoa_Lip_694B37',(105,75,55)),('Deep_Cocoa_Interior_473025',(71,48,37))]:
    rgb=tuple(lin(v/255) for v in col);m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=.86;p.inputs['Specular IOR Level'].default_value=.12;obj.data.materials.append(m)
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('L2D_Ortho_1p25');cam=bpy.data.objects.new('L2D_Ortho_1p25',cd);scene.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;scene.camera=cam
rig=bpy.data.collections.new('PREVIEW_ONLY_Lighting');scene.collection.children.link(rig)
def area(name,loc,power,size,color):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);rig.objects.link(o);o.location=loc;aim(o,(0,0,.75))
area('Key',(-1.8,2,2.8),115,3.5,(1,.96,.90));area('Fill',(1.5,2,1.25),66,3,(.88,.94,1));area('Rim',(0,-1.7,2.2),72,2.8,(1,.95,.9))
scene.world=bpy.data.worlds.new('Preview World');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.20,.20,.20,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.20
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=160;scene.cycles.adaptive_threshold=.012;scene.cycles.use_denoising=False
scene.render.threads_mode='FIXED';scene.render.threads=8;scene.render.film_transparent=True;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA';scene.render.image_settings.color_depth='8';scene.render.image_settings.compression=85
scene.view_settings.view_transform='Standard';scene.view_settings.look='None';scene.view_settings.exposure=0;scene.view_settings.gamma=1
scene.render.resolution_x=2048;scene.render.resolution_y=2048;scene.render.resolution_percentage=100
keys=obj.data.shape_keys.key_blocks
def weights(values):
    for k in list(forms)[1:]:keys[k].value=values.get(k,0)
    bpy.context.view_layer.update()
mesh.calc_loop_triangles();bm=bmesh.new();bm.from_mesh(mesh);top={'nonmanifold_edges':sum(not e.is_manifold for e in bm.edges),'zero_area_faces':sum(f.calc_area()<1e-12 for f in bm.faces),'signed_volume_m3':bm.calc_volume(signed=True)};bm.free()
def sample(a,b,f):
    weights({a:1-f,b:f});dg=bpy.context.evaluated_depsgraph_get();ev=obj.evaluated_get(dg);m=ev.to_mesh();m.calc_loop_triangles()
    world=[obj.matrix_world@v.co for v in m.vertices];samples=list(world);deg=0
    for tri in m.loop_triangles:
        p,q,r=[world[j] for j in tri.vertices];deg+=((q-p).cross(r-p).length<1e-12);samples += [(p+q+r)/3,(p+q)/2,(q+r)/2,(r+p)/2]
    clears=[v.y-surface(v.x,v.z) for v in samples]
    result={'a':a,'b':b,'factor':f,'samples':len(clears),'min_clearance_m':min(clears),'max_clearance_m':max(clears),'zero_tris':deg,'anchor_delta_m':(world[0]-P).length}
    ev.to_mesh_clear();return result
# 21 unordered pair paths, five sampled blends including endpoints.
checks=[sample(a,b,f) for a,b in itertools.combinations(forms,2) for f in [0,.25,.5,.75,1]]
assert all(x['min_clearance_m']>.0004 and x['zero_tris']==0 and x['anchor_delta_m']<1e-6 for x in checks),[x for x in checks if x['min_clearance_m']<=.0004 or x['zero_tris'] or x['anchor_delta_m']>=1e-6]
weights({})
bpy.data.objects.remove(head,do_unlink=True)
for o in list(bpy.context.selected_objects):o.select_set(False)
obj.select_set(True);bpy.context.view_layer.objects.active=obj;bpy.context.view_layer.update()
scene.render.filepath=D+'/mouth-rest.png'
bpy.ops.wm.save_as_mainfile(filepath=D+'/custard-courier-mouth.blend',compress=True)
bpy.ops.export_scene.gltf(filepath=D+'/custard-courier-mouth.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT',export_morph=True)
for state in forms:
    weights({state:1});scene.render.filepath=D+'/mouth-'+state.lower()+'.png';bpy.ops.render.render(write_still=True)
weights({'Smile':1});scene.render.resolution_x=768;scene.render.resolution_y=768;scene.cycles.samples=120
initial=obj.matrix_world.copy();neck=Vector((0,0,.65))
for angle,name in [(-15,'mouth-yaw-minus15.png'),(15,'mouth-yaw-plus15.png')]:
    obj.matrix_world=Matrix.Translation(neck)@Matrix.Rotation(math.radians(angle),4,'Z')@Matrix.Translation(-neck)@initial
    scene.render.filepath=D+'/'+name;bpy.ops.render.render(write_still=True)
obj.matrix_world=initial;weights({})
# Optional reference faces (QA only) after save/export.
for filename in ['reference-head.glb','reference-left.glb','reference-right.glb']:
    if os.path.isfile(D+'/'+filename):bpy.ops.import_scene.gltf(filepath=D+'/'+filename)
for state in forms:
    weights({state:1});scene.render.filepath=D+'/qa-face-'+state.lower()+'.png';bpy.ops.render.render(write_still=True)
weights({})
metrics={'vertices':len(mesh.vertices),'triangles':len(mesh.loop_triangles),'pivot_m':list(P),'head_surface_anchor_m':[cx,surface(cx,cz),cz],'topology':top,'clearance_checks':checks,'material_count':len(obj.data.materials),'shape_keys':[k.name for k in keys],'default_weights':[keys[k].value for k in list(forms)[1:]]}
with open(D+'/metrics.json','w') as f:json.dump(metrics,f,indent=2)
print('PASS',len(checks),sum(x['samples'] for x in checks),'min',min(x['min_clearance_m'] for x in checks))
