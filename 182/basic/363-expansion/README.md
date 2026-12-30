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
- `mapping-22000-22022.csv`：圖號碰撞 23 號登記（2026-12-29 同步，
  狀態 REGISTERED_NOT_BAKED，見下方專節）。
- `mapping-digit-conflict-22017-22048.csv`／
  `list-spr-definitions-digit-conflict.txt`：數字衝突全改（2026-12-30
  使用者定案）：2760–2810 飄血數字/MISS 號段內所有非數字 GFX
  全改 22017–22048，含黑妖男女本體 2786/2796→22017/22021、
  商人 2794→22019、36 範本、技能 10003/10004/12057 castgfx。
  22017–22022 原 source-only 登記改為本體號；殺人蜂 2788/2789
  先前已改 18093/18094 不重複。前端烘 22017–22048 入基本包、
  5861=22017、5862=22021、2907=22019 繼承引用同步，
  後端跑 `lj1_182server/bat/apply-gfx-digit-conflict.bat`。
- `summon-repair-279-manifest.json`／`summon-repair-279.csv`：
  GM 召喚清單（L1Monster 1098 範本／504 GFX）中手機正式包缺圖或
  動作不全的 279 主 GFX 補充清單（2026-12-29）。其中 212 種不在
  本包 `manifest.json`（範本 182 後端本來就有、只是手機沒烘圖），
  前端烘包必須連這份一起烘，否則隨便召喚一隻 363 怪仍不正常。
  含 npcids、名稱、363 定義、影子／衣層／overlay 附屬 538 GFX、
  原圖路徑、alias 目標；246 種有直接原圖、33 種 alias 目標全有，
  無一缺源（附屬層僅 5292 為 363 原版缺檔，登記不畫）。
  proposed_gfx 22000 段須與後端 apply 同發布節點才啟用。
- `skill-fx-119-manifest.json`／`skill-fx-119.csv`／
  `skill-fx-119-definitions.txt`：手機素材包技能 GFX 缺登記
  119 種（主 77＋第二段 43，5410 重複；怪物/Boss 特攻為主，
  如鐮刀死神 3396、冰裂術 3685、三龍炮 4156/4163/4166、
  熊貓臉 6317）＋附屬層遞迴 54 種，共 173 GFX（2026-12-29
  核對）。182/363 list.spr 定義 173/173 全有、182 Sprite.pak
  原圖 0/173、363 原圖 173/173 全有（953 檔、約 51MB，
  已在本 repo `363/basic/sprites/`，不重複複製）。原號烘入，
  無改號、無 alias、無缺源。其中 51 種不在本包 `manifest.json`、
  53 種定義不在 `list-spr-definitions.txt`，前端烘包必須連
  本份一起讀並登記 catalog，否則這批特攻仍播不出來。
  attr8=screen（83 種）、attr128=multiply（12 種），照一般分派。

## 編排規則
- `363_original_number` 909 種：182 無圖、363 有圖，原號補入。
  其中怪物主 GFX 146 種（315 怪物範本用 235 GFX）。
- `alias_only` 113 種：本號無圖、定義 `parts=目標` 繼承圖源，
  照定義 alias 目標（目標已一併編排），不要判缺圖。
- `182_partial_keep` 31 種：182 已有部分圖（parts 少於 363 定義），
  保留 182 圖與定義，不覆蓋、不改號。
- `182_already_have` 276 種（主清單內）：182 已有完整圖，不動。
- `conflict_remap` 4 種：2803–2806 撞 182 飄血數字號段 2760–2809，
  原改 18095–18098，2026-12-29 已被 22000 段登記取代，
  改 **22006／22007／22015／22016**（manifest／mapping／templates／
  定義引用全同步，勿再烘 18095–18098 殭屍王）。
  艾德連/殺人蜂 18090–18094 不變；
  **18090–18999 整段預留 363 補充衝突改號**，下一個從 18099 起，
  18095–18098 空出後不要自行重用（前端檔另有殺人蜂附屬層說法待定版）。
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
- 後端範本 gfx 欄：原號的不用改；改號的範本要用 assigned 號，
  templates-363-only.csv 已標。艾德連 18090、殺人蜂 18093
  後端已改（acbb99b8）；殭屍王 22006 等 22000 段後端 apply 未跑，
  前端烘包與後端須同發布節點才生效，不要先改 DB。

## 圖號碰撞 22000–22022 登記（2026-12-29 同步，未烘未生效）
363 舊號 2760–2808 段與 182 飄血數字 2760–2809／MISS 2810、
黑妖玩家 2786/2796、商人 2794 碰撞的 23 號，登記改 22000–22022，
完整對照 `mapping-22000-22022.csv`，manifest 頂層
`gfx_collision_22000_22022` 同步登記。狀態 REGISTERED_NOT_BAKED：
前端尚未烘入基本素材包、後端 apply 未跑。
- 本包 `gfx[]` 內的殭屍王 2803/2804/2805/2806 已改 assigned
  22006/22007/22015/22016，舊 18095–18098 編排作廢，不要烘兩套號。
- 其餘 19 號不在本包 `gfx[]`（182 已有範本／技能／source-only），
  照 mapping 表以 `363/basic/sprites/` 原圖烘新號。
- 2786/2796 黑妖玩家、2794 商人絕不全域改號；22017–22022 只是
  source 像素號。飄血 2760–2809／2810 不覆蓋、不全域 alias。
