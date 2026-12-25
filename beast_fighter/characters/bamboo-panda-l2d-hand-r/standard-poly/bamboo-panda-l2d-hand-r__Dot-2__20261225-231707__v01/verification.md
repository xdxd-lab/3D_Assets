# #366 驗收

- Blender 重開、GLB 回讀，皆單一閉合 mesh、720 tris、1 mat／COLOR_0、Open morph；有限座標、無退化面。兩端點尺寸完全相符，所有 11 個 Open 權重閉合拓撲通過。
- 231 狀態/格式（11權重 ×7肘角 ×3腕角），每姿勢149 新舊兩網格共線取樣，實際右前臂最小重疊 54.4937 mm。
- 81 個肩肘腕連鎖及 Open 權重組合（肩/肘 ±30/0、腕 ±15/0、Open 0/.5/1），實際右臂鏈變換與腕 pivot 一致，最小搭接54.5020 mm。
- 實際左右掌 GLB 11 Open 權重鏡面誤差最大 4.2147e−8 m；頂點色最大誤差0，兩側可獨立變形。7張 RGBA 通過透明邊界、完整畫布、alpha 連通區與目檢。
- 原始數據 readback.json、compound-poses.json、mirror-check.json、validation-images.json。未測 Cubism、完整 rig、遊戲。
