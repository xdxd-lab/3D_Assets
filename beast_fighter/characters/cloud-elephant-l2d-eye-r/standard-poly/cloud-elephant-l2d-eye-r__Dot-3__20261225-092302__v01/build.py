import bpy, os, math, json, bmesh
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
D=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene;scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1
# Read exact verified earlier head as a geometry reference; only the eye will be saved/exported.
bpy.ops.import_scene.gltf(filepath=D+'/reference-head.glb')
head=next(o for o in scene.objects if o.type=='MESH');bpy.context.view_layer.update()
headverts=[head.matrix_world@v.co for v in head.data.vertices];headfaces=[list(p.vertices) for p in head.data.polygons]
hb=BVHTree.FromPolygons(headverts,headfaces)
def surface(x,z):
    hit,*_=hb.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
    if hit is None: raise RuntimeError('head surface not found')
    return hit.y
cx,cz=.1056,.80
P=Vector((cx,surface(cx,cz)+.0034,cz))
N=32
# front/back, center and two radial rings per side; closed thin ink disk.
params=[(0,0,0)]
for radius in [.55,1]:
    for i in range(N):params.append((radius*math.cos(math.tau*i/N),radius*math.sin(math.tau*i/N),0))
K=len(params);params += [(u,v,1) for u,v,_ in params]
def coords(state):
    # Fixed center. Closed is a softly arched stroke, not a rescaled circle.
    rx,rz,arc,lean={'Open':(.0185,.0230,.0,.0012),'Half':(.0205,.0115,.0018,.0006),'Closed':(.0225,.0032,.0048,0)}[state]
    result=[]
    for u,v,back in params:
        x=cx-rx*u
        z=cz+rz*v-arc*u*u+lean*u
        y=surface(x,z)+(.0020 if back else .0034)
        result.append(tuple(Vector((x,y,z))-P))
    return result
faces=[]
for side in [0,1]:
    off=side*K
    for i in range(N):
        a=off+1+i;b=off+1+(i+1)%N
        faces.extend([(off,a,b),(a,a+N,b+N),(a,b+N,b)])
for i in range(N):
    a=1+N+i;b=1+N+(i+1)%N
    faces.extend([(a,a+K,b+K),(a,b+K,b)])
mesh=bpy.data.meshes.new('CE_RightEye_Ink_MorphMesh');mesh.from_pydata(coords('Open'),[],faces);mesh.update()
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('CE_Eye_R',mesh);scene.collection.objects.link(obj);obj.location=P
for p in mesh.polygons:p.use_smooth=True
basis=obj.shape_key_add(name='Basis')
for state in ['Half','Closed']:
    k=obj.shape_key_add(name=state);k.slider_min=0;k.slider_max=1
    for v,co in zip(k.data,coords(state)):v.co=co
obj['asset_id']='L2D-120-079';obj['parameter']='ParamEyeROpen';obj['anchor_side']='anatomical right, X positive, image left';obj['pivot_xyz_m']=list(P)
def lin(v):return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
rgb=tuple(lin(v/255) for v in (57,72,92));mat=bpy.data.materials.new('Cloud_Eye_Ink_39485C');mat.diffuse_color=(*rgb,1);mat.use_nodes=True
p=mat.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=.62;p.inputs['Specular IOR Level'].default_value=.22;obj.data.materials.append(mat)
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('L2D_Ortho_1p25');cam=bpy.data.objects.new('L2D_Ortho_1p25',cd);scene.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;scene.camera=cam
rig=bpy.data.collections.new('PREVIEW_ONLY_Lighting');scene.collection.children.link(rig)
def area(name,loc,power,size,color):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);rig.objects.link(o);o.location=loc;aim(o,(0,0,.75))
area('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96));area('Fill',(1.5,2,1.25),48,3,(.90,.96,1));area('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))
scene.world=bpy.data.worlds.new('Preview World');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.20,.20,.20,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.20
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=160;scene.cycles.adaptive_threshold=.012;scene.cycles.use_denoising=False
scene.render.threads_mode='FIXED';scene.render.threads=8;scene.render.film_transparent=True;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA';scene.render.image_settings.color_depth='8';scene.render.image_settings.compression=85
scene.view_settings.view_transform='Standard';scene.view_settings.look='None';scene.view_settings.exposure=0;scene.view_settings.gamma=1
scene.render.resolution_x=2048;scene.render.resolution_y=2048;scene.render.resolution_percentage=100
keys=obj.data.shape_keys.key_blocks
def weights(h,c):keys['Half'].value=h;keys['Closed'].value=c;bpy.context.view_layer.update()
mesh.calc_loop_triangles();bm=bmesh.new();bm.from_mesh(mesh);top={'nonmanifold_edges':sum(not e.is_manifold for e in bm.edges),'zero_area_faces':sum(f.calc_area()<1e-12 for f in bm.faces),'signed_volume_m3':bm.calc_volume(signed=True)};bm.free()
# Test each vertex and four samples/triangle at each 0.1 increment along Open→Half→Closed.
checks=[]
for i in range(21):
    phase=i/10
    h,c=(phase,0) if phase<=1 else (2-phase,phase-1)
    weights(h,c)
    dg=bpy.context.evaluated_depsgraph_get();ev=obj.evaluated_get(dg);me=ev.to_mesh();me.calc_loop_triangles()
    world=[obj.matrix_world@v.co for v in me.vertices];samples=list(world);deg=0
    for tri in me.loop_triangles:
        a,b,c0=[world[j] for j in tri.vertices]
        if (b-a).cross(c0-a).length<1e-12:deg+=1
        samples += [(a+b+c0)/3,(a+b)/2,(b+c0)/2,(c0+a)/2]
    clears=[v.y-surface(v.x,v.z) for v in samples]
    checks.append({'phase':phase,'weights':[h,c],'samples':len(clears),'min_clearance_m':min(clears),'max_clearance_m':max(clears),'zero_tris':deg,'anchor_delta_m':(world[0]-P).length})
    ev.to_mesh_clear()
assert all(x['min_clearance_m']>.0004 and x['zero_tris']==0 and x['anchor_delta_m']<1e-6 for x in checks),checks
weights(0,0)
# Remove actual reference mesh before saving and rendering transparent standalone assets.
bpy.data.objects.remove(head,do_unlink=True)
for o in list(bpy.context.selected_objects):o.select_set(False)
obj.select_set(True);bpy.context.view_layer.objects.active=obj;bpy.context.view_layer.update()
scene.render.filepath=D+'/eye-open.png'
bpy.ops.wm.save_as_mainfile(filepath=D+'/cloud-elephant-eye-r.blend',compress=True)
bpy.ops.export_scene.gltf(filepath=D+'/cloud-elephant-eye-r.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT',export_morph=True)
for name,h,c in [('eye-open.png',0,0),('eye-half.png',1,0),('eye-closed.png',0,1)]:
    weights(h,c);scene.render.filepath=D+'/'+name;bpy.ops.render.render(write_still=True)
weights(0,0);scene.render.resolution_x=768;scene.render.resolution_y=768;scene.cycles.samples=120
initial=obj.matrix_world.copy();neck=Vector((0,0,.65))
for angle,name in [(-15,'eye-yaw-minus15.png'),(15,'eye-yaw-plus15.png')]:
    obj.matrix_world=Matrix.Translation(neck)@Matrix.Rotation(math.radians(angle),4,'Z')@Matrix.Translation(-neck)@initial
    scene.render.filepath=D+'/'+name;bpy.ops.render.render(write_still=True)
obj.matrix_world=initial;weights(0,0)
# QA composite with actual head and left eye, never saved/exported in standalone asset.
bpy.ops.import_scene.gltf(filepath=D+'/reference-head.glb')
prior=set(scene.objects)
bpy.ops.import_scene.gltf(filepath=D+'/reference-left.glb')
left=next(o for o in scene.objects if o.type=='MESH' and o not in prior)
from mathutils.kdtree import KDTree
def evaluated_points(o):
    dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);m=ev.to_mesh()
    points=[o.matrix_world@v.co for v in m.vertices];ev.to_mesh_clear();return points
def left_weights(h,c):
    lk=left.data.shape_keys.key_blocks;lk['Half'].value=h;lk['Closed'].value=c;bpy.context.view_layer.update()
sym=[]
for name,h,c in [('open',0,0),('half',1,0),('closed',0,1)]:
    weights(h,c);left_weights(h,c)
    lp=evaluated_points(left);rp=evaluated_points(obj)
    kd=KDTree(len(lp))
    for i,p in enumerate(lp):kd.insert(Vector((-p.x,p.y,p.z)),i)
    kd.balance()
    distances=[kd.find(p)[2] for p in rp]
    sym.append({'state':name,'points':len(rp),'max_mirror_difference_m':max(distances)})
assert all(x['max_mirror_difference_m']<.0002 for x in sym),sym
left_weights(0,0);weights(0,0);baseline=evaluated_points(left)
ind=[]
for name,h,c in [('qa-both-open.png',0,0),('qa-right-half-left-open.png',1,0),('qa-right-closed-left-open.png',0,1)]:
    weights(h,c);after=evaluated_points(left);drift=max((a-b).length for a,b in zip(baseline,after));ind.append({'state':name,'left_drift_m':drift,'left_points':len(after)})
    assert drift<1e-7
    scene.render.filepath=D+'/'+name;bpy.ops.render.render(write_still=True)
weights(0,0);left_weights(0,1)
scene.render.filepath=D+'/qa-left-closed-right-open.png';bpy.ops.render.render(write_still=True)
left_weights(0,0)
with open(D+'/pair-fit.json','w') as f:json.dump({'left_reference_sha':'7646b556309d67a20a988dd9dece5cd2d2c4f00157da62c5ca40c1b805f7cabb','head_reference_sha':'e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f','symmetry':sym,'independent_right_wink':ind},f,indent=2)
weights(0,0);bpy.context.view_layer.update()
metrics={'vertices':len(mesh.vertices),'triangles':len(mesh.loop_triangles),'dimensions_open_m':list(obj.dimensions),'pivot_m':list(P),'head_surface_anchor_m':[cx,surface(cx,cz),cz],'topology':top,'clearance_checks':checks,'material_count':len(obj.data.materials),'shape_keys':[k.name for k in keys]}
with open(D+'/metrics.json','w') as f:json.dump(metrics,f,indent=2)
print('METRICS',metrics)
