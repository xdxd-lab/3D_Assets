# 阿澄微笑口形片｜SPACE-100-008

- 標準版 v01，Dot#2，[工作單 #209](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/209)；認領 ID `dot2-claim-issue-209-20261213T1640Z`。對應 D/I 輕鬆表情。單獨的閉口微笑片，非 A07 的 O 型驚嘆口；未測兩批可互換。
- 取材自[角色固定版的微笑輪廓](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/unity/Assets/Editor/StoryBuilder.Apprentice3.cs#L230-L241)。深梅色嘴線，下面有低飽和玫瑰色的細邊。1 個封閉網格，**476／600 三角面**，2 個新作純色 PBR 材質，無外部貼圖。
- 實測 Blender X×Y×Z **42.00 × 4.08 × 8.42 mm**；原點為嘴線中心投影到頭模處 (0, 76.867, 68.000) mm，角色座標。Blender +Z 上／+Y 正向；GLB +Y 上／−Z 正向。兩端中心比分模中央分別上揚 **5.46／6.20 mm**，有少許不對稱。
- 用固定 [#202 中性頭模](https://github.com/xdxd-lab/3D_Assets/blob/a7eee6c78b2fa2ef5c4eaef012aaf49de4c481941ac6c15d323a837ac2f3b910/unity_video_generation/characters/apprentice-head-base/standard-poly/apprentice-head-base__Dot-2__20261213-211105__v01/metadata.md)、[#206 耳](https://github.com/xdxd-lab/3D_Assets/blob/8a65c0dda961c96758ab2977e21f65c6db8ef7151b05a0fcdffc76d338ed76d0/unity_video_generation/characters/apprentice-ear-pair/standard-poly/apprentice-ear-pair__Dot-2__20261213-231421__v01/metadata.md) 和 [#207 鼻](https://github.com/xdxd-lab/3D_Assets/blob/aca9d29453f06b347668ef2761a6c0b90c766a1132ea64cfb868ceae5bd84c7c/unity_video_generation/characters/apprentice-rounded-nose/standard-poly/apprentice-rounded-nose__Dot-2__20261213-234310__v01/metadata.md) 做不縮放的正面／三分之二試裝。嘴片正面 120 個頂點向頭模表面外凸 0.34–0.72 mm，背面 120 個頂點向內約 0.85 mm，避免正面浮起留下明顯間隙。參考零件僅入試裝圖。
- Blender 4.3.2 原檔重開與 GLB 回讀通過，面數、尺寸、原點及兩個材質相符。附 720×720 正面和斜側兩張圖；未驗 Unity、蒙皮或表情轉換。
- 網格、材質及預覽為本單新作；入庫不授予第三方重用或散布權。
