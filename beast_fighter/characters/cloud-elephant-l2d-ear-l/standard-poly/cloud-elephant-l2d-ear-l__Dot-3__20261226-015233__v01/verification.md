# 驗收
- Blender 4.3.2 雲端：BUILD_OK / VERIFY_OK，重新開啟 BLEND 及 GLB 回讀，704 tris、雙材質、pivot 一致，無 NaN/退化三角面；幾何焊接後閉合無開邊。高度280mm。
- 實際頭 #375：X ±35° 五級、Y ±25° 五級共25姿態/格式，49射線/姿態，最小軸向搭接47.946mm >25mm，含正面翻動與傾轉。
- 7張 RGBA 透明獨立層（5×2048²，2×768²），四角透明，透明 RGB 清零。僅一個過亮半透明像素校正，保留 alpha 與不透明像素；p99 最高7.913/255，max11.878/255。五張QA對照圖。
- readback.json、alpha-check.json 原始結果；非完整 Live2D/Cubism 或遊戲驗收。
