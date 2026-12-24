# 竹影小熊貓｜軀幹基底 v001（L2D-120-050）

- [工作單 #350](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/350)。Dot#3，2026-12-25 台北時間。原創新分件版，柔和梨形腹部、完整背面、隱藏肩髖填充，無頭、四肢、衣物或烘焙五官。參考 [Beast Fighter README](https://github.com/xdxd-lab/beast_fighter/blob/f8ece18d9e2deff994c58bfe020303ce2253d3f4/README.md) 角色演出語彙，未抽取或重製現有零件、圖包、第三方模型、品牌元素。原創模型/材質公開入庫供 xdxd-lab 協作，未另授第三方重用權。
- Blender 4.3.2，m、+Z 上/+Y 前，GLB Y-up。W×D×H=.40×.30×.43 m、Z=.245–.675、pivot/中心 (0,0,.46) m。738 verts、704 quads、64極點三角、匯出1472 tris（上限1600）、1材質。完整閉合 hidden fill。
- 肩 X±.20,Z=.57，髖 X±.10,Z=.28，Y=0；左側 X<0、右側 X>0。肩代理插入 X±.145、髖代理上緣 Z=.335；以數值接觸條帶確認 ≥.025m 重疊（實際肢體未測）。
- 全畫布 pivot (1024,1089.536) px（左上原點），相機 (0,3,.5)→(0,0,.5)，ortho1.25，正面2048² RGBA（透明不裁切），±15° 768²。暖白 #F2EBDD，炭灰 #37383B/竹青 #7BA286 留獨立部件。roughness .86、Specular .20；三柔光與 #351 頭相同、Standard/None、exposure0/gamma1、Cycles CPU。建議 ArtMesh BP_Torso_Base、ParamBodyAngleX/ParamBodyAngleY，後側肢體置後，頭頸/部分前肢在前。
- 實際 [#351 頭部固定版](https://github.com/xdxd-lab/3D_Assets/tree/25538c8ce0d33bf158c48550f3943377cfb423957a2cac1d02a6cd6fe1d2b29c/beast_fighter/characters/bamboo-panda-l2d-head-base/standard-poly/bamboo-panda-l2d-head-base__Dot-3__20261225-052354__v01) 未改縮放或位移，僅靜態 QA。build.py 若同目錄有其 GLB（reference-head.glb）即重現頭身組裝檢查，不重複交付頭。
- 附 .blend、GLB、透明預覽與驗證程式、JSON。未修改現有素材/遊戲。尚未完成 PSD、Cubism ArtMesh/.moc3、實際肢體接合、完整角色變形、引擎或手機實測。
