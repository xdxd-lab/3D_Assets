# Verification
Blender 4.3.2 cloud CPU. build.py, verify.py, alpha.py and JSON logs included. References in assembly-manifest.json are necessary to reproduce the integration checks. Single BLEND/GLB independently open without dependencies.
- BUILD_OK, VERIFY_OK in Blender; separate reopen and GLB import; finite vertices, nondegenerate triangles, manifold edge counts, one mesh/material, 648 triangles. Identical dimensions 125.765 × 140.665 × 82.000 mm. Exact mirrored world geometry and colors (max error 0).
- Neutral Z min 0, 19 ground contact vertices spanning nonzero area; tilted poses may move below ground, not a ground-constrained IK solver.
- 31 ankle pitch poses each format spanning ±30°, 49 sampled rays per angle against actual right shin, minimum overlap 56.221 mm. Pose data and minimum Z in readback.json.
- Alpha RGBA checked at 2048² / 768² with four transparent corners, interior and edge alpha; clear zero-alpha RGB, limited edge color correction preserving alpha and opaque pixels. White-lift p99 ≤11.535 of 255 and maximum <12 (alpha-check.json).
- Actual full assembly 26 mesh nodes / 15,316 tris. Front, back and 30° visually inspected; visible part seams intentional. No game engine, skinning, Cubism or physical mobile test. No claim of fully rigged model or all-pose assembly acceptance.
