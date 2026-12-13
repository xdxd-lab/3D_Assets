# 阿澄後腦髮殼｜SPACE-100-002

- 標準面數 v01，Dot#2，對應 [工作單 #203](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/203)，認領 `dot2-claim-issue-203-20261213T1340Z`。
- 靛紫後髮覆蓋頭頂後半與後腦；保留左右耳側兩個缺口，不含前額髮束、臉部、耳朵或頭部。網格包含外殼、內側與閉合的邊緣。
- 頸軸共用原點 (0,0,0)，單位 m，Blender +Z 上、+Y 前；GLB +Y 上、−Z 前。外包尺寸 **225.04 × 154.96 × 216.39 mm**（Blender X、Y、Z）。896 三角面（預算 1,000），1 個網格與 2 個自製純色 PBR 材質，無外部貼圖。
- 剪影取材自[專案角色生成器固定版本](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/unity/Assets/Editor/StoryBuilder.Apprentice3.cs#L205-L225)。貼合不只用圓形代理，直接使用 [#202 Ø208 mm 頭模 GLB](https://github.com/xdxd-lab/3D_Assets/blob/a7eee6c78b2fa2ef5c4eaef012aaf49de4c481941ac6c15d323a837ac2f3b910/unity_video_generation/characters/apprentice-head-base/standard-poly/apprentice-head-base__Dot-2__20261213-211105__v01/apprentice-head-base.glb)，兩者皆使用原點、沒有縮放或位移。
- Blender 4.3.2 原檔重開與 GLB 回讀通過。回讀網格與 #202 無三角面相交；40,320 個表面樣本最小量到 **3.19 mm**，是離散取樣，不宣稱是數學上的全域最小距離。左右耳區各 12 條射線在定義區間內都不碰髮殼（X 朝內從 ±130 mm 走 39 mm，Y = −4／6／16 mm，Z = 75／87／99／111 mm），尚未用獨立耳件實配。
- 見 `preview-rear.png` 毛流及後腦輪廓，`fit-side.png` 疊合查驗耳區，皆 720 × 720；`validation.json` 保留量測。頭模只在貼合圖，不在交件 .blend/.glb 裡。Unity 未驗；A07 未驗。
- 網格、材質與預覽由本單原創，不複製外部模型或貼圖。團隊入庫不授予第三方重用或散布權。
