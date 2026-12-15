# Installs Hermes Agent (Nous Research's open-source AI assistant) on the Windows PC and points it at the bots.
# Run it in a normal PowerShell window (NOT as administrator) with this one line:
#   irm https://raw.githubusercontent.com/Michael6741/Michael6741.github.io/main/setup/hermes.ps1 | iex
# Safe to run again: steps that are already done are skipped. See setup/HERMES.md for what it does.
#
# Safety: Hermes gets its OWN read copy of the site repo (not the runner's or the desktop app's folder),
# that copy cannot push, and no trading keys are given to it. The only secret it stores is your Anthropic
# key (and a Telegram bot token if you add one), in %LOCALAPPDATA%\hermes\.env on this PC.

function Setup-Hermes {
    # 'Continue', not 'Stop': Windows PowerShell 5.1 treats text a program writes to its error stream as fatal.
    $ErrorActionPreference = 'Continue'
    $ProgressPreference = 'SilentlyContinue'
    $hermesHome = if ($env:HERMES_HOME) { $env:HERMES_HOME } else { Join-Path $env:LOCALAPPDATA 'hermes' }
    $workspace = Join-Path $env:USERPROFILE 'HermesWorkspace'
    $repoDir = Join-Path $workspace 'Michael6741.github.io'
    $envFile = Join-Path $hermesHome '.env'
    $utf8 = New-Object System.Text.UTF8Encoding($false)   # no BOM: Hermes' YAML/.env readers choke on one

    function Set-EnvLine([string]$name, [string]$value) {
        $lines = @()
        if (Test-Path $envFile) { $lines = @([IO.File]::ReadAllLines($envFile) | Where-Object { $_ -notmatch "^$name=" }) }
        $lines += "$name=$value"
        [IO.File]::WriteAllLines($envFile, [string[]]$lines, $utf8)
    }
    function Refresh-Path { $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User') }

    Write-Host "`n[1/6] Installing Hermes Agent (a few minutes the first time)..." -ForegroundColor Cyan
    Refresh-Path
    if (-not (Get-Command hermes -ErrorAction SilentlyContinue)) {
        & ([scriptblock]::Create((Invoke-RestMethod https://hermesagent.com/install.ps1))) -NonInteractive
        Refresh-Path
    }
    if (-not (Get-Command hermes -ErrorAction SilentlyContinue)) {
        Write-Host "Hermes didn't install. Close this window, open a new PowerShell, and paste the line again." -ForegroundColor Red
        return
    }
    New-Item -ItemType Directory -Force -Path $hermesHome | Out-Null

    Write-Host "`n[2/6] Making Hermes its own read-only copy of the bot repo..." -ForegroundColor Cyan
    New-Item -ItemType Directory -Force -Path $workspace | Out-Null
    if (-not (Test-Path (Join-Path $repoDir '.git'))) {
        git clone --quiet https://github.com/Michael6741/Michael6741.github.io.git $repoDir
    } else {
        git -C $repoDir pull --quiet --ff-only
    }
    if (-not (Test-Path (Join-Path $repoDir 'vault'))) { Write-Host "Couldn't copy the repo. Check the internet and paste the line again." -ForegroundColor Red; return }
    # A push address that can't work: even if Hermes tries to push, nothing reaches GitHub.
    git -C $repoDir remote set-url --push origin 'DISABLED-hermes-is-read-only'

    Write-Host "`n[3/6] Giving Hermes its rules (SOUL.md)..." -ForegroundColor Cyan
    $soul = @"
# Who you are
You are Mikey's research assistant for his paper-trading bots (Twin Trend crypto bot, stock agents,
prediction-market paper bets). Mikey is learning as he goes: answer in plain language, lead with the
answer, and give a recommendation rather than a list of options.

# Where things are
Your working folder is $repoDir, a read-only copy of github.com/Michael6741/Michael6741.github.io.
Run ``git pull --ff-only`` there before answering anything about current results. Read CLAUDE.md and
README.md there first. The vault/ folder is the bots' shared memory (start at vault/Home.md);
numbers are in results/ and data/; the live site is https://michael6741.github.io.

# Hard rules
- Paper money only. You have no exchange, broker or Kalshi keys and must never ask for or store any.
- Read only. Never commit, push, edit files in the repo, or run the bots, workflows or setup scripts.
  If something should change, write the suggestion in your reply and Mikey will ask Claude Code to do it.
- Never touch C:\actions-runner, %LOCALAPPDATA%\TwinTrendDesktop, or C:\Users\mikey\Documents\Michael6741.github.io.
- Never change bot/strategy.py logic, even as a suggestion to apply directly: ideas must clear
  vault/Rules/How the bot learns.md and get Mikey's yes first.
- Any backtest that looks too good is a bug until proven otherwise (check for look-ahead first).
"@
    [IO.File]::WriteAllText((Join-Path $hermesHome 'SOUL.md'), $soul, $utf8)
    hermes config set terminal.cwd $repoDir | Out-Null

    Write-Host "`n[4/6] Connecting your Anthropic API key..." -ForegroundColor Cyan
    $hasKey = (Test-Path $envFile) -and ((Get-Content $envFile) -match '^ANTHROPIC_API_KEY=sk-')
    if ($hasKey) {
        Write-Host "A key is already saved. Skipping." -ForegroundColor DarkGray
    } else {
        Write-Host "Make a key at https://console.anthropic.com/settings/keys (and set a monthly limit under Billing > Limits)." -ForegroundColor Yellow
        # Plain Read-Host: in Windows PowerShell 5.1 a hidden prompt turns Ctrl+V into a control character.
        $key = (Read-Host 'Right-click to paste the key (starts with sk-ant-), then press Enter').Trim()
        if ($key -notlike 'sk-ant-*') { Write-Host "That doesn't look like an Anthropic key. Paste the line again to retry." -ForegroundColor Red; return }
        Set-EnvLine 'ANTHROPIC_API_KEY' $key
        Clear-Host
        Write-Host "Key saved to $envFile (only on this PC)." -ForegroundColor Green
    }
    Write-Host "Now pick the model: choose 'Anthropic', say yes to using the saved API key, then pick the newest Claude Sonnet." -ForegroundColor Yellow
    hermes model

    Write-Host "`n[5/6] Phone chat over Telegram (optional)..." -ForegroundColor Cyan
    $tg = (Read-Host 'Set up Telegram now? Type y or n, then Enter').Trim()
    if ($tg -eq 'y') {
        Write-Host "In Telegram: message @BotFather, send /newbot, follow the steps, and copy the token it gives you." -ForegroundColor Yellow
        $token = (Read-Host 'Paste the bot token, then Enter').Trim()
        Write-Host "Then message @userinfobot in Telegram; it replies with your numeric user id." -ForegroundColor Yellow
        $uid = (Read-Host 'Type your numeric user id, then Enter').Trim()
        if ($token -match '^\d+:' -and $uid -match '^\d+$') {
            Set-EnvLine 'TELEGRAM_BOT_TOKEN' $token
            Set-EnvLine 'TELEGRAM_ALLOWED_USERS' $uid   # only you can talk to it
            Set-EnvLine 'TELEGRAM_HOME_CHANNEL' $uid    # where daily summaries go
            hermes gateway install
            hermes gateway start
            Write-Host "Telegram is on. Open your new bot in Telegram and say hi." -ForegroundColor Green
        } else {
            Write-Host "That token or id didn't look right. Skipped; paste the line again later to add Telegram." -ForegroundColor Red
        }
    }

    Write-Host "`n[6/6] Adding a 'Hermes (bots)' shortcut to the desktop and testing..." -ForegroundColor Cyan
    $launcher = Join-Path $workspace 'Hermes (bots).cmd'
    [IO.File]::WriteAllText($launcher, "@echo off`r`ncd /d `"$repoDir`"`r`ngit pull --quiet --ff-only`r`nhermes`r`n", (New-Object System.Text.ASCIIEncoding))
    $shell = New-Object -ComObject WScript.Shell
    $lnk = $shell.CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Hermes (bots).lnk'))
    $lnk.TargetPath = $launcher; $lnk.WorkingDirectory = $repoDir; $lnk.Save()
    Push-Location $repoDir
    hermes -z "Read vault/Home.md and tell me in two plain sentences what this project is."
    Pop-Location

    Write-Host "`nAll done. Double-click 'Hermes (bots)' on the desktop to chat with it." -ForegroundColor Green
}
Setup-Hermes
