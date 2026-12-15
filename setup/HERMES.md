# Hermes Agent on the Windows PC

[Hermes Agent](https://hermesagent.com/docs) is Nous Research's free, open-source AI assistant. Here it is a
**read-only research assistant** for the bots: you can ask it about the vault, results and paper bets from
the PC or from your phone (Telegram), and it can send you a daily summary. It never trades and never changes the repo.

## Install (once, on the Windows PC only)
1. Make an Anthropic API key at https://console.anthropic.com/settings/keys and set a monthly limit
   (Billing > Limits, e.g. $10).
2. Open a normal PowerShell (not as administrator) and paste:
   ```
   irm https://raw.githubusercontent.com/Michael6741/Michael6741.github.io/main/setup/hermes.ps1 | iex
   ```
3. Follow the prompts: paste the key, pick Anthropic + the newest Claude Sonnet, and optionally set up Telegram.

## What the script sets up
| Thing | Where |
|---|---|
| Hermes itself | `%LOCALAPPDATA%\hermes` (official installer, no admin) |
| Key and Telegram token | `%LOCALAPPDATA%\hermes\.env` (this PC only) |
| Rules it follows | `%LOCALAPPDATA%\hermes\SOUL.md` (paper only, read only, CLAUDE.md rules) |
| Its own copy of this repo | `%USERPROFILE%\HermesWorkspace\Michael6741.github.io`, push disabled |
| Desktop shortcut | "Hermes (bots)": pulls the latest repo, then opens Hermes |
| Telegram (optional) | `hermes gateway install` runs it at login; only your Telegram user id may talk to it |

It never touches the runner folders (`C:\actions-runner`), the desktop app's copy, or your Documents clone.

## Daily summary
After Telegram works, send Hermes this message once:
> Every day at 8am, run git pull --ff-only in your working folder, then send me a short plain-language summary
> of how Twin Trend, the agents and the paper bets did in the last 24 hours, from vault/Journal, results/ and data/kalshi/.

## Undo
`hermes gateway uninstall`, then delete `%LOCALAPPDATA%\hermes`, `%USERPROFILE%\HermesWorkspace` and the desktop
shortcut. Revoke the key in the Anthropic console.
