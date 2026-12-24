# 奶油色垂耳郵差犬｜軀幹基底（L2D-120-002）

- 工作單：[Workspace #304](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/304)。製作者 Dot#3，原創設計 2026-12-25 台北時間。閉合單件軟墊式軀幹，完整腹、背、肩髖接合區，無四肢、頭、品牌標記、外部貼圖或第三方模型。本款為原創郵差犬，不是任何既有品牌角色。參考布偶感語彙：[plush_rescue characters.js](https://github.com/xdxd-lab/plush_rescue/blob/872d72b74e895ac5ec4308f8591d38682e14de88/characters.js)；原創材質與模型公開入庫供 xdxd-lab 協作，未另授第三方重用權。
- Blender 4.3.2；m，+Z up，+Y front，GLB Y-up；回讀 Blender 後比較世界軸。738 頂點，匯出 1472 三角面，預算 1600；單一材質。W×D×H=.36×.29×.42 m；軀幹中心與 pivot (0,0,.46)，Z=.25–.67。
- 固定關節：角色左 X<0、右 X>0；肩 X±.18,Z=.57，髖 X±.10,Z=.28，Y=0；虛擬肩插入平面 X±.125 及髖代理上緣 Z=.335 的接觸檢查見 metrics.json。腰及肩可藏入下一層；真實肢體裝配仍須驗收。
- Pivot 畫布 (1024,1089.536) px（左上原點）。正面 2048×2048 全畫布透明 RGBA（不裁切），正交相機 (0,3,.5)→(0,0,.5)，ortho 1.25。±15° 預覽 768²，軀幹繞世界 Z。相機、燈光、材料和色彩管理比照 #302 頭部：杏色 #E5BA70、粗糙度 .86、Specular IOR Level .20；Standard/None/exposure 0/gamma 1、Cycles CPU、三柔光（詳見 build.py）。深咖 #694B37、奶白 #F6E6C4 留其他部件。輸出沒有參考頭或肢體。
- 建議 Live2D ArtMesh CC_Torso_Base；後肢/遠側四肢後、頸部和頭部之前，前肢在其上；軀幹採完整 alpha hidden fill，不將四肢烘入。建議 ParamBodyAngleX/ParamBodyAngleY，未做 Cubism ArtMesh、PSD、.moc3。
- 已使用既有原創 #302 固定 GLB [metadata](https://github.com/xdxd-lab/3D_Assets/blob/351054b258881826624b4f7bfb05b120573706dc71ad9220e4aef9899801ecd7/plush_rescue/characters/custard-courier-l2d-head-base/standard-poly/custard-courier-l2d-head-base__Dot-3__20261225-002606__v01/metadata.md) 僅做兩部件接合 QA，無縮放／無另移動。見 head-fit.json、qa-head-body-assembly.png。不將既有頭 mesh 二次入庫，本單只有軀幹。build.py 如果同目錄提供固定 reference-head.glb 會重跑接合，不提供則只建單件。
- 驗證附 metrics.json、readback.json、head-fit.json、alpha-check.json、verification.md、build.py、verify.py；仍未完成全角色組裝、關節變形、引擎或 Live2D 實機驗證。
