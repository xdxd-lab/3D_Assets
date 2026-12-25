# 極光雪地小熊（原創）｜左大腿 v001
- [工作單 #344](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/344)（L2D-120-043）。Dot#2 原創圓潤短熊腿，雪白毛絨寬髖、收窄膝端，保持軀幹的可愛體型。參考冰湖角色用途，未擷取既有 AVIF、品牌或第三方模型；原創素材公開入庫供 xdxd-lab 協作，未另授第三方再利用權。
- Blender 4.3.2、m、+Z 上/+Y 前，角色左 X<0，GLB Y-up。髖 pivot(-.10,0,.28)、膝(-.10,0,.16)，髖膝距120mm；軸向髖端隱藏63mm、膝端33mm。整體 W×D×H=.140×.128×.216m；362頂點、720 tris（≤800）、1雪白#EEECE5材質，roughness .86、Specular IOR .20。無外部貼圖。
- 中性及髖Y旋轉±30°，F1/10/20/30=0/−30/+30/0；GLB 中性無動畫，Blender 獨立旋轉 keyframes。右腿可從固定版本 X 鏡像、反轉面序，pivot(.10,0,.28)；後續小腿依實際膝端搭接。
- 正交相機(0,3,.5)看(0,0,.5)，ortho1.25，正面2048²中性/±30°、±15°768²，RGBA 不裁切，髖像素(1187.840,1384.448)，膝(1187.840,1581.056)。沿用極光小熊白色三柔光、Standard/None exposure0。Cycles CPU48主圖、32斜視、24 QA。
- 建議 ArtMesh AB_Thigh_L / ParamThighLAngle；髖藏於軀幹，膝端與小腿重疊，子小腿跟隨髖旋轉後的膝。完整隱藏填充；不含真實軀幹與灰膝代理。未驗真正小腿接合、Cubism/遊戲。
- 重跑：下載固定 [#324 軀幹 GLB](https://github.com/xdxd-lab/3D_Assets/blob/0cf76f44bdfa67e157c595b0c499257462142a4df7f2e571041f3ee0eecca072/whackamole_polarbear/characters/aurora-bear-l2d-torso-base/standard-poly/aurora-bear-l2d-torso-base__Dot-3__20261225-032232__v01/aurora-bear-torso.glb) 成為 reference-torso.glb，與 build.py、verify.py、validate_images.py 放同一新工作目錄，建立 delivery/。前兩支 Blender background，再執行 Python PNG 驗證。
