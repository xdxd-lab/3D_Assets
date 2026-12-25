# 驗收
- 雲端 Blender 4.3.2：BUILD_OK / VERIFY_OK；重開 BLEND 與 GLB 回讀各 362 頂點、720 tris、1 材質，尺寸與 pivot 一致、無 NaN/退化面/開邊。
- 實際 #369 大腿與足代理，X、Y 軸各 -30° 至+30° 每2°，共62姿態/格式，每介面49射線；最小膝軸向重疊63.537mm、踝代理58.827mm，均 >25mm。
- 三張 2048²、兩張 768² RGBA，四角透明、透明 RGB 清零；白邊亮度提升 p99 最大6.918/255，無須校正。三張 QA 對照圖；readback.json、alpha-check.json 含原始數據。
- 未實測 Cubism、實際足掌或遊戲。
