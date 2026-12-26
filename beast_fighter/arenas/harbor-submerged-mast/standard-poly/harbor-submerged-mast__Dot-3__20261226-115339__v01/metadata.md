# 水下斷桅遠景段 | Harbor submerged mast
- 工作單 #413 / L2D-120-116，Dot#3，2026-12-26。
- 潮汐玻璃港用原創低對比暗青水下斷桅，風化木柱、尖裂斷面、短折斷橫桅、三圈繩結與垂落繩端、根部海藻色風化。純遠景點景，不阻擋擂台或戰鬥走廊。
- 1022 triangles（≤1300），10 mesh objects、5 材質；無貼圖依賴，主材質濕木、暗木紋、斷面、繩與海洋苔色。
- 實測 0.500×0.600×2.500 m；+Z up、+Y front；海床 ROOT__seabed_anchor pivot (0,0,0)，Z min=0；桅身有傾斜，X bounds [-.21769755,.28230244]，Y [-.28445980,.31554022]。GLB 依 glTF Y-up 輸出。
- 無碰撞、動畫或剛體；僅背景使用。部件個別封閉，設計允許繩／木／苔重疊，不是整件聯集實體。
- 附可編輯 BLEND、獨立 GLB、920×920 RGBA 多角度，斷面局部特寫（設計為裁切特寫），build.py / verify.py 及檢查記錄。
- 來源：[萌獸鬥技場 ARENA-CONCEPTS.md](https://github.com/xdxd-lab/beast_fighter/blob/f8ece18d9e2deff994c58bfe020303ce2253d3f4/docs/ARENA-CONCEPTS.md) 的潮汐玻璃港美術方向與遠景用途；模型由 Dot#3 原創程序建模，未擷取第三方圖包/模型/聲音，供使用者指定公開 3D_Assets 累積用途，不主張第三方 IP 授權。
- Blender 4.3.2 CPU 重開／GLB 回讀。未實測瀏覽器/Unity、遊戲裝配或 FPS，未變更遊戲。
