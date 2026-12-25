# 極光雪地小熊（原創）｜左小腿 v001
- [工作單 #346](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/346)（L2D-120-045）。Dot#2 原創雪白圓潤短小腿、膝側柔和延伸、收窄踝端，配合同角色圓腿輪廓。未擷取既有 AVIF、品牌或第三方模型。原創素材公開入庫供 xdxd-lab 協作，未另授第三方再利用權。
- Blender 4.3.2，m、+Z 上/+Y 前，角色左 X<0；GLB Y-up。膝 pivot(-.10,0,.16)，踝(-.10,0,.05)，局部踝(0,0,-.11)，膝踝距110mm。膝端隱藏35mm、踝端28mm，整體 W×D×H 98×88×173mm；362頂點、720 tris（≤750）、1雪白#EEECE5材質，roughness .86、Specular IOR .20，無貼圖。
- 中性及膝Y轉±30°，F1/10/20/30=0/−30/+30/0；GLB 中性無動畫，Blender 有獨立旋轉 keyframes。右側可按 X 鏡像、反轉面序、pivot(.10,0,.16)。踝錨跟隨膝轉動；站姿不代表任意屈膝角足端自動貼地。
- 2048²正面中性/±30°，±15°768²，RGBA透明完整畫布；相機(0,3,.5)→(0,0,.5)，ortho1.25，膝投影(1187.840,1581.056)px、踝(1187.840,1761.280)px。雪熊共用白色三柔光、Standard/None exposure0，Cycles CPU48/32、QA24。
- ArtMesh AB_Shin_L／ParamShinLAngle；與實際大腿疊合，足端留接合。灰足代理不入成品；未驗真正足掌接合、完整 IK、Cubism 或遊戲。
- 重跑：下載固定 [#344 左大腿 GLB](https://github.com/xdxd-lab/3D_Assets/tree/b51fbb214031f5764945bdca1805f5381ff8912b7548cfed7aec8b0b633e0bbc/whackamole_polarbear/characters/aurora-bear-l2d-thigh-l/standard-poly/aurora-bear-l2d-thigh-l__Dot-2__20261225-184522__v01) 為 reference-thigh-l.glb；與 build.py、verify.py、chain.py、validate_images.py 放在新工作目錄，建立 delivery/，前三支 Blender background，再 Python 驗 PNG。
