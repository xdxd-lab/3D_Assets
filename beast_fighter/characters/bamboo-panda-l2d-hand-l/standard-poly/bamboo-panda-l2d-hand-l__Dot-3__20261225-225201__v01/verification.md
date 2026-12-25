# 驗收
- Blender 4.3.2 雲端 CPU，BUILD_OK / VERIFY_OK，BLEND 重開及 GLB 回讀各 362 頂點、720 tris、單材質、Open morph；11 種權重無非有限數、退化面或開邊；尺寸一致。
- 實際 #367 前臂：Open 0–1 共 11 取樣，肘 -30° 到 +30° 每10°，腕 -15/0/+15°，共 231 狀態/格式，149 射線/狀態；最小沿 Y 重疊 54.494 mm >25 mm。
- 正面放鬆及張開 2048²，偏航 ±15° 768²，RGBA 四角透明，透明 RGB 清零；邊緣亮度 p99 最高 9.855/255，未需修正。四幀 QA 組合圖已查看。
- readback.json、alpha-check.json 附原始檢查數據。僅 Blender/GLB 及幾何驗證，不等同 Live2D/Cubism 或遊戲驗收。
