# lj1_materials（私人素材倉庫）

只放「已抽取、前端會用」的素材，不放原檔。

## 放什麼
- `363/`：363 抽取素材（特效 spr、list.spr 定義、黑妖圖示 tbt、技能音效與穿脫裝 wav、equipsound 對照、manifest、交辦文件）
  - 內容與 `loveckrs/Godot_lj1` 分支 `lj1_tcp_pet` 的 `lj1_web/android-tcp/363-materials/`（`4512ef42`）相同，之後以本倉庫為準、該處只留指標。
- 之後 182 抽取素材放 `182/`，同樣只放抽取後檔案。

## 不放什麼
- 363 原檔（`363-clean.rar` 約 2.7 GB）、182 客戶端原檔、原始 pak：超過 GitHub 單檔 100 MB 上限，不進 git；另外雲端備份，雜湊記在這裡核對。
- 基本素材包／地圖包出包產物（GB 量級）：放後端 `update/`，不進 git。

## 核對
- `363/manifest.json`：逐 gfx 檔案與大小、音效編號。
- `SHA256SUMS.txt`：本倉庫逐檔 SHA256（不含 .git 與本檔本身）。
