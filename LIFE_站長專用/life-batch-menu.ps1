$LifeRoot   = "C:\Users\User\ahpal-life"
$AdminDir   = Join-Path $LifeRoot "LIFE_站長專用"
$VidDir     = Join-Path $AdminDir "life-video_prompts"
$ProdDir    = Join-Path $VidDir "生產線專用批次"
$SpecScript = Join-Path $LifeRoot "scripts\apply_life_shorts_spec.py"
$SyncScript = Join-Path $LifeRoot "scripts\sync_life_packs.py"

while ($true) {
    Clear-Host
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "  🎬 AHPAL LIFE 本地批量與單篇生產選單（12s Shorts）" -ForegroundColor Yellow
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "  [1] 查看各篇產線狀態（是否已有 .mp4 成片）"
    Write-Host "  [2] 複製指定編號（如 life-02 / life-31 / life-61）Dola 提示詞"
    Write-Host "  [3] 開啟指定編號的專屬生產資料夾（方便放回 Dola .mp4）"
    Write-Host "  [4] 重新套用最新規範並同步到各篇專屬資料夾"
    Write-Host "  [5] 開啟 LIFE_站長專用 主資料夾"
    Write-Host "  [0] 離開"
    Write-Host "============================================================" -ForegroundColor Cyan

    $choice = Read-Host "請輸入選項"
    switch ($choice) {
        "1" {
            Get-ChildItem -LiteralPath $ProdDir -Directory | Where-Object { $_.Name -like "life-*" } | Sort-Object Name | ForEach-Object {
                $mp4s = @(Get-ChildItem -LiteralPath $_.FullName -Filter "*.mp4" -ErrorAction SilentlyContinue)
                $mp4Status = if ($mp4s.Count -gt 0) { "✅ $($mp4s[0].Name)" } else { "⏳ 待生成" }
                [PSCustomObject]@{
                    篇目     = $_.Name
                    成片狀態 = $mp4Status
                    檔案數   = @(Get-ChildItem -LiteralPath $_.FullName -File).Count
                }
            } | Format-Table -AutoSize
            Pause
        }
        "2" {
            $slug = (Read-Host "請輸入篇目代號（例如 life-02、life-31、life-61）").Trim()
            $pFile = Join-Path $ProdDir "$slug\$slug-dola-12s.txt"
            if (Test-Path -LiteralPath $pFile) {
                Get-Content -LiteralPath $pFile -Raw -Encoding UTF8 | Set-Clipboard
                Write-Host "[OK] 已複製 $slug 提示詞到剪貼簿，可直接貼上 Dola（一次到位）！" -ForegroundColor Green
            } else {
                Write-Host "[!] 找不到：$pFile" -ForegroundColor Red
            }
            Pause
        }
        "3" {
            $slug = (Read-Host "請輸入篇目代號（例如 life-02、life-31、life-61）").Trim()
            $targetDir = Join-Path $ProdDir $slug
            if (Test-Path -LiteralPath $targetDir) {
                Start-Process explorer.exe -ArgumentList $targetDir
            } else {
                Write-Host "[!] 找不到資料夾：$targetDir" -ForegroundColor Red
            }
            Pause
        }
        "4" {
            if (Test-Path -LiteralPath $SpecScript) { python -X utf8 $SpecScript }
            if (Test-Path -LiteralPath $SyncScript) { python -X utf8 $SyncScript }
            Pause
        }
        "5" {
            Start-Process explorer.exe -ArgumentList $AdminDir
        }
        "0" { return }
    }
}