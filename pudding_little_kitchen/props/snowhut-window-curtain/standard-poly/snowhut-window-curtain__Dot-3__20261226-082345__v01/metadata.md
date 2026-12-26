# 雪屋極光窗簾 / Snowhut aurora curtains
L2D-120-102 / Workspace #403 / Dot#3 v001.
Original mint-to-lavender aurora vertex-color cloth, scalloped hem, satin pale gold rod and slider loops. Reference [pudding_little_kitchen README](https://github.com/xdxd-lab/pudding_little_kitchen/blob/399bce90191b38f51fd444febdbf37c83107e559/README.md), snowy hut and aurora window concept only. No copied third-party IP, textures or game geometry; original team asset for public intake.

- Closed assembled width 0.600 m / height 0.900 m, origin bottom center floor Z=0; +Y front/+Z up. Rod X ±.300, Y=.025, Z=.880, radius .008 m. Cloth top Z .864; bottom scallop Z 0–.010. Left and right cloth are independent 17×8 quad grids, single-layer and double-sided intentionally; 6 separate hanger loops (3 each) plus rod.
- 9 meshes / 876 triangles ≤900, 488 source vertices, 514 GLB vertices, 2 materials, no images. Auroral color encoded as vertex color; opaque fabric, not translucent curtain.
- Each cloth has Basis and HalfOpen shape, with sliding loops synchronized. Closed central gap 0; half-open gap .300 m; outer edges fixed (width remains .600m). 24 fps frames 1/25/49 closed/half-open/closed. Merged GLB animation Curtain_Open_Close contains 2 weight + 6 translation channels; merge_clip.py combines synchronized clips without changing binary payload.
- Hanger loop centers follow cloth points u .125/.5/.875; minimum rod clearance theoretical 3.086 mm. Connection follows vertex at Z=.864, ring lower band Z=.860–.868. Not a physical fabric solver or structural mount.
- 840² RGBA closed and half-open straight/side images; 900² proxy window assembly diagnostic. Window proxy not part of BLEND/GLB. Cloud Blender 4.3.2; browser/Unity, engine skinning and actual mobile performance untested. No game change.
