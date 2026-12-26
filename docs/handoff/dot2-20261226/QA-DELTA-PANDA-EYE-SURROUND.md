# Dot#2 交接備份：雷竹熊貓的眼周幾何適配（2026-12-26，台灣）
這是已結束 L2D-120 的額外 QA，獨立眼周不在原 24 張熊貓工單內，不是缺件。沒有改 GLB、發布替代造型、做實際渲染，或驗證 Cubism。

## 固定的三件資料
- [頭部 #351](https://github.com/xdxd-lab/3D_Assets/tree/25538c8ce0d33bf158c48550f3943377cfb423957a2cac1d02a6cd6fe1d2b29c/beast_fighter/characters/bamboo-panda-l2d-head-base/standard-poly/bamboo-panda-l2d-head-base__Dot-3__20261225-052354__v01)：1,216 三角面，使用 anchors.json。
- [舊眼斑 #106](https://github.com/xdxd-lab/3D_Assets/tree/0bd6b48f28ea5b0e0fcd110b035f56e8da73b16817a6fc941dbd60bd857a7834/beast_fighter/characters/panda-eye-mark/standard-poly/panda-eye-mark__Dot-3__20261210-235145__v01)：960 面，旋轉前開口 31×26 mm、向上偏移 8 mm。
- [左眼 #356](https://github.com/xdxd-lab/3D_Assets/tree/a494e48e7cd408acc0f5e73fa714b839746eed3c30e7577b745658520320a4ae/beast_fighter/characters/bamboo-panda-l2d-eye-l/standard-poly/bamboo-panda-l2d-eye-l__Dot-3__20261225-062431__v01)：256 面，開、半閉、閉三姿態；睜眼層 39×49 mm，設計上位於眼斑前方。不要用縮眼來硬塞進舊洞口。

## 穿模、懸浮與遮擋要分開看
每眼 13,227 條有效投射線。對齊洞口而非物件原點，固定形狀仍有左 3,781／右 3,759 處表面埋入頭，最大 5.87 mm。整體抬 6 mm 後此批樣本不再埋入，但背面離頭超過 0.5 mm 的點變成左 12,938、右 12,952。改用新頭輪廓，表面有效樣本埋入兩眼皆 0，最小餘裕 0.40 mm；背面離頭超過 0.5 mm 的點剩左 284、右 286，最大 0.80 mm。
左眼新眼斑相對無斑時，正面三姿態均無新增遮擋。−15° 的睜／半／閉為 55/11,302、22/11,279、23/8,447；+15° 為 82/11,253、53/11,273、42/8,458。最大取樣遮擋深度 1.09 mm。這是三角面深度測量，不是成品影像缺陷的像素數。

## 複測規格
1. glTF 座標轉 Blender `[x,-z,y]`，納入節點平移。按頭部各眼錨點和法向 n 建 `u=normalize([ny,-nx,0]); v=u×n`，舊斑局部 X/Y 是切平面，Z 向外。
2. 洞口中心切向減去 `(.008*sin(23°),.008*cos(23°))`，右側鏡射切向 X。輪廓對照用 `Z'=headDepth(Xnew,Ynew)+Z+.105−sqrt(.105²−X²−Y²)−.0002`（公尺）。headDepth 為沿 n 的真實頭部三角面最前交點。
3. 眼斑投影網格 140×140，胞內偏移 (.5003,.5009)，僅算同時有頭、正、背交點的單元。眼睛測試改用左眼 GLB 的 POSITION 及單一全權重 morph 位移，於每角度／姿態的眼界另取 120×120 投影網格。
4. yaw 正交投影 `x'=cosθ*x−sinθ*y; depth=sinθ*x+cosθ*y`，垂直 Z 不動，深度增為接近。只在原先可見的眼部樣本內計新增遮擋。
5. 後續：輪廓版對照新獨立造型、雙眼、半權重、實際渲染與 Cubism 圖層順序。現有結果不是採用任一造型的指示。
