# 雲階小象｜左小腿 · Cloud Elephant Left Shin
Workspace #395 / L2D-120-093 / Dot#2 / v01

原創霧藍短粗小腿，膝到踝柔和收窄，保持小象厚實柔軟輪廓。自製環形拓撲，不使用外部圖包、第三方模型，不宣稱第三方 IP 授權。獨立新版本。
- 362 頂點、720 triangles（≤750）、單一霧藍 #91ACBF 材質，roughness .86，尺寸102×94×173 mm。
- 米、+Z 上、+Y 前、左 X<0；GLB Y-up。膝 pivot (-.10,0,.16)m、踝 (-.10,0,.05)m，軸距110mm；膝上隱藏35mm、踝下28mm。2048畫布左上原點膝(1187.840,1581.056)px、踝(1187.840,1761.280)px。
- BLEND 1/10/20/30 幀 0/−30/+30/0° Y 軸示意；GLB 中性靜態，透過 pivot 旋轉。獨立圖三態2048² RGBA、±15°768²；共用相機(0,3,.5)→(0,0,.5)、ortho1.25、三柔光、Standard/None。
- ArtMesh CE_Shin_L、ParamShinLAngle，膝在大腿遮擋前，踝在腳掌後。實際大腿及灰足代理只在 QA 圖，不納入正式 BLEND/GLB；未測實際腳掌、Cubism、遊戲引擎或完整骨架。

## 固定參考與重跑
#388 左大腿，固定 SHA 14edfedde7ab9f145ac3e1afb3570b54cc1a93c43f8f4faa095951dc3b14509b (cloud-elephant-thigh-l.glb → reference-thigh-l.glb)。置於腳本目錄，參考件不重複入庫。建立 delivery/，Blender background 執行 build.py、verify.py、chain.py，再 Python 執行 validate_images.py。
