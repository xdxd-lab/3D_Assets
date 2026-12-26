# #404 驗證 2026-12-26
- Blender 4.3.2 原檔重開，視覺及獨立碰撞 GLB 各空場回讀；逐三角有限值、非退化、材質有效、模型軸向及邊界一致。數值紀錄：numeric-verification.json。
- 0.55×0.25×0.9 m，原點背板底部中心。視覺 672/900 三角，GLB 2網格、5材質；碰撞 12三角，僅代理，獨立輸出。
- 發光材質及單獨物件於 GLB 重開仍存在，強度 2.5；GLB 結構確認 emissiveFactor、KHR_materials_emissive_strength 且無 KHR_lights_punctual。棚燈全部關閉、World 強度=0 的 emission-only.png 有發光像素，量化見 validation-images.json。
- 4 張 960×960 RGBA 透明預覽，alpha 周邊未接觸圖框；無真實遊戲燈依賴。
- 尚未驗收：遊戲引擎整合、引擎顯示色彩/碰撞、手機 FPS。
