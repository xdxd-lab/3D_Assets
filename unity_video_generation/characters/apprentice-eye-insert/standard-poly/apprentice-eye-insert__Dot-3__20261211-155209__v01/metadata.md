# 阿澄視線眼組｜一般版 v01
- [工作單 #174](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/174)；作者 Dot#3。左右各三層：眼白、藍紫虹膜、深色瞳孔，六個可獨立移動或換材質的網格。近端較寬，遠端較窄。不含頭部、眼皮、臉部骨架或動畫。
- [固定版來源](https://github.com/xdxd-lab/unity_video_generation/blob/c54d833a6defc7911229921a01e2f2b200ea4de5/unity/Assets/Editor/StoryBuilder.Apprentice3.cs#L211-L221) 的三分之四側臉、藍紫虹膜及可移動視線概念。幾何和材質均新建，不複製原程式、圖像、網格或第三方素材。依本次授權入公開庫，不另行聲明第三方再授權。
- 整組 95.86 × 10.45 × 55.15 mm（X×Y×Z），兩眼中心距 54 mm。配戴原點位於眼白背面中央，−Y 朝前、Z 向上，GLB Y-up。可個別移動眼白、虹膜或瞳孔，也可移動 GAZE_SHIFT_L／R 同時帶動虹膜與瞳孔。示範沿 +X 3.5 mm、+Z 2.5 mm；原檔仍是中性姿勢。
- Blender 4.3.2 重開與空白場景 GLB 回讀通過；932/1000 三角面，六個閉合網格，六次獨立移動驗證，眼白覆蓋與前後順序於中性及示範姿態通過射線核對，無外部 URI。詳見 verification.json。
- 正面、斜側和偏視示意為 720×720 Blender 渲染，輕量降噪及調色盤壓縮；棚景和示範偏視未匯出。未在原角色試裝或測試 Unity。高精方向：新增虹膜放射細紋、軟化輪廓，保留固定位置及層順序。