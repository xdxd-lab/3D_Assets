import bpy,os,json,math
D=os.path.dirname(os.path.abspath(__file__))
states=['Rest','Smile','A','I','U','E','O']
def eval_metrics(o,state):
    keys=o.data.shape_keys.key_blocks
    for name in states[1:]:keys[name].value=float(name==state)
    bpy.context.view_layer.update()
    d=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(d);m=e.to_mesh();m.calc_loop_triangles();v=[o.matrix_world@q.co for q in m.vertices]
    result={'state':state,'vertices':len(v),'tris':len(m.loop_triangles),'nonfinite':sum(not all(math.isfinite(c) for c in p) for p in v),'zero_tris':sum((v[t.vertices[1]]-v[t.vertices[0]]).cross(v[t.vertices[2]]-v[t.vertices[0]]).length<1e-12 for t in m.loop_triangles),'bounds_min':[min(p[a] for p in v) for a in range(3)],'bounds_max':[max(p[a] for p in v) for a in range(3)],'pivot':list(o.matrix_world.translation),'materials':[q.name for q in o.data.materials],'keys':[i.name for i in keys],'material_faces':{str(idx):sum(p.material_index==idx for p in m.polygons) for idx in range(len(o.data.materials))}}
    e.to_mesh_clear();return result
def stage():
    os_=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(os_)==1,os_
    o=os_[0];assert all(k.value==0 for k in o.data.shape_keys.key_blocks if k.name!='Basis')
    res=[eval_metrics(o,s) for s in states]
    assert all(m['tris']<=650 and m['zero_tris']==m['nonfinite']==0 and len(m['materials'])==2 and all(count>0 for count in m['material_faces'].values()) for m in res),res
    return res
bpy.ops.wm.open_mainfile(filepath=D+'/custard-courier-mouth.blend');src=stage()
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'/custard-courier-mouth.glb');dst=stage()
for s,d in zip(src,dst):
    assert s['tris']==d['tris']
    for k in ['pivot','bounds_min','bounds_max']:
        assert max(abs(a-b) for a,b in zip(s[k],d[k]))<1e-5,(k,s,d)
with open(D+'/readback.json','w') as f:json.dump({'blend':src,'glb':dst,'states':states},f,indent=2)
print('PASS',[(s['state'],s['tris'],s['bounds_min'],s['bounds_max'],s['material_faces']) for s in src])
