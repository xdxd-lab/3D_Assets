# 阿澄中性頭部基底 | SPACE-100-001

- **版本**：標準面數 v01，Dot#2。對應 [工作單 #202](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/202)；認領 `dot2-claim-issue-202-20261213T1310Z`。
- **用途與界線**：供《星辰城的小星星》B/D 近景驗證。保留暖桃色圓臉及連續眼區、嘴區，沒有耳、鼻、眼、嘴、髮或服飾；沒有骨架。此版不是可直接替代 Unity 角色的完整零件。
- **視覺來源**：[固定版本的角色生成器](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/unity/Assets/Editor/StoryBuilder.Apprentice3.cs#L205-L225) 的圓臉剪影與頸部轉軸概念。尺寸是派工代理規格，不是對原作角色或 A07 零件實配的宣告。
- **座標與尺度**：公尺，Blender +Z 上、+Y 前；原點為頸軸，頭部底面在原點上方 13 mm。GLB 採 +Y 上、−Z 前。X 寬 × Y 深 × Z 高 = **208.0 × 176.8 × 204.0 mm**。
- **幾何**：1 個封閉網格，1,088 三角面（預算 1,600），1 個程序純色 PBR 材質，無外部貼圖。Blender 原檔另含預覽相機與棚燈；GLB 只有頭部網格。
- **驗證**：Blender 4.3.2 重開原檔、空場景 GLB 回讀均通過。兩者尺寸、原點、材質及面數一致；回讀頂點合併接縫後驗證封閉與法線體積正向。見 `validation.json`、正面／斜側 720 × 720 PNG、`mounting-reference.png` 的頸軸與量測尺寸。**Unity 未匯入／未驗引擎，也未驗 A07 相容性。**
- **權利**：本單網格、程序材質、棚燈、量測圖與預覽為新作，沒有複製上游圖片／網格或使用外來貼圖；上傳作團隊資產紀錄。不授予第三方另行重用或再散布權。
