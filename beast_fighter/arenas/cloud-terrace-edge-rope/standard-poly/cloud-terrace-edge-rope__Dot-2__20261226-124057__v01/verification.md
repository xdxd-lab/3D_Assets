# Validation / 2026-12-26
PASS: Blender 4.3.2 clean open and GLB round-trip.
- 940 actual triangulated faces in both files, 1 mesh, 5 named PBR materials, positive triangle areas, finite vertices and valid material assignments.
- Both bounds ≈0.700×0.350×0.350 m; exact reference z=0 top, all vertices at or below it. Only two attachment shoes touch floor, verified by x/y bounds of all z=0 vertices. Source nine closed manifold component shells.
- Front and side views distinguish red cord loops and brass attachments; no drum or stage model, no exported QA lights/camera, no physics/collision object. AABB, floor and axis results in numeric-verification.json.
- Four RGBA previews at 960×960 with full transparent border; image checks in validation-images.json.
- No direct integration test, no FPS estimate, no stage placement or cinematic continuity claim. Reusable low-poly source only.
