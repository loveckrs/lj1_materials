# 363 素材包（給前端，進基本素材包第一版）

前端說沒有 363 原檔／解包目錄，所以從本機 363 主程式 Sprite.pak 只抽需要的，不推 2.7GB 原檔。

- `spr/`：需要的特效 gfx 全部 group 的原始 .spr（玩家37招36 gfx＋怪物5 gfx＋寫死4394/5846/5201/5263/3671，另含182已有圖3104/3943/2941對照）。清單見 docs/182現有技能缺特效圖清單.md
- `list-spr-363-需要的gfx.txt`：363 list.spr 對應定義整段（含 [音效記號，烘焙要保留音效事件）
- `icons-tbt/`：黑妖圖示 tbt 1097/1100/1103/1106/1109/1112/1115/1118/1121/1124/1127/1130/1574/1575/430（另附1577備選）＋363 SpellIcon.idx
- `sound/`：技能音效 wav（list.spr [記號編號）＋穿脫裝 2800-2875 wav
- `equipsound-363.def`：穿脫裝對照
- `docs/`：交辦文＋缺特效/缺圖示清單
- `manifest.json`：逐 gfx 檔案與大小、音效編號

烘法照 docs/給前端AI-363特效圖示音效進基本素材包.md：特效進 game-assets/sprites/magic/<gfx>/ 並更新 sprite_catalog.json，圖示進 game-assets/skill-icons/<技能id>.png，全部進基本素材包第一版同一 manifest，不另開增量層、地圖包不動。

補抽（前端烘焙發現）：2954（2943附層）/2955（2951附層）/5264（5263附層）/10710（5846=10710真圖源，分片Sprite00/09-15.pak）SPR全組＋list.spr定義已補；sound/2859.wav（矛穿脫音，equipsound [2859]）已補。manifest.json已更新。

補抽2（前端飛行特效連帶檢查）：怪物命中 4162（8組）/4674/4580/4697/4656 SPR全組＋list.spr定義已補；音效記號 <1391/<3016/<3065/<1836/<3074 的 wav 已補進 sound/（182 Sound 與363 listing 大小/日期相同）。manifest.json已更新。
