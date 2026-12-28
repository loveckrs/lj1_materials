# 艾德連 NPC 50045 / GFX 2781（363 補充，非 182 原圖）

夢幻之島入口傳送師艾德連（npc 50045，map4 33978,32923，heading 4）
後端送 GFX **2781**。182 客戶端沒有這隻 NPC 的圖，必須用 363 補充版，
前端烘進基本素材包。原圖已在本倉庫 363 樹，不重複複製二進位檔；
本目錄是給前端取用的指標與定義（路徑/sha256 見 `manifest.json`）。

## 證據（2026-12-28 查證）

- 182 `list.spr`（Tile.pak 內，sha256
  `4cc4386958b15a137f06eddef6b73eb63dcd04cba4a65c583120531f00a94451`）：
  `#2781  1  x  102.type(0)`，只有占位定義、無動作。
- 182 `Sprite.pak`：只有 `2781-0.spr`（offset 863154911，2188 bytes，
  sha256 `750af19c43e8196a…`），是後期飄血數字圖，不是人物。
  鄰號 2778/2779/2782/2785/2786/2794/2801 在 182 同樣是 `x type(0)`。
- 363 `list.spr`（`363/basic/text/list.spr`）：`#2781  1  diviner`，
  `3.divine(0 25, 0.24:4 0.0:4]2785 0.1:4 … 0.23:4)` 共 25 幀、
  `101.shadow(2782)`、`102.type(12)`。全文見 `list-spr-definitions.txt`。
- 363 原圖已在倉庫：`363/basic/sprites/main/2781-0.spr`（35271 B）、
  `2781-1.spr`（46576 B），附屬影子 `2782-0/1.spr`、特效層
  `2785-0/1.spr`（action3 第 2 幀 `]2785` 觸發）。
- 前端舊 catalog（2026-12-11 本機 `sprite_catalog.json`）把 2781 登記為
  `category=magic, type=-1, name="shuzi piaoxue …"`、只有 action_000
  數字圖；NPC 站立動作是 action 3，照舊 catalog 會缺圖/不當 NPC 畫。

## 前端要做（基本素材包增量）

1. 從 `363/basic/sprites/main/` 取 2781/2782/2785 原圖（sha256 對
   `manifest.json`），依 `list-spr-definitions.txt` 烘 action 3
   （25 幀、每幀 duration 4、影子 2782、特效 2785）。
2. catalog 2781 改為 NPC：type 12（前端 entities 分類 type 12 = npcs），
   移除/取代舊 magic 數字登記；先確認飄血數字渲染不靠 catalog 2781，
   若靠它，數字圖集要另留一份，不要被 NPC 圖蓋掉。
3. 進基本素材包增量（不要塞 APK、不要進地圖包），驗收：亞丁
   33978,32923 看到艾德連站立動畫（divine 25 幀循環）+ 影子，
   可點選對話。

## 對話 1000 金幣空白（後端問題，非素材/前端）

`telephantasm` 首頁無參數；點「前往夢幻之島」後第二頁
`phantasmisle` 有 `<var src="#0">金幣`。後端
`L1TeleporterInstance.onFinalAction("teleportURL")` 的 price switch
沒有 case 50045，走 default `price = {""}`，所以顯示空白；
`Teleporter.xml` 實際 Price=1000。後端補 case 50045 → `{"1000"}`
即可，前端 var 替換本身正常。本目錄不含後端修改。
