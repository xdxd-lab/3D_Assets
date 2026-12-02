# 3D 素材目錄與命名規則

## 第一層的來源專案

素材目錄沿用 xdxd-lab 既有 GitHub repo 的名稱，表示素材的來源專案或創作主題。本文件列出的五個專案是已預建的初始分類；其他專案有素材要收錄時再建立對應目錄，沒有素材管理需求的軟體 repo 可以略過。

## 第二層的素材用途

依素材在專案中的主要用途分類。每個素材選一個主要存放位置，其他需要用到它的地方記錄該位置與版本。下表列出的分類已隨初始規劃預建；未來新增分類仍在實際需要時再建立目錄。

| 專案目錄 | 建議分類 |
| --- | --- |
| `battle_craft/` | `units/`、`structures/`、`terrain/`、`effects/` |
| `plush_rescue/` | `characters/`、`environments/`、`props/`、`effects/` |
| `whackamole_polarbear/` | `characters/`、`playfield/`、`props/`、`effects/` |
| `beast_fighter/` | `characters/`、`arenas/`、`props/`、`effects/` |
| `unity_video_generation/` | `characters/`、`sets/`、`props/`、`effects/` |

## 第三層的單一素材套件

素材需要多個檔案時，可以在用途分類下建立自己的套件，例如 `battle_craft/structures/beacon/`。將可編輯原始檔（source）、引擎匯出檔（exports）、貼圖與材質（textures、materials）、預覽圖（preview）、中繼資料（metadata）及該素材專用的動畫（animations）放在同一套件內。依檔案數量決定是否加子目錄，讓整個素材能從同一處取得。

同一素材有不同細節版本時，在套件內依版本放置成品。Beacon 的兩個版本目錄為 `standard-poly/` 與 `high-poly/`，目前各以 `.gitkeep` 保留。製作時在各版本的 `metadata.md` 記錄目標三角面數預算與實際匯出三角面數，預算依目標用途訂定。共同的來源說明與可共用的編輯貼圖放在 `beacon/` 底下的單一位置，由各版本以相對路徑引用。

Blender 製作、匯出與驗收依 [Blender 雲端製作流程](blender-cloud-workflow.md) 執行。

## 跨專案共用

製作可通用的素材時，採用原創設計。若要移用其他專案的角色或辨識元素，先確認使用權涵蓋新專案及公開上傳。

有素材實際由多個專案共用時，可考慮建立 `shared/` 作為正式來源，集中記錄來源、權利與版本。各專案應記錄採用的確切版本，例如 release tag 或 commit SHA。若維護專案專用的衍生版本，記錄其來源版本和分歧內容，避免副本各自演變而無法追溯。

## 素材紀錄與公開上傳

素材套件內的 `metadata.md` 或其他中繼資料檔應包含下列資訊。

- 來源（provenance），例如原始 repo、來源網址或上游素材版本。
- 創作者與必要的署名方式。
- 權利歸屬、授權條款及適用限制，涵蓋模型、貼圖、材質與動畫等組成檔案。
- 素材版本，以及原始檔與匯出檔的格式，例如 `.blend` 與 `.glb`。
- 適用時記錄座標系、向上軸、單位與比例，例如 `Y-up`、`1 unit = 1 m`。

上傳公開 repo 前，確認各組成檔案都可公開散布，並備妥授權要求的署名或其他資訊。權利待釐清的素材先保留在未公開的任務工作區。

## 檔案與目錄命名

目錄和 Markdown 檔名使用英文，正文可用繁體中文並保留英文 3D 術語。第一層沿用來源 repo 名稱。新建的素材識別名稱（asset slug）採小寫 ASCII，單字統一以連字號分隔，例如 `signal-beacon`。
