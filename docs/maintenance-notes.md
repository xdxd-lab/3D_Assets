# 3D_Assets 維護紀錄

本文件記錄截至 commit `ae8fcfe`（2026-12-15）的素材庫現況、維護經驗與建議。之後新增的素材不在統計內，最新狀態以 `git ls-files` 查詢為準。目錄與命名見 [3D 素材目錄與命名規則](asset-organization.md)，製作與驗收見 [Blender 雲端製作流程](blender-cloud-workflow.md)。

## 現況（截至 `ae8fcfe`）

### 數量

- 已追蹤檔案 1,731 個：PNG 577、Markdown 318、BLEND 285、GLB 285、JSON 134、Python 70、CSV 20、TXT 19、SVG 1、`.gitkeep` 22。
- `.git` 約 155 MB，工作樹（不含 `.git`）約 164 MB。最大檔為 2.42 MB 的 docs 橫幅，沒有超過 5 MB 的檔案，未使用 Git LFS。
- commit 395 個，期間為 2026-12-03 至 2026-12-15。
- 素材套件（含 `metadata.md` 的目錄）285 個。每套都有 `.blend`、`.glb`、預覽圖與 `metadata.md`，`.blend` 與 `.glb` 主檔名一致；沒有套件外的孤兒檔，也沒有內容重複的檔案。

### 各分類套件數

| 專案 | 分類與套件數 | 合計 |
| --- | --- | --- |
| `battle_craft/` | `props/` 35、`structures/` 21、`effects/` 19、`environment/` 13、`terrain/` 13、`units/` 1 | 102 |
| `unity_video_generation/` | `characters/` 53、`props/` 17、`sets/` 16、`effects/` 0 | 86 |
| `plush_rescue/` | `props/` 19、`characters/` 14、`environments/` 10、`effects/` 0 | 43 |
| `whackamole_polarbear/` | `characters/` 17、`props/` 6、`playfield/` 5、`effects/` 1 | 29 |
| `beast_fighter/` | `arenas/` 15、`characters/` 10、`effects/` 0、`props/` 0 | 25 |

- 285 套都位於 `standard-poly/` 精度層級。`battle_craft/structures/beacon/high-poly/` 只有 `.gitkeep`。
- 只有 `.gitkeep` 的目錄共 5 個：`battle_craft/structures/beacon/high-poly/`、`beast_fighter/effects/`、`beast_fighter/props/`、`plush_rescue/effects/`、`unity_video_generation/effects/`。另有 17 個 `.gitkeep` 位於已有素材的目錄。
- battle_craft 的 `environment/` 為單數，plush_rescue 的 `environments/` 為複數。

### 版本目錄命名

- 257 套採現行格式 `<asset-slug>__<開發代號>__<YYYYMMDD-HHMMSS>__vNN/`。
- 23 套採早期格式 `<asset-slug>__<開發代號>__<YYYYMMDDTHHMMSSZ>__v001/`，時間為 UTC，介於 2026-12-10 與 12-11：
  - `beast_fighter/arenas/`：`bamboo-paver-corner`、`bamboo-roof-eave-cap`、`harbor-mooring-cleat`、`harbor-rope-coil`、`snow-arena-ice-arch-keystone`
  - `beast_fighter/characters/`：`bear-flame-bib`、`bear-round-ear`、`panda-forepaw`、`panda-muzzle`
  - `plush_rescue/characters/`：`plush-dash-kneepad`、`pup-droop-ear`、`pup-rounded-muzzle`、`pup-wrist-wrap`、`rescue-bear-scarf-clasp`、`rescue-companion-crown`、`rescue-sling-buckle`
  - `plush_rescue/props/`：`carnival-queue-rope-post`、`garden-potting-tray`、`town-shutter-hinge`
  - `whackamole_polarbear/characters/`：`polar-bear-nose`、`polar-fox-brush-tail`、`polar-fox-ear`、`polar-penguin-beak`
- 5 套沒有版本目錄，檔案直接放在 `standard-poly/`：`battle_craft/structures/beacon`、`battle_craft/structures/deployment-u-arch`、`battle_craft/structures/roadside-lamp`、`battle_craft/terrain/modular-stone-paving`、`unity_video_generation/sets/studio-cyclorama`。

### 檔名

40 套的 `.blend`／`.glb` 主檔名與 asset slug 不同：

- 12 套名為 `asset`：`unity_video_generation/characters/` 下 11 個 `apprentice-*` 與 `blue-star-core-insert`。
- 26 套使用簡稱，例如 `orbit-foreground-eclipse-card` 內為 `eclipse-card.*`。
- `spore-colony-spore` 的檔名帶早期格式時間戳；`beacon` 使用 `beacon_v001.*`。

### metadata 與驗證紀錄

- `metadata.md` 為自由文字，沒有固定欄位標籤，各項資訊的寫法與用詞不一，以關鍵字統計各項覆蓋率的結果會隨判準而變。開發代號可由版本目錄名得知。238 份記載 Blender 4.3.2，其餘未寫版本。
- 168 套有獨立驗證紀錄檔，共 169 個檔（1 套有兩份），檔名有 6 種：`verification.json` 65、`validation.json` 54、`verification.md` 26、`verification.txt` 19、`validation.md` 4、`QA.json` 1。格式隨開發代號與時期而不同。
- 其餘 117 套在 `metadata.md` 內記錄驗收，其中 21 套另附 `verify.py`。
- 35 套同時附 `build.py` 與 `verify.py`，皆建立於 2026-12-10 至 12-11。

## 維護經驗

- 版本目錄名同時記錄素材、開發代號與時間，查作者與時序可直接從路徑取得。
- 驗收紀錄涵蓋數位幾何：`.blend` 重開、`.glb` 在空白場景回讀、三角面數、尺寸、原點、法線與網格閉合。過半紀錄（156 份）註明未在目標引擎驗證或未整合，入庫不代表已整合進原專案。
- 座標慣例為 Blender +Z 向上、GLB +Y 向上。尺寸有公尺與公釐兩種寫法，2026-12-14 之後的紀錄多用公釐。
- 驗證紀錄格式不一，彙整全庫驗收結果時要分別讀 JSON 與文字檔，搜尋時也要同時找 `verification` 與 `validation`。
- `build.py`／`verify.py` 在 Blender 內以 `bpy` 執行。下列 13 套寫死 `/tmp/dot3-*` 暫存路徑，`verify.py` 檢查的是暫存輸出，不是 repo 內的成品：`beast_fighter/arenas/` 的 `bamboo-crane-wing`、`thunder-drum-cradle`、`thunder-pavilion-corner-bracket`；`plush_rescue/characters/` 的 `plush-windup-key`、`pup-beret`、`pup-tail-loop`、`rescue-bear-neck-scarf`、`rescue-bear-paw-pad`、`rescue-bear-snout`、`rescue-patch-kit`；`plush_rescue/props/` 的 `carnival-ticket-punch`、`garden-hose-coupler`、`garden-window-crank`。其餘 22 套以目前工作目錄為準，要在版本目錄內執行。
- [Blender 雲端製作流程](blender-cloud-workflow.md)「尚待實測」的對照：`.blend` 重開、GLB 匯出與回讀、預覽圖輸出已在各套驗收紀錄中大量實作；記載的 Blender 版本都是 4.3.2，是否以 CPU headless 執行只在少數紀錄寫明。GPU、GUI viewport、目標引擎匯入與 Beacon 高精度版在紀錄中仍未驗或未交付。以目前檔案大小，還不需要 Git LFS。

## 建議

- 既有素材維持原樣，上列命名、檔名、空目錄與紀錄格式的差異只作紀錄。
- 需要清單或統計時用 `git ls-files` 即時查詢，例如 `git ls-files '*/metadata.md'` 可列出所有套件。本文件數字只代表 `ae8fcfe` 當時的狀態。

## 工具試用

2026-12-18 整理時試用的 Claude Code plugin：

- feature-dev 的 code-explorer：判讀 70 支 `build.py`／`verify.py` 的共通做法、`/tmp` 依賴與驗證紀錄格式，用於整理上方的維護經驗。它不執行指令，計數另以 `git ls-files` 統計。
- feature-dev 的 code-reviewer：覆核本次文件 diff，指出分類表新增項與「預建」敘述的落差，已在 [3D 素材目錄與命名規則](asset-organization.md) 分類表該行補註。
- code-simplifier：唯讀檢視 `beast_fighter/characters/panda-ear/` 的 `build.py`。它指出分號串接、單空格縮排與重複的燈光、相機設定可以整理；但改寫可能改變頂點順序、匯出選取狀態與預覽取樣，要重跑 Blender 比對輸出才能確認等價。本次沒有改動任何已入庫腳本；它較適合用在尚未入庫的新腳本。
- claude-md-management：依其範本與評分項起草 `CLAUDE.md`，只保留文件指標與事實備註。
- typescript-lsp：repo 沒有 TypeScript／JavaScript 檔案，不適用。
- feature-dev 的 code-architect 與 `/feature-dev` 流程以新功能開發為對象，本次未使用。

## 已知議題與待辦（未處理）

截至 `ae8fcfe`，下列項目仍未處理，列出供後續參考：

- 目標引擎匯入未驗：驗收紀錄只涵蓋 Blender 與 GLB 回讀，過半紀錄（156 份）註明未在目標引擎驗證或未整合。
- Beacon 高精度版未交付：`battle_craft/structures/beacon/high-poly/` 只有 `.gitkeep`。
- 13 套 `build.py`／`verify.py` 寫死 `/tmp/dot3-*` 路徑，無法原樣重跑，清單見「維護經驗」。
- 命名與檔名差異：23 套早期格式、5 套無版本目錄、40 套檔名與 asset slug 不同、`environment/` 與 `environments/` 單複數不一，見「現況」。
- 外部連結：256 份 `metadata.md` 共 257 個工作單連結指向 `xdxd-lab/ChatGPT_Dots_Workspace`，能否開啟取決於該 repo 是否維持公開。
- 沒有素材索引：清單與統計以 `git ls-files` 即時查詢，本文件數字是 `ae8fcfe` 的快照。

## 結案狀態

- 2026-12-18 完成：修正 [3D 素材目錄與命名規則](asset-organization.md) 的分類表，補上 battle_craft 的 `environment/`、`props/`；新增本文件與 `CLAUDE.md`。
- 保留的已知差異見「現況」各節。
- 文件入口：[README](../README.md)、[3D 素材目錄與命名規則](asset-organization.md)、[Blender 雲端製作流程](blender-cloud-workflow.md)。
