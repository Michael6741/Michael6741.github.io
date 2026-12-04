# Sets up a Windows PC to run the hourly bots for both repos (GitHub self-hosted runners).
# Run it in PowerShell opened "as administrator" with this one line:
#   irm https://raw.githubusercontent.com/Michael6741/Michael6741.github.io/main/setup/windows-pc.ps1 | iex
# Safe to run again: steps that are already done are skipped.
# Nothing secret is stored on the PC: the Alpaca keys stay in GitHub secrets.

function Setup-BotPC {
    # 'Continue', not 'Stop': Windows PowerShell 5.1 treats any text a program (gh, winget, git)
    # writes to its error stream as a fatal error under 'Stop'. Each step checks its own result instead.
    $ErrorActionPreference = 'Continue'
    $ProgressPreference = 'SilentlyContinue'
    $me = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
    if (-not $me.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        Write-Host "Please close this window, right-click PowerShell, pick 'Run as administrator', and paste the line again." -ForegroundColor Red
        return
    }
    $repos = @(
        @{ repo = 'Michael6741/Michael6741.github.io'; dir = 'C:\actions-runner\site';   name = "$env:COMPUTERNAME-site" },
        @{ repo = 'Michael6741/twin-trend-live';       dir = 'C:\actions-runner\trader'; name = "$env:COMPUTERNAME-trader" }
    )

    Write-Host "`n[1/6] Installing Git, Python and the GitHub tool (a few minutes)..." -ForegroundColor Cyan
    $common = @('-e', '--accept-source-agreements', '--accept-package-agreements', '--silent')
    winget install --id Git.Git @common
    winget install --id Python.Python.3.12 @common --scope machine --override "/quiet InstallAllUsers=1 PrependPath=1 Include_launcher=1"
    winget install --id GitHub.cli @common

    Write-Host "`n[2/6] Making Git's bash and long file paths available to the bots..." -ForegroundColor Cyan
    $gitBin = 'C:\Program Files\Git\bin'
    $machinePath = [Environment]::GetEnvironmentVariable('Path', 'Machine')
    if ($machinePath -notlike "*$gitBin*") {
        [Environment]::SetEnvironmentVariable('Path', "$gitBin;$machinePath", 'Machine')
    }
    Set-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem' -Name LongPathsEnabled -Value 1
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
    foreach ($tool in 'git', 'py', 'gh', 'bash') {
        if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
            Write-Host "Could not find '$tool' after installing. Restart the PC, then run this line again." -ForegroundColor Red
            return
        }
    }

    Write-Host "`n[3/6] Keeping the PC awake when it's plugged in (the screen can still turn off)..." -ForegroundColor Cyan
    powercfg /change standby-timeout-ac 0
    powercfg /change hibernate-timeout-ac 0

    Write-Host "`n[4/6] Signing in to GitHub..." -ForegroundColor Cyan
    gh auth status 2>$null | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Copy the code it shows, press Enter, paste the code in the browser, and approve." -ForegroundColor Yellow
        gh auth login --hostname github.com --git-protocol https --web
        if ($LASTEXITCODE -ne 0) { Write-Host "GitHub sign-in didn't finish. Paste the line again to retry." -ForegroundColor Red; return }
    }

    Write-Host "`n[5/6] Installing the two runners as Windows services (they start by themselves at boot)..." -ForegroundColor Cyan
    $arch = if ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64') { 'arm64' } else { 'x64' }
    $release = gh api repos/actions/runner/releases/latest | ConvertFrom-Json
    $asset = $release.assets | Where-Object { $_.name -like "actions-runner-win-$arch-*.zip" } | Select-Object -First 1
    $zip = Join-Path $env:TEMP $asset.name
    if (-not $asset) { Write-Host "Couldn't find the runner download. Check the internet connection and paste the line again." -ForegroundColor Red; return }
    if (-not (Test-Path $zip)) { Invoke-WebRequest $asset.browser_download_url -OutFile $zip -ErrorAction Stop }
    foreach ($r in $repos) {
        if (Test-Path (Join-Path $r.dir '.runner')) { Write-Host "$($r.name) is already set up."; continue }
        New-Item -ItemType Directory -Force -Path $r.dir | Out-Null
        Expand-Archive -Path $zip -DestinationPath $r.dir -Force
        $token = gh api -X POST "repos/$($r.repo)/actions/runners/registration-token" --jq .token
        if (-not $token) { Write-Host "GitHub didn't give a runner token for $($r.repo). Paste the line again to retry." -ForegroundColor Red; return }
        Push-Location $r.dir
        try {
            .\config.cmd --unattended --url "https://github.com/$($r.repo)" --token $token `
                --name $r.name --labels home-pc --runasservice --replace
        } finally { Pop-Location }
        if (-not (Test-Path (Join-Path $r.dir '.runner'))) { Write-Host "Setting up $($r.name) failed (see above). Paste the line again to retry." -ForegroundColor Red; return }
    }

    Write-Host "`n[6/6] Letting the bots see whether this PC is on (one token, used by both repos)..." -ForegroundColor Cyan
    $have = gh secret list -R $repos[1].repo 2>$null | Select-String RUNNER_CHECK_TOKEN
    if ($have -and -not $env:RESET_TOKEN) {
        Write-Host "RUNNER_CHECK_TOKEN is already saved."
    } else {
        Write-Host "A GitHub page is opening. Follow the steps from the chat to make the token, then paste it here." -ForegroundColor Yellow
        Start-Process 'https://github.com/settings/personal-access-tokens/new'
        # Plain Read-Host: in Windows PowerShell 5.1 a hidden prompt turns Ctrl+V into a control character.
        do {
            $plain = (Read-Host 'Right-click to paste the token (starts with github_pat_), then press Enter').Trim()
            $ok = $plain -match '^(github_pat_|ghp_)[A-Za-z0-9_]{20,}$'
            if (-not $ok) { Write-Host "That doesn't look like a token. Copy it again from the GitHub page and right-click to paste." -ForegroundColor Red }
        } until ($ok)
        Clear-Host
        foreach ($r in $repos) { gh secret set RUNNER_CHECK_TOKEN -R $r.repo --body $plain }
    }

    Write-Host "`nRunners GitHub can see now:" -ForegroundColor Cyan
    foreach ($r in $repos) {
        # ConvertFrom-Json, not --jq: Windows PowerShell 5.1 mangles quotes inside arguments to programs.
        (gh api "repos/$($r.repo)/actions/runners" | ConvertFrom-Json).runners | ForEach-Object { Write-Host "  $($_.name): $($_.status)" }
    }
    Write-Host "`nAll done. Leave the PC on and plugged in. When it's off, GitHub runs the bots instead." -ForegroundColor Green
}
Setup-BotPC
