# 363 素材（分類索引）

363 客戶端（`363-clean.rar`）**全部抽取**後分類存放，之後更新直接取用。不放原檔 rar 與原始 pak（內容已抽出）；程式檔（exe/dll/sys/bin 等 30 個）不進 git，清單與 SHA256 在 `full-manifest.json` 的 `excluded_program_files`。

分類照兩大包：地圖包 vs 基本素材包；目前用不到的另外放 `unused/`，不要混進來。

## 地圖包 `map/`
- `map/loose/`：`map/` 散檔全集（7,697 檔，s32/seg 等，依 map id 目錄）
- `map/tile/`：`Tile.pak` 全抽（4,047 檔 .til 地圖磚）

## 基本素材包 `basic/`
- `basic/sprites/`：精靈圖 SPR 全集，依來源分開（分片可能覆蓋主包，兩邊都保留、不要混）
  - `basic/sprites/main/`：`Sprite.pak` 主包 spr
  - `basic/sprites/shard00/`–`shard15/`：`Sprite00–15.pak` 分片 spr
  - 各來源 `_other/`：sp/tbl/alp 等非 spr 條目
- `basic/effects/`：先前挑出的特效子集（58 gfx、184 spr＋list.spr 定義），烘基本素材包第一版用這個；全集在 `basic/sprites/`
- `basic/icons/`：圖示
  - `basic/icons/tbt/<來源>/`：Sprite 主包＋分片 tbt 全集
  - `basic/icons/png/<來源>/`：Sprite 主包＋分片 png 全集
  - `basic/icons/skill-icons-tbt/`：先前挑出的黑妖技能圖示子集（17 檔）
- `basic/ui-dialog/`：對話框／HUD／UI
  - `basic/ui-dialog/img/<來源>/`：Sprite 主包＋分片 img 全集
  - `basic/ui-dialog/loose/`：根目錄登入/UI 圖（jpg/bmp/ico）
- `basic/sound/`：音效
  - `basic/sound/full/`：`Sound/` 全集（4,819 檔 wav/mp3）
  - `basic/sound/skill/`、`basic/sound/equip/`：先前挑出的技能／穿脫裝音效子集
- `basic/text/`：`Text.pak` 全抽（36,787 檔，含 `list.spr`；DES 解密）＋`basic/text/loose/` 根目錄 txt/ini/cfg
- `basic/font/`：`Font/` 字型全集（11 檔）

## 未使用 `unused/`（另外放，不要混進基本素材包）
- `unused/lito/`：LiTo 整套（LTtile/LTsprite/LTsurf/LTicon/LTtext 五個 pak 全抽＋散檔）
- `unused/launcher/`：launcher-c／litolauncher-c pak 條目（自訂壓縮未解，存 `.stored` 原始塊＋`index.json` 索引）
- `unused/banner/`：banner 廣告圖
- `unused/data/`：根目錄 .dat 資料檔
- `unused/misc/`：.url 等雜項

## 其他
- `index/`：各 pak 的 .idx 索引原檔（重新打包/核對用）
- `full-manifest.json`：全抽取各分類檔案數/大小、未進 git 的程式檔清單與雜湊
- `manifest.json`：先前特效子集逐 gfx 清單
- `docs/`：交辦文＋缺特效／缺圖示清單；2026-12-29 新增 363 源檔缺失 72 檔與 286 重複衝突權威查證（`給前端AI-363源檔缺失72與286重複權威查證.md`＋`source-frame-issues-verified.csv`＋`source-duplicate-conflicts-verified.csv`）
