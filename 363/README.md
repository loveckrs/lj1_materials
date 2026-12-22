# 363 素材（分類索引）

只放已抽取、前端會用的素材，不放 363 原檔（2.7GB）。分類照兩大包：地圖包 vs 基本素材包。

## 地圖包
- `map/`：地圖素材（地形磚／前景房子／regions 通行／overview）。**目前未抽取**，分類規則見 `map/README.md`。

## 基本素材包 `basic/`
- `basic/effects/`：特效
  - `basic/effects/spr/`：特效 gfx 全部 group 原始 .spr（184 檔、58 gfx；玩家 37 招 36 gfx＋怪物 5 gfx＋寫死 4394/5846/5201/5263/3671＋附層 2954/2955/5264/10710＋怪物命中 4162/4674/4580/4697/4656，另含 182 已有圖 3104/3943/2941 對照）
  - `basic/effects/list-spr-363-需要的gfx.txt`：363 list.spr 對應定義整段（含 `[`／`<` 音效記號，烘焙要保留音效事件）
- `basic/icons/skill-icons-tbt/`：技能圖示（黑妖 tbt 1097/1100/1103/1106/1109/1112/1115/1118/1121/1124/1127/1130/1574/1575/430＋1577 備選＋363 SpellIcon-363.idx，共 17 檔）
- `basic/sound/`：音效
  - `basic/sound/skill/`：技能／特效音效 wav 27 支（list.spr `[` 記號 22 支＋怪物命中 `<1391/<1836/<3016/<3065/<3074` 5 支；`<` 其餘 19 支在 182 Sound，檢查時看基本素材包音效目錄不要誤報缺檔）
  - `basic/sound/equip/`：穿脫裝音效 wav 61 支（2800–2863，含 2859 矛）＋`equipsound-363.def` 對照表
- `basic/sprites/`：角色／怪物／NPC／變身精靈圖。**目前未抽取**，分類見該目錄 README。
- `basic/ui-dialog/`：對話框／HUD／UI 素材。**目前未抽取**，分類見該目錄 README。

## 其他
- `docs/`：交辦文＋缺特效／缺圖示清單（內容為抽取當時紀錄，路徑以本索引為準）
- `manifest.json`：逐 gfx 檔案與大小、圖示、音效編號，及 `layout` 分類路徑

烘法：特效進基本素材包 `game-assets/sprites/magic/<gfx>/` 並更新 sprite_catalog.json，圖示進 `game-assets/skill-icons/<技能id>.png`，音效進基本素材包音效目錄；全部同一 manifest、不另開增量層、地圖包不動。
