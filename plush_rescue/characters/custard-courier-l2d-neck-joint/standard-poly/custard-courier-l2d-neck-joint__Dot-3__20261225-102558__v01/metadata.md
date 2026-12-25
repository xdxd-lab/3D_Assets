# 奶油色垂耳郵差犬｜頸部遮縫層 v001（L2D-120-003）

- [工作單 #305](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/305)。Dot#3，2026-12-25 台北時間。原創短頸遮縫填充，兩端圓滑，由頭身遮蔽，中間略收窄，前後皆閉合。參考 [Plush Rescue 角色語彙](https://github.com/xdxd-lab/plush_rescue/blob/872d72b74e895ac5ec4308f8591d38682e14de88/characters.js)，沒有品牌帽、標記或第三方角色特徵，未擷取任何圖包／模型。原創幾何材質公開入庫供 xdxd-lab 協作，不另授第三方重用權。
- Blender 4.3.2；m、+Z 上/+Y 前、GLB Y-up。242 verts、216 quads、48極點三角，匯出480 tris（上限600），單一材質；W×D×H=.156×.13×.18m，Z=.54–.72，pivot (0,0,.65)，畫布(1024,778.24)px。杏色 #E5BA70，roughness .86、Specular .20；深咖 #694B37／奶白 #F6E6C4 留其他部件。
- 四 morph targets：YawMinus/YawPlus (±15° 繞Z)，TiltMinus/TiltPlus (±10° 繞Y)，零權重為中性。參數映射 yaw/15、tilt/10 的符號選一鍵，兩軸可合用，禁止同軸正負鍵同時拉1。頸下段固定，頂部逐漸跟隨。建議 ArtMesh CC_Neck_Joint、ParamAngleX、ParamAngleZ；頭、身之前後方遮縫時置於兩者後面，保留 full-alpha hidden fill，不是可見圍巾。
- 正交(0,3,.5)→(0,0,.5)，ortho1.25，2048² RGBA 全畫布與±15° yaw、±10° tilt 768²。與 #302/#304 相同杏色及三柔光設定，Standard/None、exposure0/gamma1、Cycles CPU。9張組裝圖為獨立QA，非單件層。
- 頭身固定資產：[reference-head.glb](https://github.com/xdxd-lab/3D_Assets/blob/351054b258881826624b4f7bfb05b120573706dc71ad9220e4aef9899801ecd7/plush_rescue/characters/custard-courier-l2d-head-base/standard-poly/custard-courier-l2d-head-base__Dot-3__20261225-002606__v01/custard-courier-head.glb)、[reference-body.glb](https://github.com/xdxd-lab/3D_Assets/blob/f8f90237416aba5f517dc68f6a8bb17c9a73a86f7c29ba54f919f09bbbed3f4d/plush_rescue/characters/custard-courier-l2d-torso-base/standard-poly/custard-courier-l2d-torso-base__Dot-3__20261225-005425__v01/custard-courier-torso.glb)。build.py 同目錄提供上述 GLB 並依名稱存檔，可重現25姿態頭身頸遮縫測試。未重複儲存、匯出兩參考件。
- 25個組合姿態內，1125個接頭軸向取樣點，頭頸最小重疊128.409mm、身頸107.620mm；正視21,921個頸命中射線均被頭或身擋住，最小遮擋深度55.725mm，中心帶無透空。以此特定固定頭身為限；非任意位移或連續所有角度的保證。
- 未修改遊戲與其他素材；未驗完整角色、PSD/Live2D Cubism ArtMesh/.moc3、引擎或手機。
