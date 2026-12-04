# Installs "Twin Trend Desktop": the website, the vault and bot controls in their own window on a Windows PC.
# Paste this one line into PowerShell (a normal window is fine, no administrator needed):
#   irm https://raw.githubusercontent.com/Michael6741/Michael6741.github.io/main/setup/desktop-app.ps1 | iex
# Safe to run again. It puts "Twin Trend" and "Edit Twin Trend" icons on the Desktop and in the Start menu, then opens the app.
# The app keeps its own read-only copy of the repo in %LOCALAPPDATA%\TwinTrendDesktop\site and updates it
# from GitHub every 5 minutes. It never runs the bots itself (they run on the GitHub runners), so it can't double trade.

function Install-TwinTrendDesktop {
    $ErrorActionPreference = 'Continue'
    $ProgressPreference = 'SilentlyContinue'
    $branch = if ($env:TT_BRANCH) { $env:TT_BRANCH } else { 'main' }
    $repoUrl = 'https://github.com/Michael6741/Michael6741.github.io.git'
    $root = Join-Path $env:LOCALAPPDATA 'TwinTrendDesktop'
    $copy = Join-Path $root 'site'

    Write-Host "`n[1/4] Checking for Git and Python..." -ForegroundColor Cyan
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        Write-Host "Installing Git..." -ForegroundColor Yellow
        winget install --id Git.Git -e --silent --accept-source-agreements --accept-package-agreements
    }
    $pyw = $null
    foreach ($c in 'pyw', 'pythonw') {
        $cmd = Get-Command $c -ErrorAction SilentlyContinue
        if ($cmd -and $cmd.Source -notlike '*WindowsApps*') { $pyw = $cmd.Source; break }
    }
    if (-not $pyw) {
        Write-Host "Installing Python..." -ForegroundColor Yellow
        winget install --id Python.Python.3.12 -e --silent --accept-source-agreements --accept-package-agreements
        $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
        foreach ($p in "$env:WINDIR\pyw.exe", "$env:LOCALAPPDATA\Programs\Python\Launcher\pyw.exe", "$env:LOCALAPPDATA\Programs\Python\Python312\pythonw.exe", "$env:ProgramFiles\Python312\pythonw.exe") {
            if (Test-Path $p) { $pyw = $p; break }
        }
    }
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
    $git = (Get-Command git -ErrorAction SilentlyContinue).Source
    if (-not $git -or -not $pyw) {
        Write-Host "Git or Python didn't install. Restart the PC, then paste the line again." -ForegroundColor Red
        return
    }

    Write-Host "`n[2/4] Getting the latest copy of the bot's website and vault (about 45 MB)..." -ForegroundColor Cyan
    New-Item -ItemType Directory -Force -Path $root | Out-Null
    if (Test-Path (Join-Path $copy '.git')) {
        & $git -C $copy fetch --depth 1 origin $branch 2>&1 | Out-Null
        & $git -C $copy checkout -q -B $branch FETCH_HEAD 2>&1 | Out-Null
        & $git -C $copy reset --hard -q FETCH_HEAD 2>&1 | Out-Null
    } else {
        if (Test-Path $copy) { Remove-Item -Recurse -Force $copy }
        & $git -c core.longpaths=true clone --depth 1 --branch $branch --single-branch $repoUrl $copy
    }
    & $git -C $copy config core.longpaths true
    $app = Join-Path $copy 'desktop\app.py'
    if (-not (Test-Path $app)) {
        Write-Host "Download didn't finish. Check the internet connection and paste the line again." -ForegroundColor Red
        return
    }

    Write-Host "`n[3/4] Adding the 'Twin Trend' icon to the Desktop and Start menu..." -ForegroundColor Cyan
    # The shortcut starts a small launcher kept outside the copy, so updates can never break the icon.
    $launcher = Join-Path $root 'start.pyw'
    # If an edit ever breaks the app, the launcher says so instead of silently doing nothing.
    @"
import runpy, sys, traceback, os
sys.argv = [r'$app']
try:
    runpy.run_path(r'$app', run_name='__main__')
except SystemExit:
    pass
except BaseException:
    log = os.path.join(r'$root', 'crash.txt')
    with open(log, 'w', encoding='utf-8') as f:
        traceback.print_exc(file=f)
    import ctypes
    ctypes.windll.user32.MessageBoxW(None, 'Twin Trend could not start, probably because of a recent change to the app.\n\n'
        'Double-click "Edit Twin Trend" on your Desktop and tell Claude: "the app won\'t start, undo the last change". '
        'The error is saved in ' + log, 'Twin Trend', 0x30)
"@ | Set-Content -Encoding UTF8 $launcher
    $icon = Join-Path $root 'icon.ico'
    Copy-Item -Force (Join-Path $copy 'desktop\icon.ico') $icon
    $shell = New-Object -ComObject WScript.Shell
    $places = @([Environment]::GetFolderPath('Desktop'), (Join-Path ([Environment]::GetFolderPath('Programs')) ''))
    foreach ($dir in $places) {
        $lnk = $shell.CreateShortcut((Join-Path $dir 'Twin Trend.lnk'))
        $lnk.TargetPath = $pyw
        $lnk.Arguments = "`"$launcher`""
        $lnk.WorkingDirectory = $root
        $lnk.IconLocation = "$icon,0"
        $lnk.Description = 'Twin Trend bot: dashboard, agents, stocks, vault and bot controls'
        $lnk.Save()
        # Second icon: opens Claude Code to change the app in plain words (works even if the app won't start).
        $ed = $shell.CreateShortcut((Join-Path $dir 'Edit Twin Trend.lnk'))
        $ed.TargetPath = "$env:WINDIR\System32\WindowsPowerShell\v1.0\powershell.exe"
        $ed.Arguments = "-NoExit -ExecutionPolicy Bypass -File `"$copy\desktop\edit-app.ps1`""
        $ed.WorkingDirectory = $root
        $ed.IconLocation = "$icon,0"
        $ed.Description = 'Change the Twin Trend app by describing it to Claude Code'
        $ed.Save()
    }

    Write-Host "`n[4/4] Opening the app..." -ForegroundColor Cyan
    Start-Process -FilePath $pyw -ArgumentList "`"$launcher`"" -WorkingDirectory $root
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
        Write-Host "Tip: the 'Run it now' buttons need the GitHub tool. Run setup/windows-pc.ps1 once to add it." -ForegroundColor Yellow
    }
    Write-Host "`nDone. Next time, double-click 'Twin Trend' on your Desktop. To change the app, click 'Edit app' in it (or 'Edit Twin Trend')." -ForegroundColor Green
}
Install-TwinTrendDesktop
