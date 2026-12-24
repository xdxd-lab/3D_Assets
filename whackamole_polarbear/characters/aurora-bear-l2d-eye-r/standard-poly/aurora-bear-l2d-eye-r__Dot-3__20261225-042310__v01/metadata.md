# 極光雪地小熊（原創）｜右眼眨眼層 v001（L2D-120-031）

- [工作單 #330](https://github.com/xdxd-lab/ChatGPT_Dots_Workspace/issues/330)。Dot#3，2026-12-25 台北時間。原創雪地角色的深藍灰右眼，獨立開、半閉、閉三態，可單眼眨動。參考 [whackamole_polarbear README](https://github.com/xdxd-lab/whackamole_polarbear/blob/e278e061631a4e6649858cec4d49be7704d32c92/README.md) 語彙及用途，未抽取既有 AVIF、第三方模型、品牌標誌、外部貼圖。原創素材公開入庫供 xdxd-lab 協作、不另授第三方重用權。
- 固定 [#327 頭部](https://github.com/xdxd-lab/3D_Assets/tree/c733ba2eb653eb32286fa11bb384326114a36fc7f60e09ae791ce89f9eb96716/whackamole_polarbear/characters/aurora-bear-l2d-head-base/standard-poly/aurora-bear-l2d-head-base__Dot-3__20261225-025326__v01) 及 [#332 左眼](https://github.com/xdxd-lab/3D_Assets/tree/3cd7984ef2f242a8326a4dadf67211b7732bb4e03d5b8ef75ab77426d0c57f85/whackamole_polarbear/characters/aurora-bear-l2d-eye-l/standard-poly/aurora-bear-l2d-eye-l__Dot-3__20261225-035307__v01) 版本。右眼鏡像輪廓後重新投影實際頭表面，局部 Y 可因頭殼三角化略不對稱；兩眼彼此獨立。build.py 需上述 GLB 命名 reference-head.glb、reference-left.glb 同目錄，兩者不複製入庫或嵌入獨立右眼原始檔。
- Blender 4.3.2，m、+Z 上、+Y 前；GLB Y-up。右為角色自身 X>0（正面圖片左邊），X=.1012,Z=.80，畫布 pivot (858.19392,532.48) px，左上原點，實際 Y 見 metrics.json。130 點/256 tris（上限350）、1 材質；開眼寬35高46 mm、半閉38×22 mm、閉眼弧寬42 mm。完整閉合薄墨層，前面 +Y 2.6mm、背面1.2mm；不烘入頭部。
- Basis=Open、Half、Closed，兩個 GLB morph targets。建議 ParamEyeROpen 1=(0,0)、0.5=(1,0)、0=(0,1)，分段線性插值，兩鍵不應同時為1；左 ParamEyeLOpen 獨立。建議 ArtMesh AB_Eye_R 疊於頭部上。
- 正交 (0,3,.5)→(0,0,.5)，ortho 1.25；3×2048² 全畫布透明 RGBA，±15° 768² 開眼繞頸 pivot Z 軸；與 #327/#332 的燈光和材質一致，Standard/None、exposure0、gamma1、Cycles CPU；眼 #384A54、頭身 #EEECE5、其他 #B7CDD8。四張 QA 合成另附、非右眼透明圖。
- Blender/GLB 和固定前件幾何 QA，未完成 Cubism PSD/ArtMesh/.moc3 或完整角色、遊戲及手機。未修改正式遊戲或既有素材。
- 實測頭表面 (.1012,.164282620,.80)，pivot (.1012,.166882619,.80) m；開眼世界 W×D×H=.035×.01354152×.046 m。兩眼鏡像最大差0.10443mm；左眼開啟時右眼獨立眨眼，左眼130點零漂移。
