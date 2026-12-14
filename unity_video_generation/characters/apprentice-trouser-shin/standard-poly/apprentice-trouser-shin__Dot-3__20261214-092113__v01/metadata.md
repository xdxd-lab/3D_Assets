# 阿澄褲管小腿段｜#225

《星辰城》H 鏡袍下的小腿褲管；單段網格、可獨立繞膝旋轉，不含大腿、靴子、骨架或布料解算。

- 620 三角面（上限 850），外廓 X/Y/Z 62.400 × 56.596 × 172.000 mm。霧紫主布、暗摺、側縫分色。
- Blender 單位 m，+Z 向上、+Y 朝前。`ATTACH_KNEE` 同物件原點，`ATTACH_ANKLE` 在 (0,0,−0.172) m。GLB +Y 向上，Blender +Y 映至 glTF −Z。兩端 24 點輪廓見 interface.csv；膝 58×52 mm，踝 55×47 mm。
- 中立姿勢與 [#224 固定版大腿 GLB](https://github.com/xdxd-lab/3D_Assets/tree/27200658057d5c844329f35901cf926286d753c3db679c8df47cf10afe2f510e/unity_video_generation/characters/apprentice-trouser-thigh/standard-poly/apprentice-trouser-thigh__Dot-3__20261214-085129__v01) 的 24 個膝接面點對齊，最大誤差 <0.001 mm。坐姿測試把大腿朝前，小腿相對它屈膝 75°，只轉小腿而不改動大腿；膝不移、膝踝仍相距 172 mm。兩段硬網格在內膝有交疊（BVH 58 對相交三角面），所以此件可擺姿勢，但不是無穿插的動畫接頭；近拍應做膝部蒙皮或修形。
- 雲端 Blender 4.3.2 重開及 GLB 回讀均通過上述定位測試；兩張 704×704 PNG，大腿只在試擺預覽，不在交付模型。未驗 Unity、袍襬或實際靴口配合。
- 依[固定版分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/stories/star_city/story.json)需求自建，膝介面沿用上列同庫原創成果，無第三方圖像或模型依賴，不改變庫內授權。
