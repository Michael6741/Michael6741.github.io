"""Links the vault together: in every note that mentions Bitcoin but has no link to it yet, the first plain
mention becomes a link to the coin's profile ([[Bitcoin]]). Safe to run any number of times.

The hourly job runs this after the notes are rebuilt (.github/workflows/refresh.yml), so notes the bot
rewrites stay linked too. Skips frontmatter, headings, code, existing links and web links, and words like
"ETH-BTC" or "BTC+ETH" that name something else. Inside tables the link uses "\\|" so the table survives.

Run:  python3 bot/autolink.py   (prints how many notes changed)
"""
import re
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent / "vault"
TARGET = "Bitcoin"                                  # vault/Coins/Bitcoin.md
SKIP = {"Coins/Bitcoin.md", "Market/BTC.md"}         # the coin's own notes
HAS_LINK = re.compile(r"\[\[(?:[^\]|#]*/)?(?:Bitcoin|BTC)(?:[|#\]\\])")
WORD = re.compile(r"(?<![\w\-/+.\[|@#])(Bitcoin|bitcoin|BTC)(?![\w\-/+\]])")
PROTECT = re.compile(r"\[\[.*?\]\]|\[[^\]]*\]\([^)]*\)|`[^`]*`|https?://\S+|<[^>]+>")


def link_first(text):
    m = re.match(r"^---\n.*?\n---\n", text, re.S)
    head, body = (text[:m.end()], text[m.end():]) if m else ("", text)
    if HAS_LINK.search(body):
        return text
    out, done, fence = [], False, False
    for line in body.split("\n"):
        if line.startswith("```"):
            fence = not fence
        if done or fence or line.lstrip().startswith(("#", ">")) or not WORD.search(line):
            out.append(line)
            continue
        masked = PROTECT.sub(lambda x: "\0" * len(x.group()), line)
        hit = WORD.search(masked)
        if not hit:
            out.append(line)
            continue
        word = hit.group(1)
        bar = "\\|" if line.lstrip().startswith("|") else "|"
        link = f"[[{TARGET}]]" if word == TARGET else f"[[{TARGET}{bar}{word}]]"
        out.append(line[:hit.start()] + link + line[hit.end():])
        done = True
    return head + "\n".join(out)


def main(vault=VAULT):
    changed = 0
    for p in sorted(vault.rglob("*.md")):
        rel = p.relative_to(vault).as_posix()
        if rel in SKIP or rel.startswith((".obsidian/", "Templates/")):
            continue
        t = p.read_text()
        n = link_first(t)
        if n != t:
            p.write_text(n)
            changed += 1
    print(f"autolink: linked Bitcoin in {changed} notes")
    return changed


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else VAULT)
