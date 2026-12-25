# 極光雪地小熊（原創）｜左腳掌／後爪 v001
- [工作單 #349](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/349)（L2D-120-047）。Dot#2 原創圓潤、寬而短的雪白熊掌；腳趾柔和暗紋與冷灰漸層，無尖爪。未擷取既有 AVIF、品牌或第三方模型；原創素材公開入庫供 xdxd-lab 協作，未另授第三方再利用權。
- Blender 4.3.2，m、+Z 上/+Y 前，左 X<0；GLB Y-up。踝 pivot (-0.10,0,0.05)m，投影 (1187.840,1761.280)px。W×D×H 125.765×138.636×82mm，326 頂點、648 三角面（≤700）、1 材質，雪白 #EEECE5／冷灰 #B7CDD8／深藍灰 #384A54；COLOR_0 頂點色，無外部貼圖。踝上隱藏填充32mm。
- 中性足底 Z=0，19 個共平面頂點。Blender F1/10/20/30 = 0/−30/+30/0° 踝X旋轉；GLB 中性單網格，可獨立配關節。ArtMesh AB_Foot_L／ParamFootLAngle。膝→踝局部 (0,0,−.11)m；足掌應疊在小腿末端，髖/膝/踝聯動需另外配置。站姿地面約束與擺動足分開，不聲稱任意屈膝皆足底貼地。
- 正面及 ±15° 全畫布 2048² RGBA，正交 1.25m、相機(0,3,.5)看(0,0,.5)；雪熊共用柔光（88/48/58W）及 Standard/None exposure 0，Cycles CPU。QA 深灰小腿僅用於接合預覽、不入 GLB 或正式透明分層 PNG。
- 重跑：將固定 [#346 左小腿 Blender](https://github.com/xdxd-lab/3D_Assets/tree/9f3275b3eee7cb4c7c7486907806e8b4c1ac828731bc30f5229f1f0dd76877d2/whackamole_polarbear/characters/aurora-bear-l2d-shin-l/standard-poly/aurora-bear-l2d-shin-l__Dot-2__20261225-191607__v01) 放至相對目錄 ../shin346/delivery/aurora-bear-shin-l.blend，建立 delivery/，執行 Blender background build.py、validate.py，再以 Python validate_images.py 驗 PNG。未驗 Cubism 或遊戲內完整 IK。
