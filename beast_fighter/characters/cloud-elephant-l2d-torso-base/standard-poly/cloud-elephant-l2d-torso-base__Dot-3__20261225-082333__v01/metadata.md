# 雲階小象｜軀幹基底 v001（L2D-120-074）

- [工作單 #376](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/376)。Dot#3，2026-12-25 台北時間。原創霧藍圓潤軀幹，飽滿下腹、完整背面與肩髖隱藏填充，無頭、四肢或服裝。參考 [Beast Fighter README](https://github.com/xdxd-lab/beast_fighter/blob/f8ece18d9e2deff994c58bfe020303ce2253d3f4/README.md) 角色演出語彙，未擷取既有圖包／模型、第三方品牌，未覆寫現有零件。原創模型／材質公開入庫供 xdxd-lab 協作，不另授第三方重用權。
- Blender 4.3.2，m、+Z 上/+Y 前，GLB Y-up；W×D×H=.40×.31×.43 m、Z=.245–.675、pivot (0,0,.46)，738 verts、704 quads、64極點三角、1472 tris（上限1600），1材質。完整閉合 hidden fill。
- 左側 X<0、右側 X>0；肩 X±.20,Z=.57，髖 X±.10,Z=.28，Y=0。肩代理插入 X±.145、髖代理上緣 Z=.335，以接觸條帶確認 ≥25mm overlap。真實肢體未驗。
- pivot (1024,1089.536) px（左上原點）；正交 (0,3,.5)→(0,0,.5)，ortho1.25，2048² RGBA全畫布、±15° 768²預覽。霧藍 #91ACBF，暖粉 #D7A9A3／深灰 #39485C 留獨立部件；roughness .86、Specular .20。與 #375 同燈光、Standard/None、exposure0/gamma1、Cycles CPU。建議 ArtMesh CE_Torso_Base、ParamBodyAngleX/ParamBodyAngleY，後側肢體置後，頭頸及部分前肢在前。
- [#375 實際頭部固定 GLB](https://github.com/xdxd-lab/3D_Assets/blob/e688fbf1a9fd2db9505c8467702dd24b69605581dd9101a0fd0f553dce5c3d8f/beast_fighter/characters/cloud-elephant-l2d-head-base/standard-poly/cloud-elephant-l2d-head-base__Dot-3__20261225-075208__v01/cloud-elephant-head.glb) 無縮放或位移，僅靜態 QA。重建時下載為同目錄 reference-head.glb，build.py 可重現頭身組裝與驗證，不重複交付頭。
- 未修改遊戲／現有素材；未驗 PSD、Cubism ArtMesh/.moc3、完整角色變形、實際肢體、引擎或手機。
