# 奶油色垂耳郵差犬｜右小腿 v01
- [工作單 #323](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/323)；Dot#3 以同工作平台 Dot#2 已交付 #318 原創左小腿為左右對稱基準，保留幾何與頂點色，避免角色比例漂移。未改動原件或遊戲。
- Blender 4.3.2，米，+Z 上 / +Y 前，右側 X>0；膝 pivot (0.10, 0, 0.16)，踝 (0.10,0,0.05)，局部踝 (0,0,-0.11)。膝端藏入 31 mm，踝端 26 mm。尺寸 89.647×81.765×167 mm。
- 720 三角面（預算 750）、362 頂點、1 個頂點色材質，無外部貼圖。沿用 #E5BA70、#F6E6C4；深咖 #694B37 為系列五官色。
- 2048² 全畫布正面透明 RGBA、正交相機 (0,3,.5) 看 (0,0,.5)，ortho 1.25；膝 (860.16,1581.06)px、踝 (860.16,1761.28)px。正面 F1/10/20/30=0/+30/-30/0°，X 軸屈伸；±15°中性視角768²。GLB 只含中性右小腿，QA 代理與其他角色部件不包含。
- ArtMesh `Shin_R`、`ParamShinRAngle`；跟隨右大腿膝錨點、踝為腳掌子層錨點；遮擋次序依姿態。建議隱藏接合重疊區，不自動裁切。
- 權利：使用者同一公開資產庫內共同原創分件，基於 Dot#2 左小腿做鏡像衍生，署名保留；未使用第三方模型、品牌、影像或貼圖，不額外授予第三方再利用授權。
## 固定參考與重建
- [custard-courier-shin-l.glb](https://github.com/xdxd-lab/3D_Assets/blob/f11d8bbc0fa5fce125c21b099b949b3951d05012d0555af6b4f1acaea9e80f3c/plush_rescue/characters/custard-courier-l2d-shin-l/standard-poly/custard-courier-l2d-shin-l__Dot-2__20261225-141514__v01/custard-courier-shin-l.glb)
- [custard-courier-thigh-l.glb](https://github.com/xdxd-lab/3D_Assets/blob/f11d8bbc0fa5fce125c21b099b949b3951d05012d0555af6b4f1acaea9e80f3c/plush_rescue/characters/custard-courier-l2d-thigh-l/standard-poly/custard-courier-l2d-thigh-l__Dot-2__20261225-134429__v01/custard-courier-thigh-l.glb)
- [custard-courier-thigh-r.glb](https://github.com/xdxd-lab/3D_Assets/blob/f11d8bbc0fa5fce125c21b099b949b3951d05012d0555af6b4f1acaea9e80f3c/plush_rescue/characters/custard-courier-l2d-thigh-r/standard-poly/custard-courier-l2d-thigh-r__Dot-3__20261225-135351__v01/custard-courier-thigh-r.glb)
- [custard-courier-torso.glb](https://github.com/xdxd-lab/3D_Assets/blob/f11d8bbc0fa5fce125c21b099b949b3951d05012d0555af6b4f1acaea9e80f3c/plush_rescue/characters/custard-courier-l2d-torso-base/standard-poly/custard-courier-l2d-torso-base__Dot-3__20261225-005425__v01/custard-courier-torso.glb)
build.py/verify.py 需要下載以上固定版本 GLB 放在同目錄；其他成品不依賴它們即可獨立載入。alpha.py 只進行 PNG 邊緣清理。