# 城主頭上銀白皇冠（182 原版圖資）

原版圖資已抽出：182 PC 客戶端 `Sprite.pak` 內的 **`crown.raw`**（Sprite.idx 索引名 `crown.raw`，4608 bytes），不是 Text.pak，也不是 GFX 1482/462。

格式：**12 幀、每幀 16×12、RGB555 小端、0=透明**（16×12×2×12=4608）。銀白/米白旋轉皇冠，正面三叉 ↔ 側面窄形循環，實機 2026-12-26 已確認就是這個。

- `crown.raw`：原版原始檔（4608 bytes）。
- `crown-original-atlas.png`：12 幀透明底圖集，192×12，每幀 16×12 依原順序橫排。前端直接用這張切幀，不要再用實機擷取圖（會糊）。
- `crown-original.gif`：8 倍放大循環預覽（深色底），核對旋轉用。
- `crown-original-preview.png`：12 幀 6 倍放大逐幀對照（深色底）。
- `crown-head.gif` / `crown-head-zoom.png` / `crown-frames.png` / `crown-move.png`：舊實機擷取證據，僅供對照位置，**不要拿來當素材**。

前端用法：整數倍放大、nearest 鄰近取樣關平滑，掛角色頭上跟著移動；原幀本體約 9×9px（幀框 16×12，內容 y=2..10）。

後端封包：`S_CastleMaster` 舊 opcode 71、協定 v2 新編號 106，格式 `[106][castle_id:1byte][obj_id:4byte]`，登入/被看見/佔領失去時送，`castle_id=0` 移除皇冠。只對王族/公主盟主且持有城堡者送。
