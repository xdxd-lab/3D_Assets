# 雲階小象｜左眼眨眼層 v001（L2D-120-078）

- [工作單 #379](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/379)。Dot#3，2026-12-25 台北。原創霧藍角色分件用深灰眼線，開、半閉、閉三態，無其他五官與品牌元素。參考 [Beast Fighter README](https://github.com/xdxd-lab/beast_fighter/blob/f8ece18d9e2deff994c58bfe020303ce2253d3f4/README.md) 專案用途，不擷取圖包、模型、第三方資產或重製舊部件。原創模型／材質公開入庫供 xdxd-lab 協作，不另授第三方重用權。
- [#375 固定頭部 GLB](https://github.com/xdxd-lab/3D_Assets/blob/e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f/beast_fighter/characters/cloud-elephant-l2d-head-base/standard-poly/cloud-elephant-l2d-head-base__Dot-3__20261225-075208__v01/cloud-elephant-head.glb) 曲面實際投影，前 +Y 3.4mm、背2.0mm。重建時下載該 GLB 為 reference-head.glb 放在 build.py 同目錄；參考頭不嵌入獨立眼睛。
- Blender 4.3.2，m、+Z 上/+Y 前，GLB Y-up；角色左 X<0（正面畫面右側）X=-.1056,Z=.80；頭表面 Y=.167023063，pivot(-.1056,.170423061,.80)m，畫布(1197.01504,532.48)px。130 verts/256 tris（上限350），1材質；開眼 W×D×H=.037×.0147199×.046m。半閉寬41高約23mm、閉眼弧寬45mm，D含曲率非薄層厚度。
- BaseColor #39485C，roughness .62、Specular .22；霧藍 #91ACBF、暖粉 #D7A9A3 留其他分件。Basis=Open，Half、Closed 兩 morph targets，預設全0；ParamEyeLOpen 1=(0,0)、.5=(1,0)、0=(0,1)，分段線性插值。ArtMesh CE_Eye_L 在頭殼之前，獨立閉合薄墨層；不保證任意混權重。
- 正交 (0,3,.5)→(0,0,.5)，ortho1.25，3×2048² RGBA全畫布不裁切，±15° 768²繞頸Z軸；Standard/None、exposure0/gamma1、三柔光與 #375 一致。另附三張頭眼 QA，不是獨立眼層。
- 未修改遊戲或既有資產；未驗 Cubism PSD/ArtMesh/.moc3、完整角色、引擎或手機。
