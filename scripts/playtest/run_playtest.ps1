<#
.SYNOPSIS
  Record a Roblox Studio playtest of a built place and capture review frames.

.DESCRIPTION
  Runs the Studio smoke-test harness against a .rbxlx/.rbxl, records the Studio window
  with ffmpeg (gdigrab), extracts still frames, and writes manifest.json for
  review_captures.py.

  Windows only: Roblox Studio has no Linux build, and ffmpeg's gdigrab is Windows-only.

  Recording runs for the full -Minutes length. Make -Minutes cover the playtest; the
  capture is not trimmed when the harness exits early.

.PARAMETER PlacePath
  Path to the built place file (rojo build output).

.PARAMETER OutDir
  Output directory. Defaults to state/playtests/<UTC timestamp>.

.PARAMETER Minutes
  Recording length in minutes. Default 3.

.PARAMETER Fps
  Capture frame rate. Default 30.

.PARAMETER FrameSeconds
  Extract one still frame every N seconds. Default 5.

.PARAMETER StudioPath
  RobloxStudioBeta.exe. Defaults to ROBLOX_STUDIO_PATH, then the newest install under
  %LOCALAPPDATA%\Roblox\Versions.

.PARAMETER FfmpegPath
  ffmpeg.exe. Defaults to FFMPEG_PATH, then PATH.

.PARAMETER WindowTitle
  Capture only the window whose title matches this substring (gdigrab title=).
  Default captures the whole desktop, which is the reliable option.

.PARAMETER Interactive
  Open the place in Studio and leave it open so the operator can press Play; no harness
  is run and no PASS/FAIL is produced.

.EXAMPLE
  .\run_playtest.ps1 -PlacePath ..\build\hidden-gems.rbxlx -Minutes 4

.EXAMPLE
  .\run_playtest.ps1 -PlacePath ..\build\hidden-gems.rbxlx -WhatIf

.NOTES
  Exit codes: 0 harness PASS and recording written, 1 harness FAIL, 2 missing
  prerequisite, 3 recording kept but no automated verdict, 4 recording missing.
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [Parameter(Mandatory = $true)]
    [string]$PlacePath,

    [string]$OutDir,

    [ValidateRange(1, 120)]
    [int]$Minutes = 3,

    [ValidateRange(5, 120)]
    [int]$Fps = 30,

    [ValidateRange(1, 120)]
    [int]$FrameSeconds = 5,

    [string]$StudioPath,

    [string]$FfmpegPath,

    [string]$WindowTitle,

    [switch]$Interactive
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$script:ExitPrereq = 2
$script:ExitNoVerdict = 3
$script:ExitNoRecording = 4

function Write-Step([string]$Message) {
    Write-Host "[playtest] $Message"
}

function Stop-WithError([int]$Code, [string]$Message, [string]$Hint) {
    Write-Host "[playtest] ERROR: $Message" -ForegroundColor Red
    if ($Hint) { Write-Host "[playtest] $Hint" -ForegroundColor Yellow }
    exit $Code
}

function Quote-Arg([string]$Value) {
    if ($Value -match '\s') { return '"' + $Value + '"' }
    return $Value
}

function Resolve-Studio([string]$Explicit) {
    if ($Explicit) {
        if (-not (Test-Path -LiteralPath $Explicit)) {
            Stop-WithError $script:ExitPrereq "Studio not found at $Explicit" 'Pass -StudioPath or set ROBLOX_STUDIO_PATH.'
        }
        return (Resolve-Path -LiteralPath $Explicit).Path
    }
    if ($env:ROBLOX_STUDIO_PATH -and (Test-Path -LiteralPath $env:ROBLOX_STUDIO_PATH)) {
        return (Resolve-Path -LiteralPath $env:ROBLOX_STUDIO_PATH).Path
    }
    $versions = Join-Path $env:LOCALAPPDATA 'Roblox\Versions'
    if (Test-Path -LiteralPath $versions) {
        $candidate = Get-ChildItem -LiteralPath $versions -Filter 'RobloxStudioBeta.exe' -Recurse -Depth 2 -ErrorAction SilentlyContinue |
            Sort-Object -Property LastWriteTime -Descending |
            Select-Object -First 1
        if ($candidate) { return $candidate.FullName }
    }
    Stop-WithError $script:ExitPrereq 'Roblox Studio was not found.' 'Install Studio, or pass -StudioPath / set ROBLOX_STUDIO_PATH.'
}

function Resolve-Ffmpeg([string]$Explicit) {
    if ($Explicit) {
        if (-not (Test-Path -LiteralPath $Explicit)) {
            Stop-WithError $script:ExitPrereq "ffmpeg not found at $Explicit" 'Pass -FfmpegPath or set FFMPEG_PATH.'
        }
        return (Resolve-Path -LiteralPath $Explicit).Path
    }
    if ($env:FFMPEG_PATH -and (Test-Path -LiteralPath $env:FFMPEG_PATH)) {
        return (Resolve-Path -LiteralPath $env:FFMPEG_PATH).Path
    }
    $onPath = Get-Command 'ffmpeg' -ErrorAction SilentlyContinue
    if ($onPath) { return $onPath.Source }
    Stop-WithError $script:ExitPrereq 'ffmpeg was not found.' 'Install it (winget install Gyan.FFmpeg) or pass -FfmpegPath / set FFMPEG_PATH.'
}

if (-not (Test-Path -LiteralPath $PlacePath)) {
    Stop-WithError $script:ExitPrereq "Place file not found: $PlacePath" 'Build it first (rojo build -o build/<name>.rbxlx).'
}
$place = (Resolve-Path -LiteralPath $PlacePath).Path
if ($place -notmatch '\.(rbxlx|rbxl)$') {
    Stop-WithError $script:ExitPrereq "Not a place file: $place" 'Expected a .rbxlx or .rbxl built by rojo build.'
}

$studio = Resolve-Studio $StudioPath
$ffmpeg = Resolve-Ffmpeg $FfmpegPath
$runInRoblox = Get-Command 'run-in-roblox' -ErrorAction SilentlyContinue

$scriptPath = Join-Path $PSScriptRoot 'StudioSmokeTest.server.luau'
if (-not (Test-Path -LiteralPath $scriptPath)) {
    Stop-WithError $script:ExitPrereq "Smoke-test harness missing: $scriptPath" 'The script must live next to run_playtest.ps1.'
}

if (-not $OutDir) {
    $stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
    $OutDir = Join-Path (Split-Path -Parent $PSScriptRoot) "state\playtests\$stamp"
}
$outFull = [System.IO.Path]::GetFullPath($OutDir)
$framesDir = Join-Path $outFull 'frames'
$videoPath = Join-Path $outFull 'playtest.mp4'
$manifestPath = Join-Path $outFull 'manifest.json'
$stdoutLog = Join-Path $outFull 'harness.stdout.log'
$stderrLog = Join-Path $outFull 'harness.stderr.log'
$ffmpegLog = Join-Path $outFull 'ffmpeg.log'

$seconds = $Minutes * 60
$placeHash = (Get-FileHash -LiteralPath $place -Algorithm SHA256).Hash.ToLowerInvariant()
$placeBytes = (Get-Item -LiteralPath $place).Length

$harnessKind = 'studio-open'
if ($Interactive) { $harnessKind = 'interactive' }
elseif ($runInRoblox) { $harnessKind = 'run-in-roblox' }

$isWhatIf = $false
$whatIfVariable = Get-Variable -Name WhatIfPreference -ErrorAction SilentlyContinue
if ($null -ne $whatIfVariable) { $isWhatIf = [bool]$whatIfVariable.Value }

if ($isWhatIf) {
    Write-Step 'WhatIf: nothing will be started. Plan:'
    Write-Host "  place      $place"
    Write-Host "  sha256     $placeHash ($placeBytes bytes)"
    Write-Host "  studio     $studio"
    Write-Host "  ffmpeg     $ffmpeg"
    if ($runInRoblox) { Write-Host "  harness    $($runInRoblox.Source)" } else { Write-Host '  harness    run-in-roblox not installed; Studio will open without the scripted harness' }
    Write-Host "  out        $outFull"
    Write-Host "  recording  ${seconds}s at ${Fps}fps, one frame every ${FrameSeconds}s"
    Write-Host "  flow       $harnessKind"
    exit 0
}

New-Item -ItemType Directory -Force -Path $outFull, $framesDir | Out-Null
$startedUtc = (Get-Date).ToUniversalTime().ToString('o')

$captureSource = 'desktop'
if ($WindowTitle) { $captureSource = "title=$WindowTitle" }
Write-Step "Recording $captureSource for $seconds s at $Fps fps"

$ffmpegArgs = @(
    '-y',
    '-loglevel', 'warning',
    '-f', 'gdigrab',
    '-framerate', "$Fps",
    '-i', $captureSource,
    '-t', "$seconds",
    '-c:v', 'libx264',
    '-preset', 'ultrafast',
    '-pix_fmt', 'yuv420p',
    $videoPath
)
$ffmpegArgLine = ($ffmpegArgs | ForEach-Object { Quote-Arg $_ }) -join ' '
$recording = Start-Process -FilePath $ffmpeg -ArgumentList $ffmpegArgLine -PassThru -NoNewWindow -RedirectStandardError $ffmpegLog

$harnessResult = 'not-run'
$harnessExit = $null

try {
    if ($harnessKind -eq 'run-in-roblox') {
        Write-Step "Running harness through $($runInRoblox.Source)"
        $harnessArgs = @('--place', $place, '--script', $scriptPath)
        $harnessArgLine = ($harnessArgs | ForEach-Object { Quote-Arg $_ }) -join ' '
        $harness = Start-Process -FilePath $runInRoblox.Source -ArgumentList $harnessArgLine -PassThru -NoNewWindow `
            -RedirectStandardOutput $stdoutLog -RedirectStandardError $stderrLog
        $harnessTimeout = [Math]::Max($seconds, 120) + 120
        if (-not $harness.WaitForExit($harnessTimeout * 1000)) {
            Write-Step "Harness did not finish in $harnessTimeout s; stopping it"
            try { $harness.Kill() } catch { }
        } else {
            $harnessExit = $harness.ExitCode
        }
    }
    elseif ($harnessKind -eq 'interactive') {
        Write-Step 'Opening Studio for a manual playtest (press Play). Recording continues in the background.'
        Start-Process -FilePath $studio -ArgumentList (Quote-Arg $place) | Out-Null
        Set-Content -LiteralPath $stdoutLog -Value 'interactive session: no harness output' -Encoding utf8
    }
    else {
        Write-Step 'run-in-roblox is not installed: opening Studio without the scripted harness.'
        Write-Step 'Install it for an automated verdict: https://github.com/rojo-rbx/run-in-roblox/releases'
        Start-Process -FilePath $studio -ArgumentList (Quote-Arg $place) | Out-Null
        Set-Content -LiteralPath $stdoutLog -Value 'no harness: run-in-roblox not installed' -Encoding utf8
    }

    if (-not $recording.WaitForExit(($seconds + 120) * 1000)) {
        Write-Step 'ffmpeg is still running past its duration; stopping it'
        try { $recording.Kill() } catch { }
    }
}
finally {
    if (-not $recording.HasExited) {
        try { $recording.Kill() } catch { }
    }
}

foreach ($log in @($stdoutLog, $stderrLog)) {
    if (-not (Test-Path -LiteralPath $log)) { New-Item -ItemType File -Force -Path $log | Out-Null }
}

$logText = ''
foreach ($log in @($stdoutLog, $stderrLog)) {
    $logText += (Get-Content -LiteralPath $log -Raw -ErrorAction SilentlyContinue) + "`n"
}
if ($logText -match 'LEAD_SMOKE_RESULT:\s*(PASS|FAIL)') {
    $harnessResult = $Matches[1]
}
elseif ($harnessKind -eq 'run-in-roblox' -and $null -eq $harnessExit) {
    $harnessResult = 'timeout'
}

Write-Step "Harness result: $harnessResult"

if (-not (Test-Path -LiteralPath $videoPath)) {
    Stop-WithError $script:ExitNoRecording 'ffmpeg produced no video.' "Check $ffmpegLog (is another app using the desktop capture?)."
}
$videoSize = (Get-Item -LiteralPath $videoPath).Length
if ($videoSize -le 0) {
    Stop-WithError $script:ExitNoRecording 'The recorded video is empty.' "Check $ffmpegLog."
}

Write-Step "Extracting a frame every ${FrameSeconds}s"
$framePattern = Join-Path $framesDir 'frame_%03d.png'
$frameArgs = @('-y', '-loglevel', 'warning', '-i', $videoPath, '-vf', "fps=1/$FrameSeconds", $framePattern)
& $ffmpeg @frameArgs 2>> $ffmpegLog | Out-Null

$frames = @()
if (Test-Path -LiteralPath $framesDir) {
    $frames = @(Get-ChildItem -LiteralPath $framesDir -Filter 'frame_*.png' |
        Sort-Object -Property Name |
        ForEach-Object { $_.FullName })
}
if ($frames.Count -eq 0) {
    Stop-WithError $script:ExitNoRecording 'No frames were extracted.' "Check $ffmpegLog."
}

$endedUtc = (Get-Date).ToUniversalTime().ToString('o')
$excerpt = @(Get-Content -LiteralPath $stdoutLog -Tail 80 -ErrorAction SilentlyContinue)

$manifest = [ordered]@{
    schemaVersion  = 1
    place          = [ordered]@{ path = $place; sha256 = $placeHash; bytes = $placeBytes }
    harness        = [ordered]@{
        kind     = $harnessKind
        script   = $scriptPath
        result   = $harnessResult
        exitCode = $harnessExit
        note     = 'The verdict comes from the LEAD_SMOKE_RESULT line; run-in-roblox exits 0 even when checks fail.'
    }
    recording      = [ordered]@{
        video   = $videoPath
        bytes   = $videoSize
        source  = $captureSource
        fps     = $Fps
        seconds = $seconds
    }
    frames         = [ordered]@{
        everySeconds = $FrameSeconds
        count        = $frames.Count
        files        = $frames
    }
    times          = [ordered]@{ startedUtc = $startedUtc; endedUtc = $endedUtc }
    logs           = [ordered]@{
        stdout  = $stdoutLog
        stderr  = $stderrLog
        ffmpeg  = $ffmpegLog
        excerpt = $excerpt
    }
    studio         = [ordered]@{
        path    = $studio
        version = (Get-Item -LiteralPath $studio).VersionInfo.ProductVersion
    }
    machine        = [ordered]@{
        user     = $env:USERNAME
        os       = [System.Environment]::OSVersion.VersionString
        verified = $false
    }
}

$json = $manifest | ConvertTo-Json -Depth 6
[System.IO.File]::WriteAllText($manifestPath, $json, (New-Object System.Text.UTF8Encoding($false)))
Write-Step "Manifest: $manifestPath"
Write-Step "Frames:   $($frames.Count) in $framesDir"
Write-Step "Video:    $videoPath"

switch ($harnessResult) {
    'PASS' { exit 0 }
    'FAIL' { exit 1 }
    default {
        Write-Step 'No automated verdict: record the result with review_captures.py (human or vision review).'
        exit $script:ExitNoVerdict
    }
}
