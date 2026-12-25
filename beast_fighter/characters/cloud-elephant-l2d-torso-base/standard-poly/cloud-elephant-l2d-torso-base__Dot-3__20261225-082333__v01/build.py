import bpy, math, os, json, bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene;scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1
P=Vector((0,0,.46));N=32
# z, half-width, half-depth, center y; a broad soft shoulder and full lower belly.
# Width/depth reach exact prescribed extents; the centered upper/back contour stays smooth.
rings=[
(.665,.046,.043,0),(.658,.071,.061,0),(.649,.091,.079,0),(.638,.112,.092,0),
(.624,.137,.109,0),(.608,.155,.120,0),(.590,.169,.130,0),(.570,.174,.135,0),
(.550,.176,.138,0),(.530,.178,.141,0),(.510,.179,.143,0),(.490,.180,.144,0),
(.470,.180,.145,0),(.450,.180,.145,0),(.430,.180,.145,0),(.410,.179,.145,0),
(.385,.176,.143,0),(.360,.170,.138,0),(.335,.161,.127,0),(.310,.145,.109,0),
(.286,.125,.093,0),(.267,.092,.067,0),(.255,.048,.039,0)]
rings=[(.46+(z-.46)*(.43/.42),rx*(.40/.36),ry*(.31/.29),yoff) for z,rx,ry,yoff in rings]
verts=[(0,0,.675-P.z)];faces=[]
def sp(v,p):return math.copysign(abs(v)**p,v)
for z,rx,ry,yoff in rings:
    for i in range(N):
        a=math.tau*i/N;verts.append((rx*sp(math.cos(a),.94),yoff+ry*sp(math.sin(a),.96),z-P.z))
verts.append((0,0,.245-P.z));bot=len(verts)-1
for i in range(N):faces.append((0,1+i,1+(i+1)%N))
for j in range(len(rings)-1):
    for i in range(N):
        a=1+j*N+i;b=1+j*N+(i+1)%N;faces.append((a,a+N,b+N,b))
for i in range(N):
    a=1+(len(rings)-1)*N+i;b=1+(len(rings)-1)*N+(i+1)%N;faces.append((a,bot,b))
mesh=bpy.data.meshes.new('CE_Torso_QuadRings');mesh.from_pydata(verts,[],faces);mesh.update()
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('CE_Torso_Base',mesh);scene.collection.objects.link(obj);obj.location=P
for p in mesh.polygons:p.use_smooth=True
obj['asset_id']='L2D-120-074';obj['pivot_xyz_m']=[0,0,.46];obj['layer']='torso_base';obj['hidden_fill']='full_closed_volume_no_limbs'
def lin(v):return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
rgb=tuple(lin(v/255) for v in (145,172,191))
mat=bpy.data.materials.new('Cloud_Mist_Blue_91ACBF');mat.use_nodes=True;mat.diffuse_color=(*rgb,1);p=mat.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=.86;p.inputs['Specular IOR Level'].default_value=.20;obj.data.materials.append(mat)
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
bpy.context.view_layer.objects.active=obj;obj.select_set(True);bpy.context.view_layer.update()
def bvh(o):return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[list(p.vertices) for p in o.data.polygons])
bv=bvh(obj);mesh.calc_loop_triangles()
bm=bmesh.new();bm.from_mesh(mesh);top={'nonmanifold_edges':sum(not e.is_manifold for e in bm.edges),'zero_area_faces':sum(f.calc_area()<1e-12 for f in bm.faces),'signed_volume_m3':bm.calc_volume(signed=True)};bm.free()
# Shoulder proxy inner insertion plane x=±.145, hip proxy top z=.335.
# Sample contact strip; test numeric overlap, no proxy included in deliverable.
tests={}
for side in [-1,1]:
    depths=[]
    for z in [.55,.56,.57,.58,.59]:
        for y in [-.018,-.009,0,.009,.018]:
            hit,*_=bv.ray_cast(Vector((side,y,z)),Vector((-side,0,0)))
            depths.append(side*hit.x-.145 if hit else -1)
    tests['shoulder_'+str(side)]={'rays':len(depths),'min_overlap_m':min(depths),'below_025':sum(v<.025 for v in depths)}
    depths=[]
    for x in [.085,.0925,.10,.1075,.115]:
        for y in [-.02,-.01,0,.01,.02]:
            hit,*_=bv.ray_cast(Vector((side*x,y,0)),Vector((0,0,1)))
            depths.append(.335-hit.z if hit else -1)
    tests['hip_'+str(side)]={'rays':len(depths),'min_overlap_m':min(depths),'below_025':sum(v<.025 for v in depths)}
assert all(t['below_025']==0 for t in tests.values()),tests
scene.render.filepath=D+'/torso-front.png'
bpy.ops.wm.save_as_mainfile(filepath=D+'/cloud-elephant-torso.blend',compress=True)
bpy.ops.export_scene.gltf(filepath=D+'/cloud-elephant-torso.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT')
bpy.ops.render.render(write_still=True)
scene.render.resolution_x=768;scene.render.resolution_y=768;scene.cycles.samples=120
for angle,name in [(-15,'torso-yaw-minus15.png'),(15,'torso-yaw-plus15.png')]:
    obj.rotation_euler.z=math.radians(angle);scene.render.filepath=D+'/'+name;bpy.ops.render.render(write_still=True)
obj.rotation_euler.z=0;bpy.context.view_layer.update()
metrics={'vertices':len(mesh.vertices),'faces':len(mesh.polygons),'quads':sum(len(p.vertices)==4 for p in mesh.polygons),'triangles':len(mesh.loop_triangles),'dimensions_m':list(obj.dimensions),'pivot_m':list(obj.location),'bounds_z':[min(v.co.z for v in mesh.vertices)+obj.location.z,max(v.co.z for v in mesh.vertices)+obj.location.z],'topology':top,'proxy_overlap':tests,'material_count':len(obj.data.materials)}
with open(D+'/metrics.json','w') as f:json.dump(metrics,f,indent=2)
# Optional fixed previous asset readback, QA only. No reference mesh is saved or exported.
ref=D+'/reference-head.glb'
if os.path.isfile(ref):
    bpy.ops.import_scene.gltf(filepath=ref)
    head=next(o for o in scene.objects if o.type=='MESH' and o!=obj)
    bpy.context.view_layer.update();hb=bvh(head);depths=[]
    for x in [-.06,-.04,-.02,0,.02,.04,.06]:
        for y in [-.04,-.02,0,.02,.04]:
            bodytop,*_=bv.ray_cast(Vector((x,y,1.1)),Vector((0,0,-1)))
            headbase,*_=hb.ray_cast(Vector((x,y,0)),Vector((0,0,1)))
            depths.append(bodytop.z-headbase.z if bodytop and headbase else -1)
    fit={'reference_sha':'e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f','head_body_axis_rays':len(depths),'minimum_vertical_overlap_m':min(depths),'below_025':sum(z<.025 for z in depths)}
    with open(D+'/head-fit.json','w') as f:json.dump(fit,f,indent=2)
    assert fit['below_025']==0
    scene.render.filepath=D+'/qa-head-body-assembly.png';bpy.ops.render.render(write_still=True)
print('METRICS',metrics)
