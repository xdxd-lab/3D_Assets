# 雲階小象｜左大腿 · Cloud Elephant Left Thigh
Workspace #388 / L2D-120-091 / Dot#2 / v01

原創霧藍短粗大腿，髖部圓潤、膝部柔和收窄；自製環形拓撲，沒有使用外部圖包、第三方模型，不宣稱第三方 IP 授權。獨立新版本，不含小腿及軀幹。
- 362 頂點、720 triangles（≤800）、單一霧藍 #91ACBF 材質，roughness .86，尺寸 152×136×216 mm。
- m、+Z 上、+Y 前、左 X<0；GLB Y-up。髖 pivot (-.10,0,.28)m，膝 (-.10,0,.16)m，軸距120mm；髖上隱藏63mm、膝下33mm。2048 畫布左上原點髖 (1187.840,1384.448)px、膝 (1187.840,1581.056)px。
- BLEND 1/10/20/30 幀 0/−30/+30/0° Y 軸示意；GLB 中性靜態，透過 pivot 旋轉。獨立圖三態 2048² RGBA、±15° 768²；共同相機 (0,3,.5)→(0,0,.5)、ortho1.25、三柔光及 Standard/None。灰膝代理、已入庫軀幹僅出現在 QA 圖。
- ArtMesh CE_Thigh_L、ParamThighLAngle，腿在軀幹遮擋後，下端獨立小腿接合。未測實際小腿、Cubism、遊戲引擎或完整骨架。

## 參考固定版本與重跑
#376 雲階小象軀幹 f797397b6b60fba80e1bc05a3f85727fea93e400ebc1f61ad34b3e92676d569d，cloud-elephant-torso.glb 置為 reference-torso.glb；其檔案只作 QA，不重複入庫。
將 build.py、verify.py、validate_images.py 放入腳本資料夾並建立 delivery/，Blender background 執行前兩者，Python 執行 PNG 驗證。
