import bpy,json,math,os
D=os.path.dirname(os.path.abspath(__file__))
poses=[(0,0),(-15,0),(15,0),(0,-10),(0,10),(-15,-10),(-15,10),(15,-10),(15,10)]
def stage():
    os_=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(os_)==1
    o=os_[0];k=o.data.shape_keys.key_blocks;assert all(x.value==0 for x in k if x.name!='Basis')
    res=[]
    for yaw,tilt in poses:
        for name,val in [('YawMinus',max(0,-yaw/15)),('YawPlus',max(0,yaw/15)),('TiltMinus',max(0,-tilt/10)),('TiltPlus',max(0,tilt/10))]:k[name].value=val
        bpy.context.view_layer.update();ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ev.to_mesh();m.calc_loop_triangles();v=[o.matrix_world@p.co for p in m.vertices]
        q={'yaw':yaw,'tilt':tilt,'tris':len(m.loop_triangles),'verts':len(v),'nonfinite':sum(not all(math.isfinite(c) for c in p) for p in v),'zero_tris':sum((v[t.vertices[1]]-v[t.vertices[0]]).cross(v[t.vertices[2]]-v[t.vertices[0]]).length<1e-12 for t in m.loop_triangles),'min':[min(p[i] for p in v) for i in range(3)],'max':[max(p[i] for p in v) for i in range(3)],'pivot':list(o.matrix_world.translation),'materials':len(o.data.materials)}
        ev.to_mesh_clear();assert q['tris']<=600 and q['nonfinite']==q['zero_tris']==0 and q['materials']==1;res.append(q)
    return res
bpy.ops.wm.open_mainfile(filepath=D+'/custard-courier-neck.blend');src=stage()
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'/custard-courier-neck.glb');dst=stage()
for a,b in zip(src,dst):
    assert a['tris']==b['tris']
    for k in ['min','max','pivot']:assert max(abs(x-y) for x,y in zip(a[k],b[k]))<1e-5
with open(D+'/readback.json','w') as f:json.dump({'blend':src,'glb':dst},f,indent=2)
print('PASS 9 poses source/readback')
