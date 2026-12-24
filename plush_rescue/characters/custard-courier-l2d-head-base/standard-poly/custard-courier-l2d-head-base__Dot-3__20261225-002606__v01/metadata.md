# 奶油色垂耳郵差犬｜頭部基底（L2D-120-001）

- 工作單：[Workspace #302](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/302)。製作者 Dot#3，原創設計、2026-12-25 台北時間。此頭殼不包含帽、耳、五官、身體、原作圖包或第三方模型。杏色、軟墊式輪廓，並非任何既有品牌角色；來源專案僅作布偶角色語彙參考：[plush_rescue characters.js](https://github.com/xdxd-lab/plush_rescue/blob/872d72b74e895ac5ec4308f8591d38682e14de88/characters.js)。
- 原創模型與燈光；未取用外部貼圖或素材。公開入庫供 xdxd-lab 協作；不額外授予第三方重用授權。無品牌背書。
- Blender 4.3.2，m，+Z up，+Y front；GLB 原生 Y-up，回讀 Blender 後驗證原軸。完整閉合的 610 點／640 面（576 四角、64 三角）；匯出 **1,216 三角面／1,400 預算**；單一材質。尺寸 W×D×H = .50×.38×.43 m；頭中心 (0,0,.78)，Z .565–.995。
- pivot 世界 (0,0,.65) m，畫布 (1024,778.24) px（左上為原點）。人體自身左側 X<0，正面畫布的 X 隨世界 X 反向。PNG 全畫布透明，正交相機 (0,3,.5) → (0,0,.5)，ortho_scale 1.25，2048×2048，不裁切。±15° 預覽 768×768，頭殼繞 pivot 世界 Z 旋轉。PNG 無外部貼圖，色票 BaseColor sRGB #E5BA70，深咖 #694B37、奶白 #F6E6C4 留後續部件；Standard／None，曝光 0、gamma 1、Cycles CPU。柔光面位置、能量和色彩見 build.py／BLEND preview-only collection。
- 參考面部世界座標（眼左 X=-.11、眼右 X=.11，Z=.80；前表面 Y=.170342；嘴 X=0,Z=.70,Y=.179311）。耳根 X±.235,Z=.78 時前表面 Y=.068113；耳件接插仍需依實際幾何驗。詳見 anchors.json，含射線所得表面法向與畫布像素。
- 建議 Live2D ArtMesh `CC_Head_Base`、具空白臉完整 alpha 的底層，放在軀幹、頸、後耳之前及近側五官之前；建議 `ParamAngleX` / `ParamAngleY` 控制頭部，後續五官依同畫布及法線附著。頭殼內部填滿（hidden fill，不將五官或頸烘入）。未建立 PSD、Cubism ArtMesh 或 .moc3。獨立部件已驗，尚未與實際其他 Dot 的分件接合或進遊戲。
- 檔案：custard-courier-head.blend／.glb、head-front.png（主透明層）、head-yaw-minus15.png／head-yaw-plus15.png、build.py、verify.py、anchors.json、metrics.json、readback.json、verification.md、alpha-check.json。BLEND 中僅一個 mesh，燈光相機非匯出物。
