# Blender 雲端製作流程

## 選擇 Codex Cloud 環境

從手機 Codex 選擇已連接 `xdxd-lab/3D_Assets` 的 Cloud environment。素材規格整理、Blender 製作、匯出與驗收都在該雲端任務中進行，排除本地 Mac Studio 與 Dot。手機可選擇帳號已有權限使用的環境。若需建立可重用的環境，從 ChatGPT 網頁或桌面版選擇 **Work in → Cloud → Create environment**，選取 repo，檢查 setup 後發布，再回手機選用。參閱 [Codex Cloud 環境官方說明](https://learn.chatgpt.com/docs/environments/cloud-environments)。

新任務從已發布環境的準備狀態開始。同一任務可接續自己的工作檔案，跨任務交接則以 GitHub 上已提交的檔案、分支及 SHA 為準。

## 開工前探測

1. 在 Cloud 任務確認 repo 與分支，執行 `uname -m`、`nproc`、`free -h`、`df -h . /tmp`，記錄架構、CPU、記憶體和實際可用磁碟。
2. 用 `command -v blender` 與 `blender --version` 確認執行檔路徑和版本。Blender 4.3.2 是過往使用經驗，實際版本依 VM 探測與專案相容性選定。若 VM 缺少可用版本，記錄結果並交由團隊決定是否在 Cloud environment 的 Install script 加入安裝步驟。
3. 先以 `blender --background --factory-startup` 試跑一個小場景。驗證 `.blend` 存檔並重開、GLB 匯出並回讀，以及 CPU 出一張低解析度預覽。記錄耗時、錯誤和檔案大小，再決定場景複雜度。需要 GUI 時，確認該任務有 Desktop viewer 或 Computer Use，並實際檢查 Blender 視窗及 viewport 是否可用。參閱 [Blender 命令列參數](https://docs.blender.org/manual/en/4.3/advanced/command_line/arguments.html)。

## 首件素材與版本

首件是 `battle_craft/structures/beacon/` 下的原創 Beacon。製作前確認用途、目標引擎、尺寸、原點與座標，兩個版本以相同的外觀方向與比例為基準。

| 版本目錄 | 預定用途 |
| --- | --- |
| `beacon/standard-poly/` | 遊戲場景中的一般視距與即時使用 |
| `beacon/high-poly/` | 近景展示或需要較多幾何細節的用途 |

各版本交付英文檔名的 `.blend`、`.glb`、預覽圖和 `metadata.md`，有材質依賴時附必要貼圖。於製作時在各版本的 metadata 記錄目標三角面數預算及匯出 GLB 的實際三角面數，並記下 Blender 版本、來源、創作者、授權、座標與單位。共用的原始貼圖或來源說明只保留一份，可放在 `beacon/` 底下供各版本以相對路徑引用。GLB 依交付需要內嵌貼圖，方便在目標引擎直接使用。參閱 [3D 素材目錄與命名規則](asset-organization.md)。

## 驗收與 GitHub 交付

1. DEV 在同一 Cloud 任務內完成製作與匯出，留下執行紀錄、預覽和待驗收的分支及 SHA。
2. QA3 在 Cloud 核對 `.blend` 能重開、`.glb` 能回讀、必要貼圖可解析，以及比例、原點、面數和檔案大小符合 metadata。目標引擎已可用時，再驗證引擎匯入結果。QA4 核對預覽中兩個版本的輪廓、材質與細節，將問題附在同一 SHA 的驗收紀錄。
3. 大檔上傳前先查 Git LFS 的儲存、流量與單檔配額。若需要 LFS，由 PM 確認範圍及授權，並在大檔首次加入 Git 暫存區前設定追蹤規則。本計畫先記錄評估方式。參閱 [GitHub Git LFS 官方說明](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage) 與 [Git LFS 配額與計費](https://docs.github.com/en/billing/concepts/product-billing/git-lfs)。
4. 核對同一版本的驗收、來源及可公開範圍後，按[主分支入庫規則](asset-organization.md#主分支入庫規則)交付：只新增的完整套件可直接寫入 `main`；刪除、覆寫、改授權或變更整庫分類須先審。從 GitHub 回讀 `.blend`、`.glb`、預覽、驗收紀錄及必要貼圖；若用 LFS，也要確認能取回實際檔案。回報路徑、固定 SHA、面數、檔案大小與未驗部分。

## 尚待實測

- 目標 Cloud VM 是否預裝 Blender、可用版本、實際可用資源及安裝步驟是否能正常重現。
- CPU headless 建模、`.blend` 重開、GLB 匯出與回讀，以及低解析度預覽的成功率與耗時。
- 目標 Cloud 任務是否提供 GPU、Blender 是否能使用 GPU，以及 GUI 和 viewport 能否開啟。
- 兩個 Beacon 版本的目標預算、實際面數、目標引擎匯入，以及 GitHub 二進位檔案取回結果。
