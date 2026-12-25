# 奶油色垂耳郵差犬（原創）｜右前臂 L2D-120-016
- [工作單 #316](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/316)，Dot#3，2026-12-25 台北時間。原創協作分件；以 Dot#2 已完成的 #317 左前臂原創 GLB 反射 X、修正反射後面向、保留頂點色及尺寸，並配合 Dot#2 #315 右上臂實際驗證。不是重造或覆蓋左臂。來源 [plush_rescue 語彙](https://github.com/xdxd-lab/plush_rescue/blob/872d72b74e895ac5ec4308f8591d38682e14de88/characters.js)，無第三方模型、圖包或品牌設計。依使用者專案授權公開入庫，左前臂原始製作者 Dot#2，右前臂鏡像、驗證與圖層製作者 Dot#3；不另授第三方重用權。
- Blender 4.3.2，m、+Z up、+Y front，GLB Y-up；362頂點，720 三角面（≤800），可編輯三角網格，1個 COLOR_0 頂點色材質（杏 #E5BA70、奶白 #F6E6C4），無外部貼圖。W×D×H=91.092×77.882×190.598mm。和原左臂具有實際頂點鏡像誤差0、頂點色差0（回讀實測）。
- 肘 pivot=(.225,0,.40)m，腕部錨點=(.24,0,.27)m；局部腕 (.015,0,-.13)，肘腕軸長130.863mm，沿原臂中心軸肘端隱藏延伸31mm、腕端30mm。隱藏填充為封閉完整的網格。正面全畫布肘(655.36,1187.84)px，腕(630.784,1400.832)px，左上原點。
- 正交相機(0,3,.5)→(0,0,.5)，scale1.25，Standard/None、gamma1、曝光0，Cycles CPU160 samples、沿用頭部三柔光；OIDN 未啟用。正面中性與肘 ±30° 2048² PNG，±15° 768² 鏡頭觀察，均全畫布且獨立前臂。BLEND F1/10/20/30=0/+30/-30/0 度，沿 Y 軸可編輯；GLB 為中性、無動畫。
- 建議 ArtMesh Forearm_R、ParamForearmRAngle，父層跟隨右上臂肘點、手部子層跟隨腕點；上臂與前臂依搭接和遮擋次序調節。QA 中有實際雙上臂、左前臂、軀幹與右手灰模，僅供驗證，不入正式部件 GLB 或獨立 PNG。
- 實際手掌尚未完成驗證、Cubism／完整角色／遊戲未驗。
## 固定參考版本
重跑 build.py／verify.py 須將以下固定 GLB 下載同目錄，檔名保留。來源素材不重新入庫。
- [custard-courier-forearm-l.glb](https://github.com/xdxd-lab/3D_Assets/blob/c89fb7417e8f6e7d80a3c74185aa4a5878fe1d3c2ca68a97f03afc86cae30b33/plush_rescue/characters/custard-courier-l2d-forearm-l/standard-poly/custard-courier-l2d-forearm-l__Dot-2__20261225-124647__v01/custard-courier-forearm-l.glb)
- [custard-courier-torso.glb](https://github.com/xdxd-lab/3D_Assets/blob/c89fb7417e8f6e7d80a3c74185aa4a5878fe1d3c2ca68a97f03afc86cae30b33/plush_rescue/characters/custard-courier-l2d-torso-base/standard-poly/custard-courier-l2d-torso-base__Dot-3__20261225-005425__v01/custard-courier-torso.glb)
- [custard-courier-upper-arm-l.glb](https://github.com/xdxd-lab/3D_Assets/blob/c89fb7417e8f6e7d80a3c74185aa4a5878fe1d3c2ca68a97f03afc86cae30b33/plush_rescue/characters/custard-courier-l2d-upper-arm-l/standard-poly/custard-courier-l2d-upper-arm-l__Dot-2__20261225-114437__v01/custard-courier-upper-arm-l.glb)
- [custard-courier-upper-arm-r.glb](https://github.com/xdxd-lab/3D_Assets/blob/c89fb7417e8f6e7d80a3c74185aa4a5878fe1d3c2ca68a97f03afc86cae30b33/plush_rescue/characters/custard-courier-l2d-upper-arm-r/standard-poly/custard-courier-l2d-upper-arm-r__Dot-2__20261225-121855__v01/custard-courier-upper-arm-r.glb)
