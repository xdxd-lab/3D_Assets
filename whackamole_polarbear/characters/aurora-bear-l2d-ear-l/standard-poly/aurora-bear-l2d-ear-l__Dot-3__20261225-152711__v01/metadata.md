# 極光雪地小熊｜左耳可動層 v01
- [工作單 #329](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/329)，Dot#3 原創圓耳，雪白柔軟外緣、冷灰藍凹內耳，以 [whackamole_polarbear](https://github.com/xdxd-lab/whackamole_polarbear/blob/e278e061631a4e6649858cec4d49be7704d32c92/README.md) 冰湖語彙為概念參考。未擷取既有 AVIF、第三方模型或品牌。
- Blender 4.3.2，m/+Z上/+Y前，角色自身左 X<0；獨立耳根 pivot(-.18,0,.87)，圓心(-.205,0,.908)。圓耳 110×59×110mm，354 原始頂點、320四角面/64三角面、GLB 704 tris（≤900）、386匯入頂點（材質邊界拆點）。內外耳兩獨立材質 #EEECE5 / #B7CDD8，五官系列 #384A54，無外部貼圖。
- F1/10/20/30/40/50：0、X+35°、X-35°、Y+25°、Y-25°、0；GLB 僅中性，不含動畫。右耳可依原件 X 鏡像、反轉面序、pivot(+.18,0,.87)，保持材質與圓心對稱。
- 共用2048²全畫布，正交相機(0,3,.5)看(0,0,.5)、ortho1.25；耳根投影(1318.912,417.792)px。±15°中性768²。與頭部一致三柔光與 Standard 色彩。
- ArtMesh `AB_Ear_L`、`ParamEarLFlip`、`ParamEarLTilt`；根部藏在頭殼後，圓耳內側獨立材質，保留完整 hidden fill。
- 來源與權利：同一工作平台原創獨立網格與材質，公開入庫供 xdxd-lab 協作，不額外授予第三方再利用權。未改遊戲及舊版。
## QA 固定參考
- [aurora-bear-eye-l.glb](https://github.com/xdxd-lab/3D_Assets/blob/65c60239c6276a46d176afa2cf1440777ec2b69eb14fbd33cc6170a1c41dcc55/whackamole_polarbear/characters/aurora-bear-l2d-eye-l/standard-poly/aurora-bear-l2d-eye-l__Dot-3__20261225-035307__v01/aurora-bear-eye-l.glb)
- [aurora-bear-eye-r.glb](https://github.com/xdxd-lab/3D_Assets/blob/65c60239c6276a46d176afa2cf1440777ec2b69eb14fbd33cc6170a1c41dcc55/whackamole_polarbear/characters/aurora-bear-l2d-eye-r/standard-poly/aurora-bear-l2d-eye-r__Dot-3__20261225-042310__v01/aurora-bear-eye-r.glb)
- [aurora-bear-head.glb](https://github.com/xdxd-lab/3D_Assets/blob/65c60239c6276a46d176afa2cf1440777ec2b69eb14fbd33cc6170a1c41dcc55/whackamole_polarbear/characters/aurora-bear-l2d-head-base/standard-poly/aurora-bear-l2d-head-base__Dot-3__20261225-025326__v01/aurora-bear-head.glb)
- [aurora-bear-mouth.glb](https://github.com/xdxd-lab/3D_Assets/blob/65c60239c6276a46d176afa2cf1440777ec2b69eb14fbd33cc6170a1c41dcc55/whackamole_polarbear/characters/aurora-bear-l2d-mouth-forms/standard-poly/aurora-bear-l2d-mouth-forms__Dot-3__20261225-045453__v01/aurora-bear-mouth.glb)
- [aurora-bear-neck.glb](https://github.com/xdxd-lab/3D_Assets/blob/65c60239c6276a46d176afa2cf1440777ec2b69eb14fbd33cc6170a1c41dcc55/whackamole_polarbear/characters/aurora-bear-l2d-neck-joint/standard-poly/aurora-bear-l2d-neck-joint__Dot-2__20261225-151451__v01/aurora-bear-neck.glb)
- [aurora-bear-torso.glb](https://github.com/xdxd-lab/3D_Assets/blob/65c60239c6276a46d176afa2cf1440777ec2b69eb14fbd33cc6170a1c41dcc55/whackamole_polarbear/characters/aurora-bear-l2d-torso-base/standard-poly/aurora-bear-l2d-torso-base__Dot-3__20261225-032232__v01/aurora-bear-torso.glb)
build.py 在同目錄讀入以上固定 GLB 作組裝 QA；正式 GLB、Blend、透明層不含它們。