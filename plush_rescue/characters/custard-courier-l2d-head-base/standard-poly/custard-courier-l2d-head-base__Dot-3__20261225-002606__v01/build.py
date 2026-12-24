import bpy, math, os, json, bmesh
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
D=os.path.dirname(os.path.abspath(__file__))
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for m in bpy.data.materials: bpy.data.materials.remove(m)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'; scene.unit_settings.scale_length=1
P=Vector((0,0,.65))
# Soft pillow-like head, slightly broad lower cheeks and a smoothly sloping crown.
# 32 columns, 20 meridional intervals. Single continuous closed surface.
N=32; M=20
verts=[tuple(Vector((0,0,.995))-P)]; faces=[]
def signedpow(a,p): return math.copysign(abs(a)**p,a)
for j in range(1,M):
    theta=math.pi*j/M
    c=math.cos(theta); s=math.sin(theta)
    # cheek taper: asymmetry mild, equator keeps exact requested width/depth.
    # A higher shoulder rounds off the temples without reproducing an existing IP.
    rad=s*(1-.055*c)
    for i in range(N):
        phi=2*math.pi*i/N
        verts.append((.25*rad*signedpow(math.cos(phi),.93),.19*rad*signedpow(math.sin(phi),.96),.78+.215*c-.65))
verts.append(tuple(Vector((0,0,.565))-P)); bot=len(verts)-1
for i in range(N):
    a=1+i;b=1+(i+1)%N;faces.append((0,a,b))
for j in range(M-2):
    for i in range(N):
        a=1+j*N+i;b=1+j*N+(i+1)%N;c=b+N;d=a+N;faces.append((a,d,c,b))
for i in range(N):
    a=1+(M-2)*N+i;b=1+(M-2)*N+(i+1)%N;faces.append((a,bot,b))
# normalize bounds exactly
mx=max(abs(v[0]) for v in verts);my=max(abs(v[1]) for v in verts)
verts=[(x*.25/mx,y*.19/my,z) for x,y,z in verts]
mesh=bpy.data.meshes.new('CustardCourier_Head_Quads');mesh.from_pydata(verts,[],faces);mesh.update()
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('CC_Head_Base',mesh);scene.collection.objects.link(obj);obj.location=P
obj['asset_id']='L2D-120-001';obj['pivot_xyz_m']=[0,0,.65];obj['layer']='head_base';obj['hidden_fill']='complete_opaque_head_no_face_or_ear'
for poly in mesh.polygons:poly.use_smooth=True
def lin(v):return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
rgb=tuple(lin(v/255) for v in (229,186,112))
mat=bpy.data.materials.new('Custard_Apricot_E5BA70');mat.diffuse_color=(*rgb,1);mat.use_nodes=True
p=mat.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=.86;p.inputs['Specular IOR Level'].default_value=.20
obj.data.materials.append(mat)
# Camera contract. Correct orientation: +Z is image up, camera from +Y.
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('L2D_Ortho_1p25');cam=bpy.data.objects.new('L2D_Ortho_1p25',cd);scene.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;scene.camera=cam
rig=bpy.data.collections.new('PREVIEW_ONLY_Lighting');scene.collection.children.link(rig)
def area(name,loc,power,size,color):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);rig.objects.link(o);o.location=loc;aim(o,(0,0,.75))
area('Key',(-1.8,2,2.8),115,3.5,(1,.96,.90))
area('Fill',(1.5,2,1.25),66,3,(.88,.94,1))
area('Rim',(0,-1.7,2.2),72,2.8,(1,.95,.9))
scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.20,.20,.20,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.20
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=160;scene.cycles.adaptive_threshold=.012;scene.cycles.use_denoising=False
scene.render.threads_mode='FIXED';scene.render.threads=8;scene.render.film_transparent=True;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA';scene.render.image_settings.color_depth='8';scene.render.image_settings.compression=45
scene.view_settings.view_transform='Standard';scene.view_settings.look='None';scene.view_settings.exposure=0;scene.view_settings.gamma=1
scene.render.resolution_x=2048;scene.render.resolution_y=2048;scene.render.resolution_percentage=100
bpy.context.view_layer.objects.active=obj;obj.select_set(True)
for o in bpy.context.selected_objects:
    if o!=obj:o.select_set(False)
mesh.calc_loop_triangles()
bm=bmesh.new();bm.from_mesh(mesh);top={'nonmanifold_edges':sum(not e.is_manifold for e in bm.edges),'zero_area_faces':sum(f.calc_area()<1e-12 for f in bm.faces),'signed_volume_m3':bm.calc_volume(signed=True)};bm.free()
# Test neck occlusion raycasts from +Y through expected upper-neck contact band.
# Proxy is purely virtual; no proxy in deliverable or render.
checks=[]
for angle in [-15,0,15]:
    obj.rotation_euler.z=math.radians(angle);bpy.context.view_layer.update()
    worldverts=[obj.matrix_world@v.co for v in mesh.vertices]
    bvh=BVHTree.FromPolygons(worldverts,[list(p.vertices) for p in mesh.polygons])
    count=0;miss=0;minfront=999
    # neck proxy radius .07; face of neck upper contact at Y=.065.
    for xi in range(-5,6):
        for zi in range(7):
            x=xi*.01;z=.64+zi*.01
            hit,_,_,_=bvh.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
            count+=1
            if hit is None or hit.y<=.065:miss+=1
            else:minfront=min(minfront,hit.y)
    checks.append({'yaw_deg':angle,'rays':count,'miss':miss,'min_front_y_m':minfront})
obj.rotation_euler.z=0;bpy.context.view_layer.update()
scene.render.filepath=D+'/head-front.png'
bpy.ops.wm.save_as_mainfile(filepath=D+'/custard-courier-head.blend',compress=True)
bpy.ops.export_scene.gltf(filepath=D+'/custard-courier-head.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT')
bpy.ops.render.render(write_still=True)
scene.render.resolution_x=768;scene.render.resolution_y=768;scene.cycles.samples=120
for angle,name in [(-15,'head-yaw-minus15.png'),(15,'head-yaw-plus15.png')]:
    obj.rotation_euler.z=math.radians(angle);scene.render.filepath=D+'/'+name;bpy.ops.render.render(write_still=True)
obj.rotation_euler.z=0;bpy.context.view_layer.update()
metrics={'vertices':len(mesh.vertices),'faces':len(mesh.polygons),'quads':sum(len(p.vertices)==4 for p in mesh.polygons),'triangles':len(mesh.loop_triangles),'dimensions_m':list(obj.dimensions),'pivot_m':list(obj.location),'bounds_z':[min(v.co.z for v in mesh.vertices)+obj.location.z,max(v.co.z for v in mesh.vertices)+obj.location.z],'topology':top,'occlusion':checks,'material_count':len(obj.data.materials)}
with open(D+'/metrics.json','w') as f:json.dump(metrics,f,indent=2)
print('METRICS',metrics)
