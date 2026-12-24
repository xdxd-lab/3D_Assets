# 極光雪地小熊（原創）｜軀幹基底 v001（L2D-120-026）

- [工作單 #324](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/324)。Dot#3，2026-12-25 台北時間。新分件版冰湖同伴：雪色柔軟圓形軀幹，完整閉合腹／背／肩髖隱藏填充，不包含頭、四肢、衣物、貼圖或品牌元素。原創模型與材質公開存放供 xdxd-lab 協作，未另授第三方重用權。參考[專案 README](https://github.com/xdxd-lab/whackamole_polarbear/blob/e278e061631a4e6649858cec4d49be7704d32c92/README.md)用途與語彙，不抽取既有 AVIF 或第三方模型。
- Blender 4.3.2，m、+Z 上／+Y 前；GLB Y-up，回讀還原至 Blender 軸。軀幹 W×D×H .38×.30×.44 m，中心及 pivot (0,0,.46)，Z .24–.68。738 頂點、704 四角面、64 三角面極點，匯出 1472 tris（上限 1600），1 材質。
- 左 X<0、右 X>0，肩 X±.19,Z=.57，髖 X±.10,Z=.28，Y=0；代理肩插入平面 X±.135、髖上緣 Z=.335。肩髖保留至少 25 mm 隱藏填充。實際肢體組裝未測。
- 透明 RGBA 2048×2048 正面全畫布不裁切；pivot (1024,1089.536) px（左上原點）。相機 (0,3,.5) 看 (0,0,.5)，ortho 1.25；±15° 768² 預覽。比照 #327 雪白 #EEECE5、粗糙度 .86、Specular IOR Level .20；冷灰 #B7CDD8、深藍灰 #384A54 留給獨立部件。Standard/None、exposure 0、gamma 1、Cycles CPU 160 samples；三柔光與頭部一致。
- 建議 Live2D ArtMesh AB_Torso_Base、ParamBodyAngleX / ParamBodyAngleY；背側肢體置後，前臂置前，頭／頸在軀幹前，完整 alpha hidden fill。此為透明分層原料，不是完整 Live2D 模型。
- 與原創 [#327 頭部固定版本](https://github.com/xdxd-lab/3D_Assets/tree/c733ba2eb653eb32286fa11bb384326114a36fc7f60e09ae791ce89f9eb96716/whackamole_polarbear/characters/aurora-bear-l2d-head-base/standard-poly/aurora-bear-l2d-head-base__Dot-3__20261225-025326__v01) 靜態接合 QA，不修改/縮放頭部，不在本單重複出貨。build.py 同目錄提供該版本 GLB 並命名 reference-head.glb 可重現兩件疊合。
- 原始 .blend、GLB、透明 PNG、metadata、verification 及 JSON/程式皆新增版本，未改動遊戲及舊素材。Cubism 匯入、完整角色變形、手機端／遊戲驗證未進行。
