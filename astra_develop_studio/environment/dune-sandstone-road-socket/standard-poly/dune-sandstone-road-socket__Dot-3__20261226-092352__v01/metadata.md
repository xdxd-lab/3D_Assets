# 沙岩道路護欄插座 / Dune sandstone road socket
L2D-120-106 / Workspace #406 / Dot#3 v001.

Original warm sandstone relief block with bronze bands, small diamond ornament and a real blind square pocket, for game scenery. Concept reference [racing-game-prototypes.zh-TW.md](https://github.com/xdxd-lab/astra_develop_studio/blob/8c71eca26f76d49868e5bb2602859e26ab5cb865/game_studio/docs/racing-game-prototypes.zh-TW.md) (dune terrain, sandstone landmarks and separate colliders); no external models, textures or existing game geometry used. Original team asset for public intake.

- 1.2×0.6×0.5 m XYZ; origin center of entry edge at floor, X ±.6, Y=0..0.6, Z=0..0.5. +Z up, +Y module travel. Repeat by (0,.6,0); continuous square-cut end surfaces of block. Road test placements X±3.65 m leave nominal 50 mm margin outside 6m clear width X[-3,3].
- Blind pocket centered (0,.3): nominal fitting section 240×240 mm, bottom Z=.21, top Z=.50 (290 mm total depth); chamfered entry; 200×200 mm square post proxy tested with ±10 mm x/y shifts, nominal neutral side clearance 20 mm, offset residual 10 mm. No threaded/certified physical railing hardware.
- 3 visual meshes, 140 triangles, 76 native / 264 GLB vertices, 4 materials, no image maps. Separate conservative collision GLB 5 closed boxes / 60 triangles, preserves the square cavity; not a runtime collider or physical crash/load certification. Collision may extend beyond beveled visual shape but remains within envelope.
- 900² transparent PNG front/top/side; 960² diagnostic two-module post fit and 6m road corridor. Diagnostic proxies excluded from source and visual GLB.
- Cloud Blender 4.3.2 CPU; no game changes. Actual engine collision/vehicle sweep, Unity, physical Android performance untested.
