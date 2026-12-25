# 雲階小象｜左手掌／前爪 · Cloud Elephant Left Hand
Workspace #391 / L2D-120-089 / Dot#2 / v01

原創圓潤霧藍小象掌、低對比暖粉掌心，三瓣細微輪廓，放鬆與張開形態；不含手臂。沿用本批自製軟質環形拓撲，非既有圖包或第三方模型。可公開於 xdxd-lab 協作；不宣稱第三方 IP 授權。

- Blender 4.3.2，米、+Z 上、+Y 前、角色左 X<0；GLB Y-up。362 頂點、720 triangles（≤800），單材質及 COLOR_0。霧藍 #91ACBF、暖粉 #D7A9A3、深灰 #39485C，roughness .86。
- 腕 pivot (-.26,0,.27)m；2048畫布左上 (1449.984,1400.832)px，腕端隱藏 34mm。放鬆尺寸 W×D×H 112.118×74.647×124.000 mm；張開 138.426×70.108×133.000 mm（寬 +23.5%）。Open morph 0–1，腕根固定。
- 完整透明 RGBA 2048² 正面兩態、±15° 768²，camera (0,3,.5)→(0,0,.5)，ortho 1.25；三柔光，Standard/None exposure 0。QA 圖僅用實際左上／前臂，不包含於正式 BLEND/GLB/透明獨立掌圖。
- 建議 ArtMesh CE_Hand_L、ParamHandLOpen，腕部旋轉與 morph 獨立，手掌在前臂遮擋前。尚未驗 Cubism、遊戲、整組骨架。

## 參考固定版本與重跑
- #389 左前臂 d3bae7687d6dd34779430ad5eaf8ce7ad2431227c073d407fc5954a4416f037c (cloud-elephant-forearm-l.glb，置為 reference-forearm-l.glb)
- #385 左上臂 3ccbf857416f36f72ea989ed14852922032ddaeac4c983ba8bf403249fd85bfb (cloud-elephant-upper-arm-l.glb，置為 reference-upper-arm-l.glb)
- 將 build.py、verify.py、compound.py、validate_images.py 放在同目錄，建立 delivery/，Blender background 按序執行前三者，Python 檢查 PNG；參考件不重複入庫。
