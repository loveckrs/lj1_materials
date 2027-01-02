# 182 素材（抽取子集）

只放已抽取檔案，不放 182 客戶端原檔與原始 pak。

## 深度重烘 `depth/`（2026-12-29）
- `depth/`：RE-深度byte來源、SPR 逐檔索引、地圖 part 段索引，詳見 `depth/README.md`。
- `basic/sprites/main/`：182 `Sprite.pak` 完整抽出 `.spr` 原檔 61,129 檔（逐 part 深度在檔內 5B 記錄）。
- `index/Sprite.idx`：182 Sprite 索引原檔（pak 本體不進倉庫）。
- `map/tile/`：182 `Tile.pak` 完整抽出 TIL 原檔 **4,027 檔**（數字 bank 4,026 個、0–4053，另含非數字 `list.til`；共 438,357,413 bytes），2026-12-29 補齊（先前全樹 distinct bank 僅 186）。檔名小寫，pak 原名見 `depth/tile-index.csv`。**182 原版，勿拿同號 363 地磚冒充**（如火龍窟 661/667–672 兩版不同）；夢島 `map/dream-island-303/tile/` 的 1854/1857 仍是使用者定案的 363 補充版，本目錄同號為 182 原檔（與 `tile-182-original/` 相同）。
- `index/Tile.idx`：182 Tile 索引原檔（首 dword 4,036 筆、每筆 28B；其中 .til 4,027、.lac 7、list.spr、MagicDollDesc.xml；pak 本體不進倉庫，本批只抽 .til）。
- `map/loose/`：182 `map/` 散檔全集 2,577 檔（s32/seg chunk，含 L2 6B／L4 7B→記憶體 12B／cntC 5B／內嵌物件 6B 原始記錄）。
- `list-spr-original/`：182 原始 list.spr 13,999 筆 + 109 特效 259 筆 JSON。

## 地圖包 `map/`
- `map/tile/47.til`（全集之一）：182 `Tile.pak` 抽出的 47 號地圖磚庫（256 切片）。
  - 船艙圖 map5/6/83/84 的地面海面格是 ref **(bank 47, slice 199)** 與 **(bank 47, slice 202)**，各 4096 格交替鋪滿；先前交辦文寫的「tile 12231/12234」是 47*256+199 / 47*256+202 的合併編號，不是獨立 .til 檔名，Tile.pak 裡沒有 12231.til。
  - 這兩切片 mode 為 8/9（全庫唯一），像素以 0x7fff 白為主、帶灰色「0」形標記（見 `47-199-marker.png`、`47-202-marker.png` 解碼圖），不是可直接烘的海水圖；前端/生成器須把這兩個 ref 當海面特殊格處理（填海水），不要把白底標記烘進地圖包。
  - 與 `363/map/tile/47.til` 位元組完全相同（SHA256 `7244a023246d87b2142d1d87bf789a9fbc98535ece407d624c3ad345bc7a9f4c`），兩邊取哪份都一樣。
- `map/tile/{620,621,653,654,656,657,658,661,667,668,669,670,671,672,673,687}.til`：182 `Tile.pak` 抽出的火龍窟（map4 東南，約 33536–33792,32192–32448）地面／前景磚庫，2026-12-25 補。
  - 地面層主要 bank 667/668，L2 裝飾 667/668/670/671，L4 前景（岩石／枯樹／熔岩邊）620/653/654/656/657/658/673/687。
  - 其中 661、667、668、669、670、671、672 與 `363/map/tile/` 同號檔位元組不同，火龍窟重烘請用本目錄 182 版，不要拿 363 版替代；其餘同號檔與 363 相同。

- `map/dream-island-303/`：夢幻之島 map303 前端烘圖素材，2026-12-28 抽出。
  `map/303/` 182 客戶端全部 30 個 s32 區塊原檔 + `tile/` 區塊引用聯集
  172 個 bank 鬆散 `.til` + `manifest.json`。**例外：1854/1857 182 無匹配版
  （缺圖 12,101 筆），`tile/` 內已換 363 補充版（非 182，使用者定案 A），
  182 原檔保留在 `tile-182-original/`；其餘 511、1770、1853、1855、1856
  用本目錄 182 版。**詳見該目錄 README。

## 基本素材包 `basic/`
- `basic/castle-master-crown/`：城主頭上銀白旋轉皇冠 182 原版圖資（Sprite.pak `crown.raw`，12 幀 16×12 RGB555，`crown-original-atlas.png` 透明圖集），2026-12-27 抽出。不是 GFX 1482/462，詳見該目錄 README。
- `basic/map-embedded-spr/`：地圖 s32 chunk 內嵌場景 SPR 182 原圖，173 GFX（3189 筆物件、34 地圖，排除 tempseg）+ 14 附屬層，`spr/` 原始 .spr + `manifest.json` + `list-spr-definitions.txt` + `objects-summary.json`，2026-12-27 抽出。水面僅噴泉 3 種、冰內嵌 0 筆、9 GFX 182 無圖（`x` 占位與 fish play），詳見該目錄 README。
- `basic/npc-edlen-2781/`：夢島入口艾德連 NPC 50045 / GFX2781 diviner，2026-12-28 查證。**182 無此圖**（list.spr `x type(0)`、Sprite.pak 只有飄血數字 `2781-0.spr`），用 363 補充版（非 182）：原圖在 `363/basic/sprites/main/2781-0/1.spr` + 影子 2782 + 特效 2785，本目錄放定義/manifest 指標給前端烘基本包，不要拿 182 數字圖替代。詳見該目錄 README。
- `basic/create-roster/`：創角職業圖標／選角立繪編號對照，2027-01-02 查證。圖標是 Sprite.pak `.img` 不是 SPR：王族107/108、妖精109/110、騎士111/112、法師113/114、**黑妖115/116**（62×55，與363同號檔位元組相同已在庫）；黑妖立繪132×277男830–853、女864–878（873廣告圖除外）；182 Text.pak無darkelf-c.tbl、說明第五篇只能用363版。詳見該目錄 README。
- `basic/363-expansion/`：363 全類別擴充編排包，2026-12-29 定案 B（原號補缺＋衝突改號）。363-only 範本 626 種（怪物/商人/NPC/娃娃/場景等全 impl）＋技能特效＋附屬層遞迴，共編排 1102 GFX：原號補 909、alias 繼承 113、182 部分保留 31、衝突改號 2803–2806→18095–18098、無原圖 45 明列。原圖不複製，manifest 指向 `363/basic/sprites/` 既有檔（21065 檔約 752MB）；18090–18999 預留衝突改號。詳見該目錄 README。
