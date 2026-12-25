import bpy,math,os,json,bmesh,itertools
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
D=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene;scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1
P=Vector((0,0,.65));N=24
# Closed short elastic insert, narrowed in middle; soft caps hidden in body/head.
rings=[(.550,.033,.030),(.560,.057,.049),(.580,.073,.061),(.600,.078,.065),(.620,.074,.061),(.640,.070,.058),(.660,.071,.059),(.680,.072,.061),(.700,.055,.048),(.710,.032,.028)]
verts=[Vector((0,0,.540))-P];faces=[]
for z,rx,ry in rings:
    for i in range(N):
        a=math.tau*i/N;verts.append(Vector((rx*math.cos(a),ry*math.sin(a),z))-P)
verts.append(Vector((0,0,.720))-P);top_idx=len(verts)-1
for i in range(N):faces.append((0,1+(i+1)%N,1+i))
for j in range(len(rings)-1):
    for i in range(N):
        a=1+j*N+i;b=1+j*N+(i+1)%N;faces.append((a,b,b+N,a+N))
for i in range(N):
    a=1+(len(rings)-1)*N+i;b=1+(len(rings)-1)*N+(i+1)%N;faces.append((a,b,top_idx))
mesh=bpy.data.meshes.new('CC_Neck_QuadRings');mesh.from_pydata(verts,[],faces);mesh.update()
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
obj=bpy.data.objects.new('CC_Neck_Joint',mesh);scene.collection.objects.link(obj);obj.location=P
for p in mesh.polygons:p.use_smooth=True
obj['asset_id']='L2D-120-003';obj['pivot_xyz_m']=list(P);obj['layer']='neck_joint_hidden_fill'
obj['parameter']='ParamAngleX, ParamAngleZ'
basis=obj.shape_key_add(name='Basis')
for name,axis,deg in [('YawMinus','Z',-15),('YawPlus','Z',15),('TiltMinus','Y',-10),('TiltPlus','Y',10)]:
    k=obj.shape_key_add(name=name);k.slider_min=0;k.slider_max=1;rot=Matrix.Rotation(math.radians(deg),3,axis)
    for i,v in enumerate(verts):
        t=min(1,max(0,(v.z+P.z-.575)/.115));w=t*t*(3-2*t)
        k.data[i].co=v.lerp(rot@v,w)
def lin(v):return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
rgb=tuple(lin(v/255) for v in (229,186,112));mat=bpy.data.materials.new('Custard_Apricot_E5BA70');mat.use_nodes=True;mat.diffuse_color=(*rgb,1);p=mat.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=.86;p.inputs['Specular IOR Level'].default_value=.20;obj.data.materials.append(mat)
scene.world=bpy.data.worlds.new('Preview World')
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

keys=obj.data.shape_keys.key_blocks
def pose(yaw,tilt):
    for name,val in [('YawMinus',max(0,-yaw/15)),('YawPlus',max(0,yaw/15)),('TiltMinus',max(0,-tilt/10)),('TiltPlus',max(0,tilt/10))]:keys[name].value=val
    bpy.context.view_layer.update()
def geometry(o):
    dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);m=ev.to_mesh();m.calc_loop_triangles();v=[o.matrix_world@p.co for p in m.vertices];tri=[list(t.vertices) for t in m.loop_triangles];degen=sum((v[b]-v[a]).cross(v[c]-v[a]).length<1e-12 for a,b,c in tri);ev.to_mesh_clear()
    return BVHTree.FromPolygons(v,tri,all_triangles=True),degen
mesh.calc_loop_triangles();bm=bmesh.new();bm.from_mesh(mesh);top={'nonmanifold_edges':sum(not e.is_manifold for e in bm.edges),'zero_area_faces':sum(f.calc_area()<1e-12 for f in bm.faces),'signed_volume_m3':bm.calc_volume(signed=True)};bm.free()
assert top['nonmanifold_edges']==top['zero_area_faces']==0 and top['signed_volume_m3']>0 and len(mesh.loop_triangles)<=600
bpy.context.view_layer.objects.active=obj;obj.select_set(True);bpy.context.view_layer.update();scene.render.filepath=D+'/neck-front.png';bpy.ops.wm.save_as_mainfile(filepath=D+'/custard-courier-neck.blend',compress=True);bpy.ops.export_scene.gltf(filepath=D+'/custard-courier-neck.glb',export_format='GLB',use_selection=True,export_yup=True,export_materials='EXPORT',export_morph=True)
bpy.ops.render.render(write_still=True)
scene.render.resolution_x=scene.render.resolution_y=768;scene.cycles.samples=120
for yaw,tilt,name in [(-15,0,'neck-yaw-minus15.png'),(15,0,'neck-yaw-plus15.png'),(0,-10,'neck-tilt-minus10.png'),(0,10,'neck-tilt-plus10.png')]:
    pose(yaw,tilt);scene.render.filepath=D+'/'+name;bpy.ops.render.render(write_still=True)
pose(0,0)
# Real unchanged fixed parts, added only after save/export.
prior=set(scene.objects);bpy.ops.import_scene.gltf(filepath=D+'/reference-head.glb');head=next(o for o in scene.objects if o.type=='MESH' and o not in prior)
prior=set(scene.objects);bpy.ops.import_scene.gltf(filepath=D+'/reference-body.glb');body=next(o for o in scene.objects if o.type=='MESH' and o not in prior)
bpy.context.view_layer.update();H=head.matrix_world.copy();bb,_=geometry(body)
def hit(bv,x,y,start,sign):
    p,*_=bv.ray_cast(Vector((x,y,start)),Vector((0,0,sign)));return None if p is None else p.z
def front(bv,x,z):
    p,*_=bv.ray_cast(Vector((x,1,z)),Vector((0,-1,0)));return None if p is None else p.y
checks=[]
for yaw,tilt in itertools.product([-15,-7.5,0,7.5,15],[-10,-5,0,5,10]):
    pose(yaw,tilt)
    head.matrix_world=Matrix.Translation(P)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'Y')@Matrix.Translation(-P)@H
    bpy.context.view_layer.update();hb,_=geometry(head);nb,deg=geometry(obj)
    oh=[];ob=[]
    for x in [-.04,-.03,-.02,-.01,0,.01,.02,.03,.04]:
        for y in [-.025,-.0125,0,.0125,.025]:
            nt=hit(nb,x,y,1.1,-1);nl=hit(nb,x,y,0,1);hl=hit(hb,x,y,0,1);bt=hit(bb,x,y,1.1,-1)
            oh.append(nt-hl if nt is not None and hl is not None else -1)
            ob.append(bt-nl if bt is not None and nl is not None else -1)
    miss=0;visible=0;cover=0;neckrays=0;mincover=999
    for xi in range(-16,17):
        for zi in range(37):
            x=xi*.005;z=.54+zi*.005
            n=front(nb,x,z);h=front(hb,x,z);b=front(bb,x,z)
            if abs(x)<=.06 and .56<=z<=.69:
                if all(q is None for q in [n,h,b]):miss+=1
            if n is not None:
                neckrays+=1;other=max(q for q in [-1,h,b] if q is not None)
                if other>=n:cover+=1;mincover=min(mincover,other-n)
                else:visible+=1
    checks.append({'yaw':yaw,'tilt':tilt,'axis_ray_pairs':len(oh),'head_min_overlap_m':min(oh),'body_min_overlap_m':min(ob),'head_below_025':sum(v<.025 for v in oh),'body_below_025':sum(v<.025 for v in ob),'central_uncovered':miss,'neck_hits':neckrays,'covered_neck_hits':cover,'visible_neck_hits':visible,'min_cover_m':mincover,'zero_tris':deg})
    if yaw in [-15,0,15] and tilt in [-10,0,10]:
        scene.render.filepath=D+'/qa-assembly-y%+d-t%+d.png'%(yaw,tilt);bpy.ops.render.render(write_still=True)
assert all(x['head_below_025']==x['body_below_025']==x['central_uncovered']==x['zero_tris']==0 for x in checks),checks
head.matrix_world=H;pose(0,0);bpy.context.view_layer.update()
metrics={'vertices':len(mesh.vertices),'triangles':len(mesh.loop_triangles),'quads':sum(len(p.vertices)==4 for p in mesh.polygons),'dimensions_m':list(obj.dimensions),'pivot_m':list(P),'topology':top,'shape_keys':[k.name for k in keys],'test_grid':checks}
with open(D+'/metrics.json','w') as f:json.dump(metrics,f,indent=2)
print('PASS',len(checks),min(x['head_min_overlap_m'] for x in checks),min(x['body_min_overlap_m'] for x in checks),sum(x['visible_neck_hits'] for x in checks))
