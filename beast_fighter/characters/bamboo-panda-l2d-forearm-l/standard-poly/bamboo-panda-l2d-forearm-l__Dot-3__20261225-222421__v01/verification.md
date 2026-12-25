# 驗收
- Blender 4.3.2 雲端 CPU，BUILD_OK / VERIFY_OK；重新開啟 BLEND、GLB 回讀，均單件 720 tris、1 材質，pivot 和尺寸誤差 <1 μm，無非有限數、退化三角形、開邊。
- 實際 #362 上臂與腕部代理：-30 到 +30°，2° 步進 31 姿態，各介面 49 射線；原檔與 GLB 共各 1,519 射線/介面，最小肘部軸向重疊 67.329 mm、腕代理 60.842 mm，均超過 25 mm。此為幾何搭接驗證，不等同實際 Cubism 或最後腕部配件驗證。
- 正面三姿態 2048²，兩個 ±15° 768²，RGBA、四角透明；透明像素 RGB 歸零，白邊亮度提升 p99 最高 8.962/255，未需校正。
- 參考 readback.json、alpha-check.json 和 qa-forearm-*.png。
- 腳本 build.py、verify.py、alpha.py 可重產；重跑前依 metadata 取回指定上臂 GLB。無遊戲修改。
