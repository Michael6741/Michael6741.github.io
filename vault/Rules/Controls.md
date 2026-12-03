---
type: control
paused: false
---
# Controls

The bot reads this note every run. Change the value in the properties above (or the line `paused: false`) and sync.

- `paused: true` stops new paper trades. The bot still prices the account and keeps its journal.
- `paused: false` trades normally.

Only switches that make the bot do **less** are read from here, because anyone who can edit the repo could change this note. See [[Limits]].
