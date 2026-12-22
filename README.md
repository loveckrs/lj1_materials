# lj1_materials（私人素材倉庫）

只放「已抽取、前端會用」的素材，不放原檔。

## 放什麼
- `363/`：363 抽取素材，分類見 `363/README.md`
  - `363/map/`：地圖包素材（目前未抽取）
  - `363/basic/effects/`：特效 SPR＋list.spr 定義
  - `363/basic/icons/`：技能圖示 tbt
  - `363/basic/sound/skill/`、`363/basic/sound/equip/`：技能音效／穿脫裝音效
  - `363/basic/sprites/`、`363/basic/ui-dialog/`：精靈圖、對話框/HUD/UI（目前未抽取）
  - 素材檔案與 `loveckrs/Godot_lj1` 分支 `lj1_tcp_pet` 的 `lj1_web/android-tcp/363-materials/`（`4512ef42`）相同，本倉庫已重新分類，之後以本倉庫為準、該處只留指標。
- 之後 182 抽取素材放 `182/`，同樣只放抽取後檔案。

## 不放什麼
- 363 原檔（`363-clean.rar` 約 2.7 GB）、182 客戶端原檔、原始 pak：超過 GitHub 單檔 100 MB 上限，不進 git；另外雲端備份，雜湊記在這裡核對。
- 基本素材包／地圖包出包產物（GB 量級）：放後端 `update/`，不進 git。

## 核對
- `363/manifest.json`：逐 gfx 檔案與大小、音效編號。
- `SHA256SUMS.txt`：本倉庫逐檔 SHA256（不含 .git 與本檔本身）。
