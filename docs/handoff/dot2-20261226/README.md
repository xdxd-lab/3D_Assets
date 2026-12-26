# Dot#2｜交接上傳備份：模組角色組裝 QA
**2026-12-26（台灣）｜僅開發備份，不是遊戲發布。** 本批存放跨部件的實際組裝成果、渲染程式、分件製作與檢查腳本。個別角色的原有 .blend / GLB 沒有另傳一份。來源以 [3D_Assets 固定版本](https://github.com/xdxd-lab/3D_Assets/tree/8ed19460842bb5a930572900a10be2ab1e1cd1c97580038b750eeb36d9868ee6) 為準；部件是多人交件，「Dot#2」指整理、組裝與備份者，不取代個別部件的作者。

| 角色 | 直接看組裝 | 交接重點 |
|---|---|---|
| Aurora Bear／極光熊 | [三格預覽](aurora-bear/aurora-bear-full-body-preview.png)，[原尺寸手勢](aurora-bear/full-gesture.png) | 24 份實際 GLB。標準站姿、+15° 與手勢；腳底最小 Z 為 0，Sniff 最大位移 3.00 mm。手勢中的 Smile/A 是兩個形變按 62.5%/37.5% 混合。 |
| Custard Courier／布丁犬 | [全身預覽](custard-courier/courier-full-body-assembly-preview.png)，[半身預覽](custard-courier/courier-bust-assembly-preview.png) | 全身使用 24 份實際 GLB。早期表情診斷是其中 12 件；遮掉口鼻是觀察嘴形圖層的診斷，不是正式造型。後期完整部件另有揮手與手勢渲染。 |
| Bamboo Panda／竹熊 | [已入庫的右手鏈測試](https://github.com/xdxd-lab/3D_Assets/blob/8ed19460842bb5a930572900a10be2ab1e1cd1c97580038b750eeb36d9868ee6/beast_fighter/characters/bamboo-panda-l2d-hand-r/standard-poly/bamboo-panda-l2d-hand-r__Dot-2__20261225-231707__v01/qa-chain.png)、[大腿中立姿](https://github.com/xdxd-lab/3D_Assets/blob/8ed19460842bb5a930572900a10be2ab1e1cd1c97580038b750eeb36d9868ee6/beast_fighter/characters/bamboo-panda-l2d-thigh-r/standard-poly/bamboo-panda-l2d-thigh-r__Dot-2__20261225-234636__v01/qa-thigh-neutral.png)、[小腿測試](https://github.com/xdxd-lab/3D_Assets/blob/8ed19460842bb5a930572900a10be2ab1e1cd1c97580038b750eeb36d9868ee6/beast_fighter/characters/bamboo-panda-l2d-shin-l/standard-poly/bamboo-panda-l2d-shin-l__Dot-3__20261225-235251__v01/qa-shin-neutral.png) | 固定版本有 21 個 L2D 部件；**不當成 24/24 全身驗收**。大腿 31 姿態的真軀幹髖部重疊至少 75.65 mm，膝部 70.39 mm 是代理接點，不代表真小腿：[原始紀錄](https://github.com/xdxd-lab/3D_Assets/blob/8ed19460842bb5a930572900a10be2ab1e1cd1c97580038b750eeb36d9868ee6/beast_fighter/characters/bamboo-panda-l2d-thigh-r/standard-poly/bamboo-panda-l2d-thigh-r__Dot-2__20261225-234636__v01/verification.md)。已上傳的模型和測圖不重複備份。 |

以上屬 Blender 組裝與外觀／局部幾何測試；不是遊戲已整合，也沒有據此宣稱 IK、動捕、布料或實機輸出已驗收。

## 如何重現
1. 準備包含上述固定版本的完整 3D_Assets Git checkout。進到本交接目錄，執行 `python prepare.py --repo /path/to/3D_Assets --out /path/to/new-empty-folder`。只在新資料夾建立工作副本，不改遊戲；讀取本機 Git 物件，逐一驗 48 件檔案的 SHA-256 和 Git blob。兩組完整來源清單：[熊](aurora-bear/inputs.json)｜[犬](custard-courier/inputs.json)。
2. 在新資料夾用 Blender 4.3.2 執行 `blender -b -P aurora-bear/render_full.py`、`blender -b -P custard-courier/render_full.py` 和 `blender -b -P custard-courier/render_gesture.py`。舊的半身檢測另用犬的 `render.py`（指定原來 12 件）；全身使用 24 件。保留原尺寸輸出供檢查，不保證不同 CPU 或 Blender 版本的 PNG 位元完全相同。
3. 若需復原分件製作工作區，加 `--workshop`。各個部件的最新已發布成品來源列於 [existing-files.json](component-workshop/existing-files.json)。部分腳本會重寫該副本下的 `delivery/`；不要對原始資產目錄執行。備份中的部件開發中間圖與試驗程式，不是新版本或較高品質版的同名資產。

## 備份範圍
- 原本散在組裝目錄的兩套全身測試、犬的半身表情與遮擋測試、相關原圖和重現程式。
- 和固定版本的 Git blob 身分逐檔對照，另存該樹未包含的分件製作腳本與視覺 QA。既有主要成品、原始 GLB、重複預覽、快取、絕對路徑日誌、帳戶設定不納入。
- 兩個組裝用的 `inputs.json` 是這次補全的可重建來源表；犬的舊 12 件清單是半身診斷，不是全身缺件。遊戲儲存庫不受改動。


## 2026-12-26 13:10 後續補充
[四角色 24 件最終組裝 QA 固定索引](L2D-120-FINAL-ASSEMBLY-INDEX.md)。前述熊貓 21 件是歷史來源快照，保留不改。
