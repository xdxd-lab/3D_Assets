# 奶油色垂耳郵差犬｜左腳掌／後爪 v01

- [工作單 #326](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/326)，Dot#2 原創分件；依共同角色比例、錨點及色票，不擷取第三方模型或品牌，不修改遊戲。
- Blender 4.3.2、GLB 2.0，三張2048² RGBA 全畫布，另三張1024² QA。含 #318 已交付小腿幾何的灰色 QA 副本，預設隱藏，不進正式透明層與 GLB。
- Blender +Z上、+Y前，角色自身左側 X<0（正面畫面右側）；踝 pivot (-.10,0,.05)m、腳底 Z=0，19 個平面接地頂點。腳掌向 +Y 延伸，頂端 .032m 隱藏填充；整體寬 .103882、前後 .132612、高 .082000m，保留 .025m 以上踝端重疊。
- 648 三角面（≤700），326 頂點、342面、單一 COLOR_0 頂點色材質。杏色 #E5BA70、奶白 #F6E6C4、深咖 #694B37 淺趾紋；無外部貼圖。
- 正交相機 1.25m、(0,3,.5)看(0,0,.5)，踝投影 (1187.84,1761.28)px（2048² 左上原點）。F1/10/20/30=0/−30/+30/0°（X 軸踝屈伸），QA 斜視30°；GLB 中性無動畫。建議 ArtMesh `Foot_L`、`ParamFootLAngle`，踝跟隨髖→膝階層轉換，站姿地面固定，動作時須由上層根骨位移或 IK 控制接地；不能把任意踝旋轉都視為腳掌固定地面。
- [#318 實際小腿固定 SHA](https://github.com/xdxd-lab/3D_Assets/tree/f11d8bbc0fa5fce125c21b099b949b3951d05012d0555af6b4f1acaea9e80f3c/plush_rescue/characters/custard-courier-l2d-shin-l/standard-poly/custard-courier-l2d-shin-l__Dot-2__20261225-141514__v01)，本次僅複製 QA 幾何，未修改原檔。
- 原創自製網格、材質、渲染，依使用者既有資產庫授權公開存放，不額外授予第三方再利用授權；Cubism、遊戲整合及整身 IK 尚未驗。
