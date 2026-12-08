#Requires -Version 5.1
<#
.SYNOPSIS
  Download and configure the GitHub Actions runner for the Hidden Gems Studio capture.

.DESCRIPTION
  This only configures the official GitHub runner. It does not start it, install Studio,
  sign in, or enable MCP. After it finishes, start run.cmd from the signed-in desktop
  session (not a Windows service) and keep that window open.

  Get the one-time registration token from:
  https://github.com/ArslanTheGreat/mini-me/settings/actions/runners/new (Windows x64)

  Do not paste the token into chat, a file, or a commit. config.cmd stores the runner's own
  credentials under the install directory; that is expected.

.PARAMETER Repo
  Repository URL the runner serves.

.PARAMETER Name
  Runner name shown in GitHub.

.PARAMETER InstallDir
  Where the runner is unpacked and configured.
#>
[CmdletBinding()]
param(
    [string]$Repo = "https://github.com/ArslanTheGreat/mini-me",
    [string]$Name = "hidden-gems-studio",
    [string]$InstallDir = (Join-Path $env:USERPROFILE "actions-runner-hidden-gems")
)

$ErrorActionPreference = "Stop"

$principal = New-Object Security.Principal.WindowsPrincipal(
    [Security.Principal.WindowsIdentity]::GetCurrent()
)
if ($principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    throw "Run this from a non-elevated PowerShell as the same user who is signed in to Studio. An elevated shell configures the runner under the wrong profile."
}
if (-not (Get-Command dotnet -ErrorAction SilentlyContinue)) {
    Write-Warning "The runner needs .NET 6+. If config.cmd fails, install the .NET Desktop Runtime and rerun."
}

Write-Host "This downloads GitHub's official Actions runner and configures it for:"
Write-Host "  $Repo"
Write-Host ""
Write-Host "Open this page and choose Windows x64 to get the one-time registration token:"
Write-Host "  $Repo/settings/actions/runners/new"
Write-Host "Do not paste the token into chat."
Write-Host ""

$secure = Read-Host "Registration token" -AsSecureString
$bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
$token = [Runtime.InteropServices.Marshal]::PtrToStringAuto($bstr)
[Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)

if ([string]::IsNullOrWhiteSpace($token)) {
    throw "No token supplied. Nothing was configured."
}

try {
    New-Item -ItemType Directory -Force $InstallDir | Out-Null

    $release = Invoke-RestMethod "https://api.github.com/repos/actions/runner/releases/latest"
    $asset = $release.assets |
        Where-Object { $_.name -like "actions-runner-win-x64-*.zip" } |
        Select-Object -First 1
    if (-not $asset) {
        throw "No Windows x64 runner asset was found in the latest Actions runner release."
    }

    $zip = Join-Path $env:TEMP $asset.name
    Write-Host "Downloading $($asset.name)..."
    Invoke-WebRequest $asset.browser_download_url -OutFile $zip

    $expected = "$($asset.digest)"
    if ($expected.StartsWith("sha256:")) {
        $actual = (Get-FileHash $zip -Algorithm SHA256).Hash.ToLower()
        if ($actual -ne $expected.Substring(7).ToLower()) {
            throw "Download checksum mismatch. Delete $zip and rerun; nothing was configured."
        }
    }

    Expand-Archive $zip -DestinationPath $InstallDir -Force
    Remove-Item $zip -Force -ErrorAction SilentlyContinue

    Push-Location $InstallDir
    try {
        Write-Host "Configuring runner '$Name' with label 'roblox-studio'..."
        & .\config.cmd --unattended --url $Repo --token $token `
            --labels roblox-studio --name $Name --work _work
        if ($LASTEXITCODE -ne 0) {
            throw "config.cmd exited $LASTEXITCODE. The token may have expired; get a fresh one and rerun."
        }
    }
    finally {
        Pop-Location
    }

    Write-Host ""
    Write-Host "Configured. Now start it from the signed-in desktop session:"
    Write-Host "  cd `"$InstallDir`""
    Write-Host "  .\run.cmd"
    Write-Host ""
    Write-Host "Keep that window open. Do not install it as a Windows service:"
    Write-Host "a service cannot see the interactive Studio window or the desktop capture."
    Write-Host "Then open Studio, sign in, open the built place, and enable MCP."
}
finally {
    # Do not leave the one-time token in a script variable longer than necessary.
    $token = $null
}
