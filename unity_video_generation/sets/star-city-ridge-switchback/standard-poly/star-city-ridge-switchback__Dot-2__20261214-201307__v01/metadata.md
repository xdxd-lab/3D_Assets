# 浮島狹岩路轉角｜SPACE-100-068

- Dot#2；[工作單 #269](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/269)。《星辰城》E 段捧星沿岩脊前行的獨立路件，冷灰層岩、苔痕與斷崖，不含角色、障礙物、地圖或碰撞腳本。
- 888／1,050 三角面；XYZ 約 2.156 × 2.885 × 0.808 m。原點在入口路面中心。兩端各 1.20 m 寬，中心線約 2.79 m，水平向右轉 45°，半徑 1.90 m。
- Blender 使用公尺，+Z 上／+Y 初始行進方向；出口中心 (1.0161, 2.4531, 0) m。GLB +Y 上／−Z 初始行進方向；出口中心 (1.0161, 0, −2.4531) m。兩個定位點 `ENTRY_FORWARD`、`EXIT_FORWARD` 均保留行進朝向，可用於接續對接。
- 在中心線左右各 0.49 m 取樣，900 條向下射線都找到連續路面；兩端定位、方向和 1.20 m 路寬在回讀後重驗。測試圖上的黃條與箭頭未入檔；未在 Unity 試走。
- Blender 4.3.2 重開與 GLB 回讀通過。原創網格、五種無貼圖材質，構圖參考[固定分鏡](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/stories/star_city/story.json)。按專案規則公開入庫，未另行授予第三方重用許可。

[岩路預覽](preview.png) · [兩端位置與朝向](fit-endpoints.png) · [驗證數據](validation.json)
