# Verification — L2D-120-079 / #378
PASS Blender 4.3.2 source reopen / GLB import: one eye mesh, 130 verts/256 tris <=350, one material, Basis Open and Half/Closed default zero. Four weight states (0,0),(1,0),(0,1),(.5,.5) finite, zero-area triangles none, bounds/pivot within10µm. Closed manifold, W×D×H=.037×.0146874×.046m. No head/left-eye geometry in exported asset.
PASS fixed #375 actual head SHA e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f; 21 phases ×1154 samples=24,234, +Y clearance min1.438558mm/max3.400177mm, zero anchor drift and degenerate triangles. Arbitrary weights not tested.
PASS fixed #379 left eye SHA 7646b556309d67a20a988dd9dece5cd2d2c4f00157da62c5ca40c1b805f7cabb; 390 mirrored nearest-point comparisons (3 states×130), max .0728965mm (tolerance .2mm). Left eye 130 points unchanged while right open/half/closed. Both open and each unilateral wink visually inspected in four QA images.
PASS 3×2048² RGBA, ±15° 768², transparent corners and opaque/partial contours; zero near-white edge samples (alpha8..254,min RGB>225).
Not tested: other future facial layers, full character, Cubism/PSD/ArtMesh/.moc3, game or physical devices. No external textures.
