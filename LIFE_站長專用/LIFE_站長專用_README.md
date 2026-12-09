
#站長同步專用_勿刪除_勿更改!!

# 雅寶生活智慧網 (life.ahpal.com)

雅寶生活智慧網獨立專案，聚焦：
- 模組一：臥室與廚房收納整理
- 模組二：居家清潔
- 模組三：盆栽綠化

沒問題，幫你把 `C:\Users\User\ahpal-life` 專案目錄下的所有資料夾、檔案、大小與最後修改時間完整列出來（排除 `.git` 內部物件，讓版面乾淨好讀）。

### 請在 PowerShell 7.7.0 執行這段指令

```powershell
$lifeDir = "C:\Users\User\ahpal-life"
Set-Location -LiteralPath $lifeDir

Write-Host "=== 專案根目錄：$lifeDir ===" -ForegroundColor Cyan

Write-Host "`n--- [所有子資料夾] ---" -ForegroundColor Yellow
Get-ChildItem -LiteralPath $lifeDir -Directory -Recurse -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch '\\\.git(\\|$)' } |
    Sort-Object FullName |
    Select-Object @{Name="相對路徑";Expression={$_.FullName.Substring($lifeDir.Length).TrimStart('\')}}, LastWriteTime

Write-Host "`n--- [所有檔案] ---" -ForegroundColor Green
Get-ChildItem -LiteralPath $lifeDir -File -Recurse -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch '\\\.git(\\|$)' } |
    Sort-Object FullName |
    Select-Object @{Name="相對路徑";Expression={$_.FullName.Substring($lifeDir.Length).TrimStart('\')}}, @{Name="大小(Bytes)";Expression={$_.Length}}, LastWriteTime

```

如果你想順便連純完整路徑清單也一起印出來，直接加這行即可：

```powershell
Get-ChildItem -LiteralPath "C:\Users\User\ahpal-life" -Recurse -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch '\\\.git(\\|$)' } |
    Sort-Object FullName |
    ForEach-Object { $_.FullName }

```

執行完把輸出貼上來，我們就能立刻核對目前 9 篇指南與各子目錄是否都完整到位。


目前 `html_builder.py` 的改造已經寫入並生效了：`build_curated_100`、`hub_entries` 的 `life.ahpal.com`、首頁精選副標連結，以及 `life_wisdom.json` 隨機抽取來源都已就緒。

### 接下來建議順手做的驗證與上線步驟

1. **跑一次 `ahpal-static` 的建置腳本，驗收 `index.html` 產出**
* 確認首頁 `⭐ 站長精選` 副標有 `生活智慧網` 連結，且 `#article-list`（`data-curated-list`）裡有 100 筆條目（含五大／六大入口、圖書館至少 5 篇，以及生活智慧網與站內隨機文章）。




2. **用 `git-manager.ps1` 把 `ahpal-static` 推上 GitHub**
* 觸發 Cloudflare Pages 自動建置，讓 `[https://www.ahpal.com/](https://www.ahpal.com/)` 首頁更新生效。



### 可直接執行的檢查與建置指令（PowerShell 7.7.0）

先跑一次 `create_default_index()` 並檢查 `index.html` 裡是否已包含 `life.ahpal.com` 與 `life_wisdom.json` 條目：

```powershell
Set-Location -LiteralPath "C:\Users\User\ahpal-static"
python -X utf8 -c 'from src.html_builder import create_default_index; create_default_index()'

$idx = Get-Content -LiteralPath "C:\Users\User\ahpal-static\index.html" -Raw -Encoding UTF8
$curatedMatches = [regex]::Matches($idx, '<li><span class="category">站長精選</span>')
$lifeMatches = [regex]::Matches($idx, 'https://life\.ahpal\.com')
Write-Host "站長精選條目數：$($curatedMatches.Count)" -ForegroundColor Cyan
Write-Host "包含 life.ahpal.com 連結數：$($lifeMatches.Count)" -ForegroundColor Green

```

如果你想順便把 `ahpal-static`、`ahpal-life`、`system-tools` 一起整理推送，直接跑 `.\git-manager.ps1 -QuickStatus` 就能看到目前各倉庫狀態。現在要先跑這段驗收建置，還是直接走 `git-manager.ps1` 推送？