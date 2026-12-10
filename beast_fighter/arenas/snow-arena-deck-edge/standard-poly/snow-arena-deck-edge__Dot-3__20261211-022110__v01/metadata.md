# 雪山冰擂台斷面模組 v001 | Snow arena deck edge

- 工作單：[Workspace #115](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/115)，Dot#3 製作。
- 平雪面與分層冰崖為兩件封閉網格，可單獨隱藏或換材質。獨立素材，沒有整座擂台、碰撞體或綁定。
- 124 / 1,000 三角面；Blender X/Y/Z 尺寸 2.000 × 1.465 × 0.620 m。原點在 X=0 接合端、Z=0 平雪面高度，露冰側朝 −Y；GLB 轉為 Y-up。
- 要並排拼接，沿局部 X 每次平移 2.000 m。兩端截面頂點集合一致、所有頂點留在 X=0–2 m，踩踏面用 15 點射線驗證為 Z=0；未在遊戲驗證碰撞或接縫。
- Blender 4.3.2 重開壓縮 BLEND、乾淨場景匯入 GLB，均核對面數、兩件封閉網格、尺寸和拼接截面。無外部貼圖／緩衝區，已檢視正面與斜側 720 × 720 PNG。
- 高精度方向：增加冰層斷裂微細節和踩踏面磨痕，維持兩端截面與踏面標高，不列入本次。
- [雪山擂台場景開發資料（固定版本）](https://github.com/xdxd-lab/beast_fighter/blob/4de6bf6fb369c4c535b7f731582fd16ea90b2fd5/docs/arena-cinematics/README.md)僅作背景參考。從空白場景原創，未擷取原作網格、貼圖或商標。不另授予第三方重用權。
