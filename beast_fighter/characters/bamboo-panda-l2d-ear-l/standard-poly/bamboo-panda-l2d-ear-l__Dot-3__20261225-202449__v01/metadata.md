# 竹影小熊貓（新分件版）｜左耳可動層 v001
- [工作單 #353](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/353)，L2D-120-052。Dot#3 原創炭灰軟圓耳，連續封閉杯形輪廓，內側凹陷柔灰材質，不重做原有遊戲單耳，不擷取 AVIF／第三方模型。素材公開供 xdxd-lab 協作，未另授第三方利用權。
- Blender 4.3.2，m、+Z上/+Y前，角色左 X<0（GLB Y-up）。耳根 pivot(-.20,0,.87)，圓耳中心(-.23,0,.914)，正面直徑130mm，深69.727mm。354頂點、320四角面＋64三角面、匯出704 tris（≤900）；外耳 #37383B、內耳 #626468，2材質、無貼圖。
- 耳根像素(1351.68,417.792)，ArtMesh BP_Ear_L／ParamEarLFlip、ParamEarLTilt；耳根位於頭後方、耳輪與內耳一起轉動（材質分開；不是兩個獨立網格）。F1/10/20/30/40/50=中性、X+35/−35°、Y+25/−25°、中性。GLB 中性無動畫。右耳可沿X=0鏡像，右 pivot(.20,0,.87)。
- 2048² RGBA 全畫布5姿態及±15°768²；正交1.25m，相機(0,3,.5)→(0,0,.5)，小熊貓共用柔光 88/48/58W、Standard/None exposure0，Cycles CPU160 adaptive .012。QA 頭部不入成品。
- 固定[實際頭部](https://github.com/xdxd-lab/3D_Assets/blob/6f6fe8454fbb0e8b815471b37ea54d43116c18bc0c6d162d7e13333188d6c21d/beast_fighter/characters/bamboo-panda-l2d-head-base/standard-poly/bamboo-panda-l2d-head-base__Dot-3__20261225-052354__v01/bamboo-panda-head.glb)；重跑以原檔名放同目錄，Blender background 執行 build.py、verify.py，再 Python alpha.py。未驗 Cubism 或遊戲。
