# 任務C 素材抽取結果（2026-12-27，未上傳）

來源：`~/workspace/pc-client/extracted/lj1_182client/`（common.bin sha256
`d6d9d840fefaa2d254bf888be077bca0e40eaa93f82c4ed2d8de38d95891af17`，614451 bytes）
抽取器：`extract.py`（沙箱內執行，DES 表直接讀 common.bin）

## 重要更正：source.lmp 不在 Text.pak，在 Sprite.pak

- pak 物件建立 0x419870：Text（0x4a2304）走加密版 0x4193e0；
  Sprite（0x4a2308）/Tile（0x4a230c）走明文版 0x419240；
  source.lmp 載入點 0x438362 用的是 Sprite 物件的 clone（0x4a2310，0x4193c0），
  讀取 0x419740 因加密旗標 [obj+0x2c]=0 不解密，raw 切片。
- Text.pak 已完整 DES 解密驗證：Text.idx 25935 筆 ×28B（offset+name20+size），
  名稱全可印、大小寫不敏感排序、offset 連續至 pak 尾 16111260，**無 source.lmp**。
- DES 邏輯（之後解 Text 用）：ECB 逐 8B block 解密（0x413980 arg0 → 0x413da0，
  16 輪逆序 subkey），長度截到 8 的倍數（0x413e20: len & ~7，尾巴不解）；
  key 字串在 VA 0x48add8，init 0x413e30 把字串逐 byte XOR 折進 8B key buffer（上限 40 字）；
  IP/FP/PC1/PC2/S-box/P 表在 common.bin 0x486da0–0x487098（S2 第一列與教科書版不同，
  必須用 binary 內的表，手寫標準表解不乾淨）。
- Sprite.idx 明文 68198 筆，`Source.lmp` 在 Sprite.pak offset 410631075、size 152736。

## 檔案

| 檔案 | size | sha256 |
|---|---|---|
| shade.dat | 270845 | cb4f1aca4e5272c68830b106db1508292807233c199ca062ab53e3d2e709b52d |
| shade-640x420-clamp9.bin | 268800 | d07d3bee6bafc3e9b350e7e4a40da965873a55ab189bcd84727687dc4be24f2a |
| source.lmp | 152736 | 30cf051fe516a053ac494b8054e5a320bab1f3f3dd7b0010e0cf0c74aacce5aa |
| light-tables.json | 322196 | 6bf27768f52d1afa992f1f62328ac26e818a32e122edd7ead8724f753812b400 |

- shade.dat 與素材庫 `363/unused/data/shade.dat` **完全相同**（同 hash）；
  source.lmp 與素材庫 `363/basic/sprites/main/_other/source.lmp` **完全相同**（同 hash）。
  即 182 基本包可直接沿用素材庫既有兩檔，不必重傳；但 182 樹下目前沒有這兩檔
  （182/basic 只有 castle-master-crown）。
- shade.dat：客戶端只讀前 640×420=268800B（0x43af00），尾 2045B 不讀；
  值分布 0:19684 1:33310 2:34647 3:41925 4:58583 5:19596 6:16455 7:13489
  8:11349 9:14507 10:2044 11:774 12:337 13:2100，載入時 >9 夾到 9，
  clamp 後平均 3.804。`shade-640x420-clamp9.bin` 是夾制後版本。

## source.lmp 遮罩（檔頭 192B：16 offset + 16 組 (w,h) dword，載入 0x438383）

半徑成對共用同一遮罩，15 無遮罩（offset/dims 皆 0）：

| 半徑 | offset | w×h | 值域 | 中心值 | 非零像素 |
|---|---|---|---|---|---|
| 0,1 | 192 | 16×8 | 0–230 | 230 | 108 |
| 2,3 | 320 | 32×16 | 0–244 | 244 | 416 |
| 4,5 | 832 | 72×36 | 0–250 | 250 | 2035 |
| 6,7 | 3424 | 144×72 | 0–254 | 254 | 8074 |
| 8,9 | 13792 | 200×100 | 0–255 | 255 | 15566 |
| 10,11 | 33792 | 240×120 | 0–255 | 255 | 22394 |
| 12,13 | 62592 | 288×144 | 0–255 | 255 | 32232 |
| 14 | 104064 | 312×156 | 0–255 | 255 | 38250 |
| 15 | 0 | 0×0 | — | — | 0 |

104064+312×156=152736=檔尾，無尾巴。更正先前規格「遮罩值 0..252」：實際中心值
依半徑 230/244/250/254/255。

## cap 表（common.bin .data，VA=檔案 offset+0x400000）

室外 0x490d88、室內 0x490f88，各 16 列（ambient 0–15）×32（lightbuf>>3），
完整數值在 light-tables.json `cap_outdoor_0x490d88` / `cap_indoor_0x490f88`。
室內 ambient=3 列：[10,11,13,14,16,17,19,20,22,23,25,26,28,29,30,31,31×16]。
選表 0x4555a0：ambient 夾 ≤15，選中列複製 32B 到快取 0x5b2ce0；
**快取只比 ambient、不比室內旗標**（同 ambient 切換室內/外不會重抄，疑似原版 quirk）。

## 通道表生成（0x4562d0）

第一階段（a,c ∈ 0..31，esi=a*64+2c 的 word 表群）：
- 乘法表 0x5c1d00（<<5 版 0x5c2500、<<10/11 版 0x5c2d00）：`floor(a*c/31)`
  （magic 0x84210843 除 31）。室外合成 0x455c70 直接用同公式表 0x5f6500 群：
  `channel' = floor(channel*cap/31)`，cap=31 跳過。
- screen 表 0x5f7d00 群：`max(a,c) + (31-max(a,c))*min(a,c)/31`（常數 31.0、1/31 在 0x47f648/0x47f640）。
- 平均表 0x5f4d00 群：`(a+c)/2`；加法表 0x5c3500 群：`min(31,a+c)`。
- alpha 表 0x5c4d00 起 32 層：`T[k][a][c] = floor(((31-k)*a + k*c)/31)`。

第二階段建室內 shade 通道表 0x5b2d00(B)/0x5b7d00(G)/0x5bcd00(R)，各 0x5000B
=10 shade ×32 channel ×32 cap word，合成索引 `((channel+shade*32)<<5)+cap`（0x455900）：
```
B: row = Btab[ C[0+i]  + shade*32 ]   # Btab=word表 0x490a44, C=word表 0x490cc4
G: row = Atab[ C[32+i] + shade*32 ]   # Atab=word表 0x4907c4
R: row = Btab[ C[64+i] + shade*32 ]
table[shade][channel=i][cap] = floor(row*cap/31)   # 複製乘法表第 row 列
```
完整 A/B/C word 表、effective row 與三通道 table 都在 light-tables.json
`channel_tables_0x4562d0` / `word_tables`。

**⚠ 異常待核**：照此模擬，shade=4、cap=31 時 channel 31 → B=22、G=21、R=7
（R 的 C[64..95] 是 0,0,1,1,…,7,7 重複兩次，effective row 上限 8），
與先前規格「shade ±1 階」及 PC 畫面紅色岩漿不符。模擬已逐指令對照 0x4562d0
第二階段與 0x455900 索引，但未實機逐像素驗證；前端套用前需先拿 PC 截圖
（室內已知像素）核對，或確認室內合成是否真的覆蓋 map4 全畫面。不要直接照
此表上線，也不要用 ±1 近似宣稱對齊。
