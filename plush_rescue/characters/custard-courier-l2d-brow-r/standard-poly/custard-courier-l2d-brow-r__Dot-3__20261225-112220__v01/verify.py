import bpy,math,json,os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def imp(f):
    bpy.ops.import_scene.gltf(filepath=os.path.abspath(f))
    return [o for o in bpy.context.selected_objects if o.type=='MESH']
def coords(o):
    return [o.matrix_world@v.co for v in o.data.vertices]
def casttree(ob):
    return BVHTree.FromPolygons(coords(ob),[tuple(p.vertices) for p in ob.data.polygons])
def sample(o):
    dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);m=ev.to_mesh();m.calc_loop_triangles()
    vs=[ev.matrix_world@v.co for v in m.vertices];tri=[tuple(t.vertices) for t in m.loop_triangles]
    assert len(tri)<=260
    assert all(math.isfinite(a) for v in vs for a in v)
    assert all((vs[b]-vs[a]).cross(vs[c]-vs[a]).length>1e-10 for a,b,c in tri)
    ev.to_mesh_clear()
    return vs,tri
results={}
for kind in ('blend','glb'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if kind=='blend':
        bpy.ops.wm.open_mainfile(filepath=os.path.abspath('custard-courier-brow-r.blend'))
        obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
    else:obs=imp('custard-courier-brow-r.glb')
    assert len(obs)==1;o=obs[0];assert len(o.data.materials)==1
    h=imp('custard-courier-head.glb')[0];e=imp('custard-courier-eye-r.glb')[0];H=casttree(h);left=imp('custard-courier-brow-l.glb')[0]
    for k in e.data.shape_keys.key_blocks[1:]:k.value=0
    eye_max=-999
    for n in range(21):
        for k in e.data.shape_keys.key_blocks[1:]:k.value=0
        keys=e.data.shape_keys.key_blocks
        for i in range(1,len(keys)):
            keys[i].value=n/20;bpy.context.view_layer.update()
            ev=e.evaluated_get(bpy.context.evaluated_depsgraph_get());em=ev.to_mesh();eye_max=max(eye_max,max((ev.matrix_world@v.co).z for v in em.vertices));ev.to_mesh_clear();keys[i].value=0
    assert o.data.shape_keys and len(o.data.shape_keys.key_blocks)==3
    results[kind]={'eye_max_z':eye_max,'poses':[]}
    for i in range(3):
        for j in range(i,3):
            for n in range(11 if i!=j else 1):
                weights=[0.,0.,0.];weights[i]=1-n/10;weights[j]+=n/10
                for k,w in zip(o.data.shape_keys.key_blocks[1:],weights[1:]):k.value=w
                for k,w in zip(left.data.shape_keys.key_blocks[1:],weights[1:]):k.value=w
                bpy.context.view_layer.update();vs,tri=sample(o);lv,_=sample(left)
                # Match each world vertex to nearest reflected opposite-side vertex.
                mirror=max(min((Vector((-p.x,p.y,p.z))-q).length for q in lv) for p in vs);assert mirror<.0005,mirror
                lowest=min(v.z for v in vs);gap=lowest-eye_max;assert gap>.004,(gap,i,j,n)
                low=999;high=-999;count=0
                for a,b,c in tri:
                    for u in range(5):
                        for v in range(5-u):
                            p=(vs[a]*(4-u-v)+vs[b]*u+vs[c]*v)/4
                            loc,*_=H.ray_cast(Vector((p.x,1,p.z)),Vector((0,-1,0)))
                            assert loc is not None
                            dist=p.y-loc.y;low=min(low,dist);high=max(high,dist);count+=1
                assert low>.0004,(low,i,j,n)
                dims=[max(v[d] for v in vs)-min(v[d] for v in vs) for d in range(3)]
                results[kind]['poses'].append(dict(weights=weights,triangles=len(tri),dims=dims,mirror_error_m=mirror,gap_m=gap,min_clearance_m=low,max_clearance_m=high,samples=count))
    results[kind]['pivot']=list(o.location)
json.dump(results,open('readback.json','w'),indent=2)
print('VERIFY_OK',[(k,len(r['poses']),min(p['gap_m'] for p in r['poses']),min(p['min_clearance_m'] for p in r['poses']),r['poses'][0]['triangles']) for k,r in results.items()])
