# 驗收紀錄

- [x] Blender 4.3.2 重開、GLB 回讀：各 1 mesh、576 triangles、1 材質、尺寸與 pivot 一致；四 morph 都保存。無零面／非有限頂點，拓撲閉合。
- [x] 35 組頭轉−15～15°、側傾−10～10°（每5°）組合，以真實頭／軀幹固定 GLB 比較。每組使用兩個獨立 BVH 奇偶射線方向確認頸部與頭/身有體積疊合；最少 241 / 145 個頸頂點位於頭／身內。中央前投影區域每姿勢 273 取樣點，總 9,555 點全部由頭、頸或軀幹覆蓋。不是原生 Cubism 變形或任意相機保證；3 張 QA 圖提供可視轉角證據。
- [x] 正面與斜面皆保留透明 RGBA 全畫布、無背景邊緣，獨立部件不含參考物；QA 圖才含 #327/#324。PNG 驗證資料詳 validation-images.json。
- [x] 原創形狀和專案公共色票，沒有抽取現有圖包或第三方模型。
- [ ] 未做完整 Live2D/Cubism、PSD、遊戲與手機執行驗證。本次只新增獨立素材版本，不覆寫舊檔或遊戲。

證據：validation-geometry.json、readback.json、validation-images.json、qa-neutral.png、qa-left.png、qa-right.png、build.py、verify.py。
