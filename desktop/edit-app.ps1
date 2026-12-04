# "Edit app": opens Claude Code in Mikey's own copy of the repo so he can change Twin Trend Desktop in plain words.
# Started by the "Edit app" button in the app and by the "Edit Twin Trend" shortcut (that one works even if the app won't start).
# Edits happen in the Documents clone, never in the app's own copy (which is overwritten from GitHub).
# When Claude pushes the change to GitHub, the app picks it up within 5 minutes, or straight away with "Update".

$ErrorActionPreference = 'Continue'
$Host.UI.RawUI.WindowTitle = 'Edit Twin Trend'
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User') + ";$HOME\.local\bin"

$repoUrl = 'https://github.com/Michael6741/Michael6741.github.io.git'
$candidates = @(
    (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Michael6741.github.io'),
    (Join-Path $HOME 'Documents\Michael6741.github.io'),
    (Join-Path $HOME 'Documents\GitHub\Michael6741.github.io')
)
$repo = $candidates | Where-Object { Test-Path (Join-Path $_ '.git') } | Select-Object -First 1
if (-not $repo) {
    $repo = $candidates[0]
    Write-Host "Making your own copy of the repo in $repo (one time)..." -ForegroundColor Cyan
    git clone $repoUrl $repo
}
Set-Location $repo

Write-Host "Getting the latest version from GitHub..." -ForegroundColor Cyan
git pull --rebase --autostash
$pullFailed = $LASTEXITCODE -ne 0

$claude = (Get-Command claude -ErrorAction SilentlyContinue).Source
if (-not $claude) {
    Write-Host "`nClaude Code isn't installed on this PC yet. Paste this line, press Enter, then click 'Edit app' again:" -ForegroundColor Yellow
    Write-Host "  irm https://claude.ai/install.ps1 | iex`n" -ForegroundColor White
    return
}

$prompt = @"
I want to change my Twin Trend desktop app. Its code is in desktop/ (app.py is the small local server, ui/ has the window's pages: shell.html is the tab bar, control.html the Bot control page, vault.html the vault reader); it also shows the website's own pages (index.html, agents.html, stocks.html). Read CLAUDE.md first.
Ask me what I'd like to change, in one short question. I'm not technical: explain in plain words, keep changes small, and never give the app its own bot loop (it only displays things and asks GitHub to run the bots).
Before you say it's done, show me a preview: in PowerShell run   `$env:TT_PORT='8766'; python desktop/app.py --serve   in the background, which opens a preview window of this folder's version next to the real app; stop it afterwards.
When I say it's good, commit and push to main. The app on my desktop updates itself within 5 minutes, or straight away when I click Update; if app.py changed it restarts by itself.
If I ask to undo a change, revert that commit and push.
"@
if ($pullFailed) { $prompt += "`nNote: 'git pull' just failed in this folder; sort that out first and tell me what happened." }

Write-Host "`nStarting Claude Code. Type what you want changed, in your own words. Close this window when you're done.`n" -ForegroundColor Green
& $claude $prompt
