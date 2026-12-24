import bpy,math,os,json,bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene;scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1
P=Vector((0,0,.65));N=32;M=20
# Elephant silhouette: broad upper temples, gently rounded forehead, tapering cheek line. No trunk or ears baked in.
verts=[(0,0,.995-P.z)];faces=[]
def sp(a,p):return math.copysign(abs(a)**p,a)
for j in range(1,M):
    theta=math.pi*j/M;c=math.cos(theta);s=math.sin(theta)
    rx=.24*s*(1+.10*c-.035*c*c);ry=.185*s*(1+.035*c)
    for i in range(N):
        phi=math.tau*i/N
        verts.append((rx*sp(math.cos(phi),.94),ry*sp(math.sin(phi),.98),.78+.215*c-P.z))
verts.append((0,0,.565-P.z));bot=len(verts)-1
mx=max(abs(v[0]) for v in verts);my=max(abs(v[1]) for v in verts)
verts=[(x*.24/mx,y*.185/my,z) for x,y,z in verts]
for i in range(N):faces.append((0,1+i,1+(i+1)%N))
for j in range(M-2):
    for i in range(N):
        a=1+j*N+i;b=1+j*N+(i+1)%N;faces.append((a,a+N,b+N,b))
for i in range(N):
    a=1+(M-2)*N+i;b=1+(M-2)*N+(i+1)%N;faces.append((a,bot,b))
mesh=bpy.data.meshes.new('CE_Head_QuadRings');mesh.from_pydata(verts,[],faces);mesh.update()
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('CE_Head_Base',mesh);scene.collection.objects.link(obj);obj.location=P
for p in mesh.polygons:p.use_smooth=True
obj['asset_id']='L2D-120-073';obj['pivot_xyz_m']=[0,0,.65];obj['layer']='head_base';obj['hidden_fill']='full_closed_head_no_features'
def lin(v):return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
rgb=tuple(lin(v/255) for v in (145,172,191))
mat=bpy.data.materials.new('Cloud_Mist_Blue_91ACBF');mat.diffuse_color=(*rgb,1);mat.use_nodes=True
p=mat.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=.86;p.inputs['Specular IOR Level'].default_value=.20;obj.data.materials.append(mat)
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('L2D_Ortho_1p25');cam=bpy.data.objects.new('L2D_Ortho_1p25',cd);scene.collection.objects.link(cam);cam.location=(0,3,.5);aim(cam,(0,0,.5));cd.type='ORTHO';cd.ortho_scale=1.25;scene.camera=cam
rig=bpy.data.collections.new('PREVIEW_ONLY_Lighting');scene.collection.children.link(rig)
def area(name,loc,power,size,color):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color;o=bpy.data.objects.new(name,d);rig.objects.link(o);o.location=loc;aim(o,(0,0,.75))
# Shared soft lighting and neutral color management.
area('Key',(-1.8,2,2.8),88,3.5,(1,.99,.96));area('Fill',(1.5,2,1.25),48,3,(.90,.96,1));area('Rim',(0,-1.7,2.2),58,2.8,(.94,.97,1))
scene.world=bpy.data.worlds.new('Preview World');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.20,.20,.20,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.20
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=160;scene.cycles.adaptive_threshold=.012;scene.cycles.use_denoising=False
scene.render.threads_mode='FIXED';scene.render.threads=8;scene.render.film_transparent=True;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA';scene.render.image_settings.color_depth='8';scene.render.image_settings.compression=85
scene.view_settings.view_transform='Standard';scene.view_settings.look='None';scene.view_settings.exposure=0;scene.view_settings.gamma=1
scene.render.resolution_x=2048;scene.render.resolution_y=2048;scene.render.resolution_percentage=100
obj.select_set(True);bpy.context.view_layer.objects.active=obj;bpy.context.view_layer.update()
mesh.calc_loop_triangles();bm=bmesh.new();bm.from_mesh(mesh);top={'nonmanifold_edges':sum(not e.is_manifold for e in bm.edges),'zero_area_faces':sum(f.calc_area()<1e-12 for f in bm.faces),'signed_volume_m3':bm.calc_volume(signed=True)};bm.free()
def bvh():return BVHTree.FromPolygons([obj.matrix_world@v.co for v in mesh.vertices],[list(p.vertices) for p in mesh.polygons])
checks=[]
for angle in [-15,0,15]:
    obj.rotation_euler.z=math.radians(angle);bpy.context.view_layer.update();bv=bvh();count=miss=0;front=999
    for xi in range(-5,6):
        for zi in range(7):
            x=xi*.01;z=.64+zi*.01;hit,*_=bv.ray_cast(Vector((x,1,z)),Vector((0,-1,0)));count+=1
            if hit is None or hit.y<=.065:miss+=1
            else:front=min(front,hit.y)
    checks.append({'yaw_deg':angle,'rays':count,'miss':miss,'min_front_y_m':front})
assert all(x['miss']==0 for x in checks)
obj.rotation_euler.z=0;bpy.context.view_layer.update();bv=bvh()
anchors={}
for name,x,z in [('eye-l',.48*-.22,.80),('eye-r',.48*.22,.80),('mouth',0,.70),('ear-l',-.22,.78),('ear-r',.22,.78),('trunk-root',0,.745),('trunk-lower-guide',0,.72)]:
    hit,normal,*_=bv.ray_cast(Vector((x,1,z)),Vector((0,-1,0)))
    assert hit is not None
    anchors[name]={'surface_xyz_m':list(hit),'normal':list(normal),'front_px':[1024-x*1638.4,1024-(z-.5)*1638.4]}
with open(D+'/anchors.json','w') as f:json.dump(anchors,f,indent=2)
scene.render.filepath=D+'/head-front.png'
bpy.ops.wm.save_as_mainfile(filepath=D+'/cloud-elephant-head.blend',compress=True)
bpy.ops.export_scene.gltf(filepath=D+'/cloud-elephant-head.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT')
bpy.ops.render.render(write_still=True)
scene.render.resolution_x=768;scene.render.resolution_y=768;scene.cycles.samples=120
for angle,name in [(-15,'head-yaw-minus15.png'),(15,'head-yaw-plus15.png')]:
    obj.rotation_euler.z=math.radians(angle);scene.render.filepath=D+'/'+name;bpy.ops.render.render(write_still=True)
obj.rotation_euler.z=0;bpy.context.view_layer.update()
metrics={'vertices':len(mesh.vertices),'faces':len(mesh.polygons),'quads':sum(len(p.vertices)==4 for p in mesh.polygons),'triangles':len(mesh.loop_triangles),'dimensions_m':list(obj.dimensions),'pivot_m':list(obj.location),'bounds_z':[min(v.co.z for v in mesh.vertices)+obj.location.z,max(v.co.z for v in mesh.vertices)+obj.location.z],'topology':top,'occlusion':checks,'material_count':len(obj.data.materials)}
with open(D+'/metrics.json','w') as f:json.dump(metrics,f,indent=2)
print('METRICS',metrics)
