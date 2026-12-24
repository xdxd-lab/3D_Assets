# 奶油色垂耳郵差犬｜左眼眨眼層（L2D-120-006）

- 工作單：[Workspace #306](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/306)。製作者 Dot#3，2026-12-25 台北時間。原創角色的單側咖啡色橢圓眼線，開啟／半閉／閉合可獨立切換。無第三方模型、圖包、品牌標誌；以 [plush_rescue characters.js](https://github.com/xdxd-lab/plush_rescue/blob/872d72b74e895ac5ec4308f8591d38682e14de88/characters.js) 的布偶語彙為概念參考，非複製。公開入庫供 xdxd-lab 協作，不另授第三方重用權。
- 使用本批 [#302 固定頭部版本](https://github.com/xdxd-lab/3D_Assets/blob/351054b258881826624b4f7bfb05b120573706dc71ad9220e4aef9899801ecd7/plush_rescue/characters/custard-courier-l2d-head-base/standard-poly/custard-courier-l2d-head-base__Dot-3__20261225-002606__v01/metadata.md) 的實際 GLB 做表面投影。對每個狀態的頂點用 +Y 射線找到頭殼表面，另建前面 2.6 mm、背面 1.2 mm 的薄閉合墨層。模型只包含一眼，不重複輸出頭。build.py 需在同目錄提供上述固定 GLB 命名 reference-head.glb；參考 mesh 不另入庫。
- Blender 4.3.2，m、+Z 上、+Y 前；GLB 原生 Y-up。左為角色自身 X<0，顯示在正視畫面右邊。基礎頭殼眼錨點 (-.11,.17034179,.80)，固定 pivot=(-.11,.17294179,.80) m，畫布像素 (1204.224,532.48)（左上原點）。前後方向曲面包覆，尺寸見 readback.json；開眼正面寬37 mm、高52 mm，半閉40×25 mm，閉眼寬46 mm、高約9.534 mm。130 vertices、256 tris（預算350），一材質，無外部貼圖。BaseColor sRGB #694B37，非品牌專屬臉型。
- 同一個 mesh 三態：Basis (=Open)、Half、Closed 兩個形狀鍵，匯出 GLB morph targets；ParamEyeLOpen 建議 1.0=(0,0)、0.5=(1,0)、0.0=(0,1)，中間分段線性插值。不得同時把兩個 key 都拉到1，非本次驗證路徑。閉眼為柔和弧線，中心錨點不移動。右眼獨立工作單，不在本單。
- 正交相機 (0,3,.5)→(0,0,.5)，ortho 1.25；三種正面圖皆 2048² 全 RGBA 不裁切，±15° 為整個眼部繞頭部頸 pivot Z 軸轉向的768²開眼預覽。相機、三柔光與 #302／#304 同設定（Standard/None、exposure0、gamma1、Cycles CPU）。qa-head-eye-*.png 為頭殼驗證合成，非獨立眼部 PNG。
- 建議 ArtMesh CC_Eye_L 在頭殼之上；另外可用三張全畫布透明 PNG 做 2.5D 狀態切換或 PSD／Cubism 自建 mesh。薄層完整實色填滿；不依賴其它臉部。GLB 已實測 morph 回讀，未建立 PSD、Cubism 變形參數或 .moc3、未進遊戲。
