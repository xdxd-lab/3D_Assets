import bpy, pathlib, json, math, struct, bmesh
P=pathlib.Path(__file__).parent;O=P if not (P/'delivery').is_dir() and (P/'metadata.md').exists() else P/'delivery'
def check(label):
    objs=[o for o in bpy.context.scene.objects if o.type=='MESH'];assert len(objs)==3 and sorted(o.name.split('.')[0] for o in objs)==['Bubble_Lower','Bubble_Middle','Bubble_Upper']
    rows=[];allv=[]
    for o in sorted(objs,key=lambda o:o.name):
        m=o.data;m.calc_loop_triangles();vs=[tuple(o.matrix_world@v.co) for v in m.vertices];allv+=vs
        assert len(m.loop_triangles)==192 and len(m.materials)==1 and m.materials[0]
        assert all(math.isfinite(x) for v in vs for x in v)
        assert min(t.area for t in m.loop_triangles)>0
        bm=bmesh.new();bm.from_mesh(m)
        # GLB imports can split vertices by normals; weld at exact source positions for topology check.
        bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=1e-7)
        assert all(e.is_manifold for e in bm.edges)
        n=0;seen=set()
        for v in bm.verts:
            if v in seen:continue
            n+=1;todo=[v];seen.add(v)
            while todo:
                w=todo.pop()
                for e in w.link_edges:
                    q=e.other_vert(w)
                    if q not in seen:seen.add(q);todo.append(q)
        assert n==4;bm.free()
        p=m.materials[0].node_tree.nodes.get('Principled BSDF');alpha=p.inputs['Alpha'].default_value
        assert abs(alpha-{'Bubble_Lower':.4,'Bubble_Middle':.55,'Bubble_Upper':.68}[o.name.split('.')[0]])<1e-5
        rows.append(dict(name=o.name,triangles=len(m.loop_triangles),alpha=alpha,components=n,closed_manifold=True,z_bounds=[min(v[2] for v in vs),max(v[2] for v in vs)]))
    low=[min(v[i] for v in allv) for i in range(3)];high=[max(v[i] for v in allv) for i in range(3)]
    assert max(abs(x-y) for x,y in zip(low,[-.175,-.175,0]))<1e-6,(label,low)
    assert max(abs(x-y) for x,y in zip(high,[.175,.175,1.5]))<1e-6,(label,high)
    # No collision objects, 3 unique materials. Verify independently adjustable alpha.
    p=objs[0].data.materials[0].node_tree.nodes.get('Principled BSDF');before=[o.data.materials[0].node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value for o in objs]
    p.inputs['Alpha'].default_value=.12
    after=[o.data.materials[0].node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value for o in objs]
    assert abs(after[0]-.12)<1e-6 and before[1:]==after[1:]
    p.inputs['Alpha'].default_value=before[0]
    return dict(label=label,layers=rows,triangle_total=sum(r['triangles'] for r in rows),bounds=[low,high],independent_opacity=True,collision_objects=0)
bpy.ops.wm.open_mainfile(filepath=str(O/'ice-lake-bubble-column.blend'));a=check('blend_reopened')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(O/'ice-lake-bubble-column.glb'));b=check('glb_reimport')
raw=(O/'ice-lake-bubble-column.glb').read_bytes();g=json.loads(raw[20:20+struct.unpack_from('<I',raw,12)[0]])
assert len(g['materials'])==3 and all(m['alphaMode']=='BLEND' for m in g['materials']) and len(g['meshes'])==3 and len(g['nodes'])==3
(O/'numeric-verification.json').write_text(json.dumps(dict(blend=a,glb=b,gltf_materials=g['materials'],nodes=[n['name'] for n in g['nodes']]),indent=2)+'\n');print('PASS 576 triangles, 3 independent materials, exact dimensions, 12 watertight bubbles')
