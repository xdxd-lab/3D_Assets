# 奶油色垂耳郵差犬｜左大腿 v01

- [工作單 #322](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/322)，Dot#2 原創分件，依共用比例、錨點及色票。未擷取第三方模型、品牌或既有圖包；不修改遊戲。
- Blender 4.3.2、GLB 2.0、正面及 ±15° 2048² RGBA 完整畫布、三張 1024² 關節 QA。QA 使用實際 #304 軀幹幾何副本與小腿灰模，預設隱藏，不列入 GLB 或正式透明層。原軀幹未修改。
- Blender +Z 上、+Y 前；角色本身左側 X<0（正面畫面右方）。髖 pivot (-0.10,0,0.28)m，膝 (-0.10,0,0.16)m，軸長 .12m，局部膝 (0,0,-.12)m；髖端隱藏延伸 .057m、膝端 .030m，保留不少於 .025m 軸向接合。
- 720 三角面（≤800），362 頂點、380 面；單一 COLOR_0 頂點色材質，尺寸 .117059×.109647×.207000m；杏色 #E5BA70、奶白 #F6E6C4（#694B37 為系列五官色），無外部貼圖。
- 正交相機 1.25m、(0,3,.5) 看 (0,0,.5)；髖投影 (1187.84,1384.45)px、膝 (1187.84,1581.06)px（2048² 左上原點）。F1/10/20/30=0/-30/+30/0°。建議 ArtMesh `Thigh_L`、`ParamThighLAngle`；膝及後續小腿、腳掌須跟隨髖父層變換，不以固定畫布膝點獨立旋轉。軀幹遮覆髖根，大腿與小腿遮擋次序依姿勢與實際裝配，GLB 為中性無動畫。
- 實際軀幹來源：[原始 #304 固定 SHA](https://github.com/xdxd-lab/3D_Assets/tree/f8f90237416aba5f517dc68f6a8bb17c9a73a86f7c29ba54f919f09bbbed3f4d/plush_rescue/characters/custard-courier-l2d-torso-base/standard-poly/custard-courier-l2d-torso-base__Dot-3__20261225-005425__v01)，GLB blob 92c6cd3b19b5fd16475d812542390265fc926d90b1c259b5119607fb4af0d4e8；本機下載 SHA-256 9524d0bed0e01fc0e8bde775dd45644aa7896a0215cb099efac9a333854f69d8。
- 原創自製網格、材質、渲染，依使用者既有資產庫授權公開存放，沒有額外第三方再利用授權。實際小腿、Cubism、遊戲整合未驗。
