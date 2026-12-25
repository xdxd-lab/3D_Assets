import bpy,os,json,math
D=os.path.dirname(os.path.abspath(__file__))
def eval_metrics(o,h,c):
    k=o.data.shape_keys.key_blocks;k['Half'].value=h;k['Closed'].value=c;bpy.context.view_layer.update()
    d=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(d);m=e.to_mesh();m.calc_loop_triangles();v=[o.matrix_world@q.co for q in m.vertices]
    result={'vertices':len(v),'tris':len(m.loop_triangles),'nonfinite':sum(not all(math.isfinite(c) for c in p) for p in v),'zero_tris':sum((v[t.vertices[1]]-v[t.vertices[0]]).cross(v[t.vertices[2]]-v[t.vertices[0]]).length<1e-12 for t in m.loop_triangles),'bounds_min':[min(p[a] for p in v) for a in range(3)],'bounds_max':[max(p[a] for p in v) for a in range(3)],'pivot':list(o.matrix_world.translation),'material_count':len(o.data.materials),'keys':[i.name for i in k]}
    e.to_mesh_clear();return result
def stage():
    os_=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(os_)==1
    o=os_[0];assert all(k.value==0 for k in o.data.shape_keys.key_blocks if k.name!='Basis');res=[eval_metrics(o,h,c) for h,c in [(0,0),(1,0),(0,1),(.5,.5)]]
    assert all(m['tris']<=350 and m['zero_tris']==m['nonfinite']==0 and m['material_count']==1 for m in res)
    return res
bpy.ops.wm.open_mainfile(filepath=D+'/cloud-elephant-eye-r.blend');src=stage()
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'/cloud-elephant-eye-r.glb');dst=stage()
for s,d in zip(src,dst):
    assert s['tris']==d['tris']
    for k in ['pivot','bounds_min','bounds_max']:
        assert max(abs(a-b) for a,b in zip(s[k],d[k]))<1e-5,(k,s,d)
with open(D+'/readback.json','w') as f:json.dump({'blend':src,'glb':dst,'weights':[[0,0],[1,0],[0,1],[.5,.5]]},f,indent=2)
print('PASS',src,dst)
