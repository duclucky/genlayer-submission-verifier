param(
    [string]$OutputPath = ""
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$media = Join-Path $root "media"
$slidesDir = Join-Path $media "generated_slides"
if (-not $OutputPath) {
    $OutputPath = Join-Path $media "originalayer_demo.mp4"
}

$ffmpegCandidates = @(
    (Join-Path $env:LOCALAPPDATA "Microsoft\WinGet\Links\ffmpeg.exe"),
    (Join-Path $env:USERPROFILE "scoop\apps\ffmpeg\current\bin\ffmpeg.exe"),
    "C:\ffmpeg\bin\ffmpeg.exe",
    "C:\ProgramData\chocolatey\bin\ffmpeg.exe"
)
$ffmpeg = $ffmpegCandidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $ffmpeg) {
    $command = Get-Command ffmpeg -ErrorAction SilentlyContinue
    if ($command) { $ffmpeg = $command.Source }
}
if (-not $ffmpeg) {
    throw "ffmpeg.exe was not found. No dependency will be installed by this script."
}

New-Item -ItemType Directory -Force -Path $media, $slidesDir | Out-Null
Add-Type -AssemblyName System.Drawing

$colors = @{
    Background = [System.Drawing.Color]::FromArgb(7, 17, 15)
    Panel = [System.Drawing.Color]::FromArgb(14, 30, 25)
    Line = [System.Drawing.Color]::FromArgb(42, 68, 58)
    Text = [System.Drawing.Color]::FromArgb(241, 251, 246)
    Muted = [System.Drawing.Color]::FromArgb(156, 177, 168)
    Accent = [System.Drawing.Color]::FromArgb(143, 255, 193)
    Warning = [System.Drawing.Color]::FromArgb(255, 228, 131)
    Danger = [System.Drawing.Color]::FromArgb(255, 154, 165)
}

function New-Font([float]$Size, [System.Drawing.FontStyle]$Style = [System.Drawing.FontStyle]::Regular) {
    return New-Object System.Drawing.Font("Segoe UI", $Size, $Style, [System.Drawing.GraphicsUnit]::Pixel)
}

function Draw-TextBlock($Graphics, [string]$Text, $Font, $Brush, [float]$X, [float]$Y, [float]$Width, [float]$Height) {
    $format = New-Object System.Drawing.StringFormat
    $format.Trimming = [System.Drawing.StringTrimming]::Word
    $format.FormatFlags = [System.Drawing.StringFormatFlags]::LineLimit
    $Graphics.DrawString($Text, $Font, $Brush, (New-Object System.Drawing.RectangleF($X, $Y, $Width, $Height)), $format)
    $format.Dispose()
}

function Draw-Slide($Slide, [string]$Path) {
    $bitmap = New-Object System.Drawing.Bitmap(1920, 1080)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    $graphics.Clear($colors.Background)

    $backgroundBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(35, 40, 112, 82))
    $graphics.FillEllipse($backgroundBrush, 1350, -240, 760, 760)
    $backgroundBrush.Dispose()

    $textBrush = New-Object System.Drawing.SolidBrush($colors.Text)
    $mutedBrush = New-Object System.Drawing.SolidBrush($colors.Muted)
    $accentBrush = New-Object System.Drawing.SolidBrush($colors.Accent)
    $panelBrush = New-Object System.Drawing.SolidBrush($colors.Panel)
    $linePen = New-Object System.Drawing.Pen($colors.Line, 2)
    $dangerBrush = New-Object System.Drawing.SolidBrush($colors.Danger)
    $warningBrush = New-Object System.Drawing.SolidBrush($colors.Warning)

    $brandFont = New-Font 28 ([System.Drawing.FontStyle]::Bold)
    $kickerFont = New-Font 24 ([System.Drawing.FontStyle]::Bold)
    $titleFont = New-Font 74 ([System.Drawing.FontStyle]::Bold)
    $bodyFont = New-Font 34
    $cardLabelFont = New-Font 21 ([System.Drawing.FontStyle]::Bold)
    $cardValueFont = New-Font 31 ([System.Drawing.FontStyle]::Bold)
    $footerFont = New-Font 20

    $graphics.FillRectangle($accentBrush, 92, 68, 44, 44)
    $graphics.DrawString("O", $cardLabelFont, (New-Object System.Drawing.SolidBrush($colors.Background)), 103, 75)
    $graphics.DrawString("OriginaLayer", $brandFont, $textBrush, 154, 73)
    $graphics.DrawString($Slide.Section.ToUpperInvariant(), $footerFont, $mutedBrush, 1540, 79)
    $graphics.DrawLine($linePen, 92, 140, 1828, 140)

    $graphics.DrawString($Slide.Kicker.ToUpperInvariant(), $kickerFont, $accentBrush, 94, 208)
    Draw-TextBlock $graphics $Slide.Title $titleFont $textBrush 88 250 1660 225
    if ($Slide.Body) {
        Draw-TextBlock $graphics $Slide.Body $bodyFont $mutedBrush 94 495 1640 125
    }

    if ($Slide.Cards -and $Slide.Cards.Count -gt 0) {
        $count = $Slide.Cards.Count
        $gap = 20
        $available = 1736
        $cardWidth = [math]::Floor(($available - (($count - 1) * $gap)) / $count)
        $x = 92
        foreach ($card in $Slide.Cards) {
            $graphics.FillRectangle($panelBrush, $x, 665, $cardWidth, 214)
            $graphics.DrawRectangle($linePen, $x, 665, $cardWidth, 214)
            $graphics.DrawString($card.Label.ToUpperInvariant(), $cardLabelFont, $mutedBrush, $x + 24, 693)
            $valueBrush = $textBrush
            if ($card.Tone -eq "good") { $valueBrush = $accentBrush }
            elseif ($card.Tone -eq "warn") { $valueBrush = $warningBrush }
            elseif ($card.Tone -eq "bad") { $valueBrush = $dangerBrush }
            Draw-TextBlock $graphics $card.Value $cardValueFont $valueBrush ($x + 24) 740 ($cardWidth - 48) 110
            $x += $cardWidth + $gap
        }
    }

    if ($Slide.Verdict) {
        $verdictBrush = $accentBrush
        if ($Slide.VerdictTone -eq "bad") { $verdictBrush = $dangerBrush }
        elseif ($Slide.VerdictTone -eq "warn") { $verdictBrush = $warningBrush }
        $graphics.DrawString($Slide.Verdict.ToUpperInvariant(), $kickerFont, $verdictBrush, 94, 914)
    }

    $graphics.DrawLine($linePen, 92, 992, 1828, 992)
    $graphics.DrawString(("{0:00} / 07" -f $Slide.Number), $footerFont, $mutedBrush, 94, 1014)
    $graphics.DrawString($Slide.Time, $footerFont, $accentBrush, 1715, 1014)

    $bitmap.Save($Path, [System.Drawing.Imaging.ImageFormat]::Png)

    foreach ($resource in @($brandFont,$kickerFont,$titleFont,$bodyFont,$cardLabelFont,$cardValueFont,$footerFont,$textBrush,$mutedBrush,$accentBrush,$panelBrush,$linePen,$dangerBrush,$warningBrush,$graphics,$bitmap)) {
        if ($resource) { $resource.Dispose() }
    }
}

$slides = @(
    @{ Number=1; Duration=10; Time="0:00 - 0:10"; Section="Title"; Kicker="Submission readiness webapp"; Title="Build it. Review it. Submit it judge-ready."; Body="AI-powered submission verification for GenLayer builders."; Cards=@(); Verdict="" },
    @{ Number=2; Duration=15; Time="0:10 - 0:25"; Section="Problem"; Kicker="Strong code can still be a weak submission"; Title="Builders often do not know if a project is truly ready."; Body="Is it complete, original, GenLayer-native, and credible enough for Portal missions, grants, or hackathons?"; Cards=@(); Verdict="" },
    @{ Number=3; Duration=15; Time="0:25 - 0:40"; Section="Solution"; Kicker="One structured pre-flight review"; Title="Turn project details into actionable readiness signals."; Body="Four weighted scores, plus duplicate risk, a verdict, and a prioritized recommendation."; Cards=@(@{Label="Completeness";Value="30 points";Tone="good"},@{Label="GenLayer fit";Value="30 points";Tone="good"},@{Label="Originality";Value="25 points";Tone="good"},@{Label="Presentation";Value="15 points";Tone="good"}); Verdict="" },
    @{ Number=4; Duration=20; Time="0:40 - 1:00"; Section="Example 1"; Kicker="Generic bounty app"; Title="Familiar mechanics. Weak differentiation."; Body="A repository link alone does not prove originality or GenLayer necessity."; Cards=@(@{Label="Originality";Value="Low";Tone="bad"},@{Label="Duplicate risk";Value="High";Tone="bad"},@{Label="GenLayer fit";Value="Unclear";Tone="warn"},@{Label="Recommendation";Value="Define a niche and prove AI judgment.";Tone=""}); Verdict="Likely duplicate / too generic"; VerdictTone="bad" },
    @{ Number=5; Duration=25; Time="1:00 - 1:25"; Section="Example 2"; Kicker="Strong GenLayer-native verifier"; Title="Specific evidence. Clear Intelligent Contract necessity."; Body="AI reasoning, web evidence, state transitions, docs, tests, and a focused builder problem."; Cards=@(@{Label="Completeness";Value="Higher";Tone="good"},@{Label="GenLayer fit";Value="Strong";Tone="good"},@{Label="Duplicate risk";Value="Low";Tone="good"},@{Label="Recommendation";Value="Verify links and Portal metadata.";Tone=""}); Verdict="Excellent submission / ready to submit"; VerdictTone="good" },
    @{ Number=6; Duration=20; Time="1:25 - 1:45"; Section="Why GenLayer"; Kicker="Subjective verification belongs here"; Title="Readiness is more than a deterministic checklist."; Body="It requires natural-language understanding, originality assessment, unstructured evidence review, and validator-mediated judgment that ordinary Solidity cannot perform meaningfully."; Cards=@(); Verdict="Intelligent Contract logic underneath"; VerdictTone="good" },
    @{ Number=7; Duration=15; Time="1:45 - 2:00"; Section="Closing"; Kicker="Improve before you submit"; Title="Fewer surprises. Stronger submissions."; Body="OriginaLayer helps builders prepare for GenLayer Portal missions, grants, and hackathons."; Cards=@(); Verdict="Build it. Review it. Submit it judge-ready."; VerdictTone="good" }
)

$concatLines = New-Object System.Collections.Generic.List[string]
foreach ($slide in $slides) {
    $slidePath = Join-Path $slidesDir ("slide_{0:00}.png" -f $slide.Number)
    Draw-Slide $slide $slidePath
    $ffmpegPath = $slidePath.Replace("\", "/").Replace("'", "'\''")
    $concatLines.Add("file '$ffmpegPath'")
    $concatLines.Add("duration $($slide.Duration)")
}
$lastPath = (Join-Path $slidesDir "slide_07.png").Replace("\", "/").Replace("'", "'\''")
$concatLines.Add("file '$lastPath'")
$concatPath = Join-Path $slidesDir "slides.concat.txt"
[System.IO.File]::WriteAllLines($concatPath, $concatLines, (New-Object System.Text.UTF8Encoding($false)))

& $ffmpeg -y -f concat -safe 0 -i $concatPath -vf "fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -movflags +faststart -t 120 $OutputPath
if ($LASTEXITCODE -ne 0) { throw "ffmpeg failed with exit code $LASTEXITCODE" }

$output = Get-Item -LiteralPath $OutputPath
Write-Output ("Created {0} ({1} bytes)" -f $output.FullName, $output.Length)
