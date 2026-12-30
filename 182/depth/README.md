# 182 深度（depth byte）重烘素材

2026-12-29 補。前端逐 part 重烘圖與深度用；不放原始 pak（倉庫規則，
`.gitignore` 擋 `*.pak`），改放完整抽出的原檔與原始記錄索引。

## 內容

- `RE-深度byte來源.md`：182 PC `common.bin` 靜態反編譯定案。深度是
  SPR part 記錄原值，載入原樣複製、無公式；排序 key
  `(cell 繪製序, depthByte 升序, 插入序號降序)`，同深度後插入先畫。
- `../basic/sprites/main/`：182 `Sprite.pak` 完整抽出的 `.spr` 原檔
  **61,129 檔、1,108,002,283 bytes**（檔名小寫，pak 原名見
  `spr-index.csv` 的 `pak_entry`；無大小寫碰撞）。逐 part 格式見 RE §1：
  可選 `SPR_0` magic、frame 數/調色盤、每 frame 14B header
  （bbox 4×i16、跳過 4B、u16 part 數）、每 part **5B
  （i8 x、i8 y、u8 depth、u16 圖索引）**，之後圖數/offset 表/圖資料。
  236 個條目不合此格式（RE §4），原檔照放、勿假設可解析。
- `spr-index.csv`：61,129 列 `file,pak_entry,pak_offset,size,sha256`。
- `../map/tile/`：182 `Tile.pak` 完整抽出 TIL 原檔 **4,027 檔、438,357,413 bytes**（數字 bank 4,026 個、0–4053，另含非數字 `list.til`；檔名小寫、無大小寫碰撞），2026-12-29 補齊全圖逐格深度重烘缺口（先前 182 樹 distinct bank 僅 186；map4 chunk `7ffc7ff7` 引用的 50 個 bank 含 0 號，補齊後全在）。**182 原版，勿拿同號 363 地磚替代**；夢島 1854/1857 的 363 補充版只在 `../map/dream-island-303/tile/`，本全集同號為 182 原檔。
- `tile-index.csv`：4,027 列 `file,pak_entry,bank,pak_offset,size,sha256`。
- `../index/Tile.idx`：182 `Tile.idx` 原檔（首 dword 4,036 筆、每筆 28B：u32 offset、20B 名稱、u32 size；.til 4,027＋.lac 7＋list.spr＋MagicDollDesc.xml，2026-12-30 補抽 .lac 7 檔（pier1-4、ship1/2、water，船艙海面捲動背景用）至 `../map/tile/`，pak 本體不進倉庫）。
- `../index/Sprite.idx`：182 `Sprite.idx` 原檔（首 dword 筆數 68,198，
  每筆 28B：u32 offset、20B 名稱、u32 size）。pak 本體不進倉庫；
  要重抽非 spr 條目（tbt/img 等）需另行處理，本批只抽 spr。
- `../map/loose/`：182 `map/` 散檔全集（2,577 檔，s32 2,285 +
  seg 204 + `.map`/ini/scc；`*.rar` 依倉庫規則排除），地圖內嵌 part
  原始記錄都在 chunk 檔內。
- `map-part-index.json`：2,490 個 chunk 逐檔索引（map、chunk、原點
  座標、各段筆數、`sections` 各段在檔內的 `[offset,length]`），
  前端可直接定位原始記錄，不必重演 parser。
- `../basic/map-embedded-spr/objects-raw.json`：內嵌 SPR 物件原始
  6B 記錄 3,202 筆（含 tempseg 13 筆、標 `tempseg:true`，實機
  3,189 筆），含 `raw_hex` 與世界座標。

## 地圖內嵌 part 記錄格式（重要更正：檔內沒有 12B）

- **L2 6B**（s32 `cntA` 段，`sections.l2_6b`，共 651,640 筆）：
  `u8 x_local, u8 y_local, u32 tile_ref`（`bank<<8 | slice`）。
  入列深度**固定 0**（RE §3，`0x439287`）。
- **L4 檔內 7B**（s32 群組段，`sections.l4`，共 21,811,284 筆；
  每群組頭 `u16 id, u16 cnt` 後接 cnt 筆）：
  `u8 x_local, u8 y_local, u8 depth, u32 tile_ref`。
  **12B 是客戶端載入後記憶體展開形**（x/y/depth 各擴欄＋mode byte
  寫在 +4），檔內不存在 12B 記錄；深度 = byte2 原值（`0x43935a`）。
  seg 版 L4 為 5B（tile 為 u16），共 1,391,452 筆；seg L2 為 4B。
- **cntC 5B**（`sections.cntC_5b`，s32 共 4,076,808 筆）：
  `u8 x, u8 y, u16 tile, u8 layer/depth`，一併索引備查。
- **內嵌 SPR 物件 6B**（`sections.obj_6b`）：
  `u16 gfx, u16 xw, u16 y`，世界 `x = xw*2-0x8000`、y 原值；
  明細見 `objects-raw.json`。
- 座標：chunk 檔名 `%04x%04x`，原點
  `x0=32768+(前半-0x8000)*128, y0=32768+(後半-0x8000)*64`
  （索引 `origin` 已算好）；L2/L4/cntC 世界座標 = 原點 + (x_local,
  y_local)，chunk 範圍 x0..x0+127、y0..y0+63。

## 重烘要點

- 每 part 存 `x, y, depth, 圖索引` 四欄原值與檔內順序；不要用
  y/高度/bbox 重算 depth，不要 clamp（實測到 254），不要 frame 內
  依深度重排。
- 主圖/clothes/影子深度照各自 SPR 檔原值，入列不加偏移；影子多為
  8 不是程式保證。
- 地圖 part 先入列、實體主圖→clothes→影子；等深度後插入先畫。
- 技能補包既有 action JSON 無逐 part 深度欄位，須以本目錄原檔
  重烘，不能只改排序公式。
