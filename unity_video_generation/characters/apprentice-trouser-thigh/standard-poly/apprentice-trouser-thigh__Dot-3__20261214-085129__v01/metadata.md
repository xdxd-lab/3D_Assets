# 阿澄褲管大腿段｜#224

《星辰城》E 行走與 F 坐姿所需的袍下內褲管。只包括一段髖至膝的封閉網格，無小腿、鞋、裙或骨架。

- 668 三角面（上限 850），外廓 X/Y/Z 68.932 × 62.375 × 212.000 mm。三種自製霧紫材質：主布、暗摺與側縫。
- Blender 單位 m，+Z 向上，+Y 向前。物件原點即 `ATTACH_HIP`，`ATTACH_KNEE` 在 (0,0,−0.212) m，相距 212 mm。GLB +Y 向上，Blender +Y 對應 glTF −Z。
- 膝接面是 X 58.000 × Y 52.000 mm 的平面橢圓。接面外緣 24 點存於 `knee-interface.csv`（mm）；從 +X 起沿 +Y 的方向取樣，逆時針朝 +Z。小腿可從 `ATTACH_KNEE` 平面開始，實際屈膝扣合仍需另測。
- BLEND 重開與 GLB 回讀，24 點輪廓與 25 點平面探針檢測都通過，誤差 <0.001 mm；綠色對照面只作 QA、不進 GLB。兩張 704×704 PNG。
- 依[固定版分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/stories/star_city/story.json)自行設計幾何、材質；尺寸屬代理值，無外部圖像或模型依賴，不改變資產庫授權。雲端 Blender 4.3.2 驗證；Unity、實際上下肢或坐姿裙片接合未驗。
