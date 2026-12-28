# 363 全類別擴充編排包（2026-12-29，使用者定案 B：原號補缺＋衝突改號）

範圍全部補上：363 有、182 無的 npc 範本 626 種全 impl
（怪物315、商人116、場景物件66、NPC28、娃娃16、矮人13、家具12、
龍傳送門11、傳送NPC10、特效物件9、守衛7、管家6、告示牌6、
守護塔5、佈告欄2、任務NPC2、魚2）
＋技能 castgfx/castgfx2 特效＋ list.spr `109.effect` 特效定義
＋附屬層（101.shadow / 105.clothes / `]NNNN` 特效觸發 / alias 目標）遞迴。

## 檔案
- `manifest.json`：完整對照。`gfx[]` 每列 gfx_363、assigned_gfx、status、
  name_363、categories、template_ids、skill_effects、alias_target、
  source_files（本 repo 既有 `363/basic/sprites/main|shardNN/` 原圖路徑）、
  source_bytes、attached。
- `mapping.csv`：同上精簡版。
- `templates-363-only.csv`：626 範本 → assigned_gfx。
- `list-spr-definitions.txt`：363 定義（已套 assigned 編號與改號引用），
  共 1071 條。`182_partial_keep` 31 種不含在內（182 已有部分圖、定義不覆蓋）。

## 編排規則
- `363_original_number` 909 種：182 無圖、363 有圖，原號補入。
  其中怪物主 GFX 146 種（315 怪物範本用 235 GFX）。
- `alias_only` 113 種：本號無圖、定義 `parts=目標` 繼承圖源，
  照定義 alias 目標（目標已一併編排），不要判缺圖。
- `182_partial_keep` 31 種：182 已有部分圖（parts 少於 363 定義），
  保留 182 圖與定義，不覆蓋、不改號。
- `182_already_have` 276 種（主清單內）：182 已有完整圖，不動。
- `conflict_remap` 4 種：2803–2806 撞 182 飄血數字號段 2760–2809，
  改 18095–18098。連同先前艾德連/殺人蜂 18090–18094，
  **18090–18999 整段預留 363 補充衝突改號**，下一個從 18099 起。
- `no_source` 45 種：363 定義/技能引用但兩版都無圖、無 alias，
  無原圖可補，manifest 明列，不要自創圖。清單見 manifest status=no_source。

## 原圖不重複複製
原圖已在本 repo `363/basic/sprites/`（main+shard00–15），
本包 source_files 共 21065 檔、約 752MB，manifest 直接指向原路徑，
不另複製一份。前端烘包器讀 manifest，把 source_files 以 assigned_gfx
編號烘進基本素材包（改號的檔名 part 後綴不變、只換 GFX 號）。

## 前端烘包注意
- 全量烘入基本包約 752MB 原圖量，手機下載/4GB 機負擔大；
  編排已全量完成，烘包建議照已開放內容增量烘、catalog 先全量登記
  assigned 編號，之後開地圖/Boss 直接取用不再逐隻補。
  若要全量烘入基本包，需使用者另行定案。
- 定義用本包 `list-spr-definitions.txt`，不要用 182 舊定義
  （如四精靈王 act18、閃電球 act19）。
- 後端範本 gfx 欄：原號的不用改；改號的（18095–18098）範本要用
  assigned 號，templates-363-only.csv 已標。艾德連 18090、殺人蜂 18093
  後端已改（acbb99b8）。
