# Verification — L2D-120-074 / #376
PASS Blender 4.3.2 independent source reopen and GLB import: one mesh, 738 vertices, 768 editable faces (704 quads), 1472 tris <=1600, one material, zero nonfinite, zero degenerate or nonmanifold edges, positive signed volume .0321239944 m³. .40×.31×.43m, Z=.245–.675, pivot (0,0,.46), source/import bounds+pivot within 10µm. No head/limbs/proxies in exported source.
PASS 100 limb proxy rays: 50 shoulder samples, min overlap41.5070mm; 50 hip samples, min64.1331mm. None below25mm. Actual limbs not tested.
PASS actual unchanged #375 head SHA e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f, 35 vertical ray pairs across 120×80mm footprint; min overlay83.4145mm, zero below25mm. 768² assembly visually inspected continuous silhouette with two-part seam. Static QA, not rig.
PASS 2048² front, 768² ±15° full-frame RGBA, transparent corners, opaque+antialias contours. Alpha-weighted min-channel brightening max7.9412/255 vs nearest opaque sample, zero >20.
Not tested: Cubism import, PSD/ArtMesh/.moc3, arbitrary transforms, full character, game or physical device. No external textures.
