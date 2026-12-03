---
type: index
---
# Setup on your Mac

You only do this once.

1. **Install Obsidian** from obsidian.md (free) and **GitHub Desktop** from desktop.github.com (free). Sign in to GitHub Desktop with your GitHub account.
2. **Get the vault.** In GitHub Desktop: File → Clone Repository → pick `michael6741.github.io` → Clone. It lands in `Documents/GitHub/michael6741.github.io`.
3. **Open it in Obsidian.** Obsidian → "Open folder as vault" → choose the `vault` folder inside that clone (not the whole repo). Click "Trust author and enable plugins" if asked. Start at [[Home]].
4. **Turn on templates (optional).** Settings → Core plugins → Templates on; Templates → Template folder location: `Templates`.

## Every time you use it
- **Get the bot's newest trades and notes:** GitHub Desktop → Fetch origin → Pull origin.
- **Send your ideas to the bot:** GitHub Desktop → write a short summary (e.g. "new idea") → Commit to main → Push origin.

## Auto-sync instead (optional)
Install the community plugin **Git** (by Vinzent) in Obsidian. In its settings set Advanced → "Custom base path (Git repository path)" to `..` (the vault is one folder below the repo), then turn on auto pull every 10 minutes. It uses the Mac's own git, so macOS may ask to install developer tools the first time.

Remember: this repo is public. See [[Limits]].
