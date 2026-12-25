# 竹影小熊貓（新分件版）｜左上臂 v001
- [工作單 #362](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/362)，L2D-120-061。Dot#3 原創炭灰圓肩與收窄肘，保留隱藏搭接，不擷取既有 AVIF、品牌或第三方模型。原創資產公開供 xdxd-lab 協作，不另授第三方利用權。
- Blender 4.3.2，m、+Z上/+Y前，角色左 X<0（GLB Y-up）。肩 pivot(-.20,0,.57)；肘(-.245,0,.40)，軸距175.855mm，肩端隱藏59mm、肘端33mm。肩像素(1351.68,909.312)、肘(1425.408,1187.84)。尺寸170.899×122×262.008mm；362頂點、336四角面＋48三角面、匯出720 tris（≤900）；1炭灰 #37383B 材質、無外部貼圖。
- F1/10/20/30=0/+30/−30/0°肩 Y 旋轉；GLB 中性無動畫。ArtMesh BP_UpperArm_L／ParamArmLAngle；肩根藏於軀幹，肘錨隨肩轉動，接後續前臂。右側可沿 X=0 鏡像反轉面序、pivot(.20,0,.57)。
- 2048² 全透明中性／±30°，±15°768²；正交1.25m、相機(0,3,.5)→(0,0,.5)，熊貓柔光88/48/58W、Standard/None，Cycles CPU160 adaptive .012。QA實際軀幹與肘代理不匯出。
- 固定參考：[bamboo-panda-torso.glb](https://github.com/xdxd-lab/3D_Assets/blob/c5e85a90ba26df55db11c6b7ca38959d4b4bd2a34a64568cf209e28cc2e9cb4e/beast_fighter/characters/bamboo-panda-l2d-torso-base/standard-poly/bamboo-panda-l2d-torso-base__Dot-3__20261225-055254__v01/bamboo-panda-torso.glb)。下載原檔名 GLB 至同目錄，Blender background 執行 build.py、verify.py，再 Python alpha.py。
