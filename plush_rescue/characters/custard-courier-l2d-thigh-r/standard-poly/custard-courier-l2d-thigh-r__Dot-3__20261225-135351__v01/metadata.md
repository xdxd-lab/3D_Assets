# 奶油色垂耳郵差犬（原創）｜右大腿 L2D-120-020
- [工作單 #320](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/320)，Dot#3，2026-12-25 台北。原創協作分件：Dot#2 #322 左大腿原創 GLB 世界 X 反射，修正面向，保留原頂點色；Dot#3 製作鏡像、驗證實際軀幹搭接與透明層。依使用者專案授權公開存放，不另授第三方重用權。概念 [plush_rescue](https://github.com/xdxd-lab/plush_rescue/blob/872d72b74e895ac5ec4308f8591d38682e14de88/characters.js) 布偶語彙，不擷取第三方模型、圖包、品牌造型；其他成果未覆寫。
- Blender 4.3.2，m、+Z up、+Y front，GLB 原生 Y-up。362頂點、720三角面（≤800），可編輯三角網格，1材質 COLOR_0 頂點色杏色 #E5BA70、奶白 #F6E6C4，無外部貼圖。W×D×H=117.059×109.647×207.000mm；實際鏡像頂點與顏色差0。
- 角色自身右 X>0；髖 pivot=(.10,0,.28)，膝=(.10,0,.16)，局部膝(0,0,-.12)，軸長120mm。髖端隱藏延伸57mm，膝端30mm，閉合填充。髖畫布(860.16,1384.448)px、膝(860.16,1581.056)px，左上原點。髖旋轉 Y 軸，BLEND F1/10/20/30=0/+30/-30/0；GLB 中性無動畫。
- 建議 ArtMesh Thigh_R、ParamThighRAngle，跟隨軀幹髖點；膝子層與小腿、腳掌繼承父變換。軀幹遮住髖藏根；小腿遮擋次序依實際裝配。正交相機(0,3,.5)→(0,0,.5)、scale1.25；Standard/None、gamma1、曝光0，共同柔光 Cycles CPU160 samples。中性和髖±30° 2048²、±15°相機768²，獨立完整透明畫布。三張1024² QA 含真實軀幹、雙大腿及小腿灰模，參考物不入正式 GLB 或透明圖。
- 實際軀幹髖接合已驗；小腿尚未交件，膝驗證為代理。Cubism／全身整合／遊戲及實機未驗。
## 固定參考版本
重跑 build.py/verify.py 下載以下 GLB 至相同目錄，保留檔名；參考物不另入庫。
- [custard-courier-thigh-l.glb](https://github.com/xdxd-lab/3D_Assets/blob/fc2843721d39773215c9d626423782210153421ba159031ee49c1e868376ade7/plush_rescue/characters/custard-courier-l2d-thigh-l/standard-poly/custard-courier-l2d-thigh-l__Dot-2__20261225-134429__v01/custard-courier-thigh-l.glb)
- [custard-courier-torso.glb](https://github.com/xdxd-lab/3D_Assets/blob/fc2843721d39773215c9d626423782210153421ba159031ee49c1e868376ade7/plush_rescue/characters/custard-courier-l2d-torso-base/standard-poly/custard-courier-l2d-torso-base__Dot-3__20261225-005425__v01/custard-courier-torso.glb)
