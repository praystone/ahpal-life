$LifeRoot = "C:\Users\User\ahpal-life"
$VidDir   = Join-Path $LifeRoot "LIFE_站長專用\life-video_prompts"
$ProdDir  = Join-Path $VidDir "生產線專用批次"
$IndexMd  = Join-Path $VidDir "00-life-index.md"

function Get-LifePacks {
    $fromProd = @(Get-ChildItem -LiteralPath $ProdDir -Directory -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -like "life-*" } |
        Sort-Object Name |
        ForEach-Object {
            $slug = $_.Name
            $pack = Join-Path $_.FullName "$slug-video-pack.md"
            $dola = Join-Path $_.FullName "$slug-dola-12s.txt"
            if (Test-Path -LiteralPath $pack) {
                [PSCustomObject]@{ Slug = $slug; Pack = $pack; Dola = $dola }
            }
        })
    if ($fromProd.Count -gt 0) { return $fromProd }

    return @(Get-ChildItem -LiteralPath $VidDir -Filter "life-*-video-pack.md" -ErrorAction SilentlyContinue |
        Sort-Object Name |
        ForEach-Object {
            $slug = $_.BaseName -replace "-video-pack$", ""
            [PSCustomObject]@{
                Slug = $slug
                Pack = $_.FullName
                Dola = Join-Path $VidDir "prompts\$slug-dola-12s.txt"
            }
        })
}

function Get-YtSection {
    param([string]$PackPath)
    $rawPack = Get-Content -LiteralPath $PackPath -Raw -Encoding UTF8
    $marker = "## 3. YouTube Shorts 發布文案與導流模板"
    if ($rawPack -match [regex]::Escape($marker)) {
        $idx = $rawPack.IndexOf($marker)
        return $rawPack.Substring($idx).Trim()
    }
    return $rawPack.Trim()
}

function Select-LifePack {
    param(
        [array]$Packs,
        [string]$PromptTitle
    )
    Write-Host "`n$PromptTitle" -ForegroundColor Cyan
    for ($i = 0; $i -lt $Packs.Count; $i++) {
        Write-Host ("  [{0}] {1}" -f ($i + 1), $Packs[$i].Slug)
    }
    Write-Host ("  （可直接輸入編號 1..{0}，或輸入代號如 life-01、life-03，Enter 取消）" -f $Packs.Count) -ForegroundColor DarkGray
    $pick = (Read-Host "請輸入編號或篇目代號").Trim()

    if ($pick -match '^\d+$') {
        $num = [int]$pick
        if ($num -ge 1 -and $num -le $Packs.Count) {
            return $Packs[$num - 1]
        }
    } elseif (-not [string]::IsNullOrWhiteSpace($pick)) {
        return ($Packs | Where-Object { $_.Slug -ieq $pick } | Select-Object -First 1)
    }
    return $null
}

while ($true) {
    $packs = Get-LifePacks
    $totalCount = $packs.Count

    Clear-Host
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "  🎬 AHPAL LIFE 12秒 Dola Shorts 生產選單" -ForegroundColor Yellow
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host "  [1] 列出所有 $totalCount 篇 12 秒 Dola 提示詞檔案"
    Write-Host "  [2] 複製第 X 支（如 life-01、life-03...）Dola 提示詞到剪貼簿" -ForegroundColor Yellow
    Write-Host "  [3] 一次印出全部 $totalCount 篇 Dola 提示詞"
    Write-Host "  [4] 開啟 life-video_prompts 資料夾"
    Write-Host "  [5] 查看 00-life-index.md 總表"
    Write-Host "  [6] 一次印出全部 $totalCount 篇 YouTube 提示詞（文案／說明／留言）" -ForegroundColor Green
    Write-Host "  [7] 複製第 X 支（如 life-01、life-03...）YouTube 提示詞到剪貼簿" -ForegroundColor Green
    Write-Host "  [0] 離開"
    Write-Host "============================================================" -ForegroundColor Cyan

    $choice = Read-Host "請輸入選項"
    switch ($choice) {
        "1" {
            $packs | Select-Object Slug, Dola | Format-Table -AutoSize
            Pause
        }
        "2" {
            $targetPack = Select-LifePack -Packs $packs -PromptTitle "--- 請選擇要複製 Dola 12秒提示詞的篇目 ---"
            if ($targetPack -and (Test-Path -LiteralPath $targetPack.Dola)) {
                $dolaText = Get-Content -LiteralPath $targetPack.Dola -Raw -Encoding UTF8
                $dolaText | Set-Clipboard
                Write-Host "`n[OK] 已複製 $($targetPack.Slug) 的 Dola 12秒提示詞到剪貼簿！" -ForegroundColor Green
                Write-Host $dolaText
            } else {
                Write-Host "[!] 未選取或找不到對應的 Dola 提示詞檔案" -ForegroundColor Red
            }
            Pause
        }
        "3" {
            foreach ($p in $packs) {
                if (Test-Path -LiteralPath $p.Dola) {
                    Write-Host "`n==================== $($p.Slug) Dola 12s =====================" -ForegroundColor Magenta
                    Get-Content -LiteralPath $p.Dola -Raw -Encoding UTF8
                }
            }
            Pause
        }
        "4" {
            Start-Process explorer.exe -ArgumentList $VidDir
        }
        "5" {
            if (Test-Path -LiteralPath $IndexMd) {
                Get-Content -LiteralPath $IndexMd -Raw -Encoding UTF8
            } else {
                Write-Host "[!] 找不到 $IndexMd" -ForegroundColor Red
            }
            Pause
        }
        "6" {
            $allYtBuf = New-Object System.Text.StringBuilder
            foreach ($p in $packs) {
                $sec3 = Get-YtSection -PackPath $p.Pack
                $header = "==================== $($p.Slug) YouTube 發布提示詞 ===================="
                Write-Host "`n$header" -ForegroundColor Green
                Write-Host $sec3
                [void]$allYtBuf.AppendLine($header)
                [void]$allYtBuf.AppendLine($sec3)
                [void]$allYtBuf.AppendLine("")
            }
            $allYtBuf.ToString() | Set-Clipboard
            Write-Host "`n[OK] 已一次印出全部 $totalCount 篇 YouTube 提示詞，並同步複製到剪貼簿！" -ForegroundColor Cyan
            Pause
        }
        "7" {
            $targetPack = Select-LifePack -Packs $packs -PromptTitle "--- 請選擇要複製 YouTube 提示詞的篇目 ---"
            if ($targetPack -and (Test-Path -LiteralPath $targetPack.Pack)) {
                $ytText = Get-YtSection -PackPath $targetPack.Pack
                $ytText | Set-Clipboard
                Write-Host "`n[OK] 已複製 $($targetPack.Slug) 的 YouTube 提示詞到剪貼簿！" -ForegroundColor Green
                Write-Host $ytText
            } else {
                Write-Host "[!] 未選取或找不到對應篇目" -ForegroundColor Red
            }
            Pause
        }
        "0" { return }
    }
}