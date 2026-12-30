# lj1_materials（私人素材倉庫）

只放「已抽取」的素材，不放原檔。363 已全部抽取分類，之後更新直接取用。

## 放什麼
- `363/`：363 客戶端全抽取，分類見 `363/README.md`
  - `363/map/`：地圖包（map 散檔全集＋Tile 地圖磚全抽）
  - `363/basic/`：基本素材包（sprites 精靈圖全集依主包/分片分開、effects 特效子集、icons 圖示、ui-dialog 對話框/HUD/UI、sound 音效全集、text 文字全抽含 list.spr、font 字型）
  - `363/unused/`：目前用不到的另外放（LiTo 整套、launcher、banner、雜項），不要混進基本素材包
  - `363/index/`：各 pak 的 .idx 索引原檔
- `182/`：182 抽取子集（船艙海面、地圖磚、夢島、內嵌 SPR 等），同樣只放抽取後檔案，見 `182/README.md`。
  - `182/depth/`＋`182/basic/sprites/main/`＋`182/map/loose/`＋`182/index/Sprite.idx`：2026-12-29 深度重烘全集（SPR 原檔 61,129、地圖 chunk 2,577、part 原始記錄索引、深度 RE），見 `182/depth/README.md`。
  - `182/map/tile/`＋`182/index/Tile.idx`：2026-12-29 補 182 `Tile.pak` 完整抽出 TIL 原檔 4,027 檔（數字 bank 4,026、0–4053，438,357,413 bytes；含非數字 `list.til`），全圖逐格深度重烘用，**182 原版、勿拿同號 363 地磚替代**；2026-12-30 補 182 `.lac` 7 檔（pier1-4、ship1/2、water）；索引 `182/depth/tile-index.csv`，見 `182/depth/README.md`。

## 不放什麼
- 363 原檔（`363-clean.rar` 約 2.7 GB）、182 客戶端原檔、原始 pak：內容已抽出，不進 git；另外雲端備份。
- 程式檔（exe/dll/sys/bin 等）：不進 git，清單與 SHA256 在 `363/full-manifest.json`。
- 基本素材包／地圖包出包產物（GB 量級）：放後端 `update/`，不進 git。

## 核對
- `363/full-manifest.json`：全抽取各分類檔案數/大小、程式檔清單。
- `363/manifest.json`：特效子集逐 gfx 檔案與大小、音效編號。
- `SHA256SUMS.txt`：本倉庫逐檔 SHA256（不含 .git 與本檔本身）。
