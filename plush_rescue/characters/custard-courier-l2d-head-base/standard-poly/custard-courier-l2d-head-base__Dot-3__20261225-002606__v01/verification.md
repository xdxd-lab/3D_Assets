# Verification — L2D-120-001 / #302

Blender 4.3.2; CPU only. PASS: compressed BLEND reopened independently, GLB imported in clean factory scene; each has 1 mesh, 610 vertices, 1216 triangles, 1 material, no nonfinite coordinates or zero-area triangles; world bounds and pivot equality within 10 µm. BLEND mesh 0 nonmanifold edges, 0 zero-area faces, positive signed volume 0.04316464 m³. Source dimensions 0.500000 × 0.380000 × 0.430000 m. No texture dependency. Budget 1400.
 
PASS: upper-neck virtual proxy contact band X∈[-.05,.05] m, Z∈[.64,.70] m, front surface reference Y=.065 m; 77 orthographic +Y rays at each yaw -15°, 0°, +15° (231 total), zero misses, min head front Y=.139568 m (minimum depth cover .074568 m). This validates front-view hidden-fill coverage in this bounded test only; no actual neck asset has been connected. The proxy is not exported or rendered. Real assembly, other yaw/pitch ranges, animation, target engine and Cubism rig are not tested.

PASS: 2048² full RGBA front and 768² ±15° full RGBA previews. All four corners transparent, opaque interiors present, antialiased edges. Quantitative fringe check: no near-white (each RGB ≥245) partial-alpha pixel at alpha≥8/255; each image has 2 near-white edge samples of alpha=2/255 (negligible maximum contribution to composite, not zero). Median opaque color about (225,185,114); visually verified soft apricot matte, no stamped face or ears. See alpha-check.json. No direct 3D game/Live2D acceptance claimed.

Detailed measurements: metrics.json, readback.json, anchors.json, alpha-check.json. Build and verify scripts reproduce the mesh and render; portable paths relative to their own directory. PNGs are native Blender renders, not an enlargement.
