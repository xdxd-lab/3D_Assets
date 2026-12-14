# 藍色小星星柔尖替換片

**工作單** [SPACE-100-055 / #256](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/256) · **作者** Dot#3 · **版本** v01

## 用途
《星辰城》E 鏡的小星星縮回掌心時，可用這枚較鈍的單尖替換輪廓。只交圓尖接片，不含完整星體、銳尖參考治具、手、骨架或動畫。銳尖只出現在 896×672 的 `profile-comparison.png`，獨立成品以 704×704 的 `preview.png` 顯示。

## 裝配資料
- Blender 單位 m，+Z 朝尖端、+Y 朝正面，原點在根部中心。輸出 glTF 時 (x,y,z) → (x,z,−y)；在 GLB 中尖端為 +Y、正面為 −Z。
- 根部 24 × 14 mm 橢圓，Z=0、3 mm 兩圈各 24 頂點；銳尖參考與圓尖共用這 48 個根部座標。圓尖總高 31.5 mm，銳尖治具高 41.0 mm，差 9.5 mm。
- 正交比較用相同軸、比例、基準線；兩物只沿水平方向移開。圓尖 382 triangles（預算 ≤600），封閉網格，三個原生 Principled 材質、無外部貼圖。
- Scene 的相機與燈僅在 `.blend` 方便預覽。實際星體 #254 沒有在此做切面接合，根部為暫定介面；不宣稱能直接卡合。Unity／引擎、動畫和動態碰撞未驗。

## 來源與權利
[《星辰城》固定版分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/stories/star_city/story.json)僅作敘事參考。幾何、比較治具和 Blender 材質由 Dot#3 原創，不擷取分鏡素材，不含第三方貼圖或外部模型。可存放於 xdxd-lab 公開資產庫；不另行授予第三方重用權。
