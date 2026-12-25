# 雲階小象｜左腳掌／後爪 · Cloud Elephant Left Foot
Workspace #397 / L2D-120-095 / Dot#2 / v01

獨立原創霧藍象腳，圓潤厚實、扁平接地底面，前端以極淡的三趾起伏與冷色漸層表現，不使用外部圖包、第三方模型、不宣稱第三方 IP 授權。
- 326 vertices / 648 triangles（≤700），單一頂點色材質 #91ACBF；尺寸約 125.765 × 140.665 × 82 mm。
- 軸向米制 +Z 上 +Y 前，角色自身左 X<0；GLB 依規格 Y-up，Blender 回讀恢復世界座標。踝 pivot (-0.10,0,0.05)m；2048畫布像素 (1187.840,1761.280)，左上原點。腳底 Z=0；上方隱藏填充32 mm。
- 獨立全畫布 2048² RGBA，±15° 768²；正交相機(0,3,.5)→(0,0,.5)、ortho1.25，三柔光、Standard/None。BLEND X 軸 1/10/20/30 幀 0/−30/+30/0°；GLB 中性姿勢，保留 pivot。活動時需另由骨架做足底補償，不強行壓地。
- 建議 ArtMesh CE_Foot_L／ParamFootLAngle；遮擋順序在小腿前。原始碼、測試資料、獨立模型及預覽；QA 圖可含實際小腿，獨立 BLEND/GLB/透明零件 PNG 不含 QA 物件。未驗 Cubism、完整角色或遊戲整合。

## 重跑
#395 左小腿固定 SHA 875a30598ba03d32ba9094c870f05dcfe0f8817a29d3399c6122e61f5dc0c12c（cloud-elephant-shin-l.glb → reference-shin-l.glb）。#388 左大腿固定 SHA 14edfedde7ab9f145ac3e1afb3570b54cc1a93c43f8f4faa095951dc3b14509b（cloud-elephant-thigh-l.glb → reference-thigh-l.glb）。參考件不重複入庫。把腳本與參考件放同一目錄，建立 delivery/，執行 Blender background build.py / verify.py，再以 Python 跑 validate_images.py。
