"""Twin Trend Desktop: the website, the vault and bot controls in a window on the Windows PC.

Started by the Desktop shortcut that setup/desktop-app.ps1 makes. It:
- keeps its own copy of the repo (this folder's parent) up to date from GitHub every 5 minutes,
  overwriting it with whatever the bots last published (never commits, never pushes);
- serves that copy on http://127.0.0.1:8765 (this PC only) and opens it in its own Edge window;
- adds a Vault page (reads the Obsidian notes) and a Control page (bot status, "run now" buttons).

It does NOT run the bots itself: they run as GitHub workflows (on this PC's runners when it's on).
"Run now" only asks GitHub to start a run, the same as the hourly schedule, so nothing ever trades twice.
Standard-library Python only, so there is nothing to install. Change it with the "Edit app" button.
"""
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = int(os.environ.get("TT_PORT", "8765"))   # a test copy can use another port
HERE = Path(__file__).resolve().parent          # <copy>/desktop
SITE = HERE.parent                               # <copy>, the repo root that gets served
UI = HERE / "ui"
PULL_EVERY = 300                                 # seconds
SITE_REPO = "Michael6741/Michael6741.github.io"
TRADER_REPO = "Michael6741/twin-trend-live"
WORKFLOWS = {"site": (SITE_REPO, "refresh.yml"), "trader": (TRADER_REPO, "trade.yml")}
WEB = "https://michael6741.github.io"
NO_WINDOW = 0x08000000 if os.name == "nt" else 0     # keep console windows from flashing up
DATA = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "TwinTrendDesktop"
LOG = DATA / "app.log"

state = {"pulled_at": None, "pull_error": None, "commit": None, "pulling": False,
         "started_at": time.time(), "restart": False}
lock = threading.Lock()


def log(msg):
    try:
        DATA.mkdir(parents=True, exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")
    except OSError:
        pass


def tool(name, *fallbacks):
    found = shutil.which(name)
    if found:
        return found
    for p in fallbacks:
        if Path(p).exists():
            return p
    return None


GIT = tool("git", r"C:\Program Files\Git\cmd\git.exe")
GH = tool("gh", r"C:\Program Files\GitHub CLI\gh.exe")


def run(cmd, timeout=120, cwd=None):
    """Run a command quietly; returns (ok, stdout, stderr)."""
    try:
        p = subprocess.run(cmd, cwd=cwd or SITE, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout, creationflags=NO_WINDOW)
        return p.returncode == 0, p.stdout.strip(), p.stderr.strip()
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, "", str(e)


# ---------- keeping the copy up to date ----------

def read_commit():
    if not GIT:
        return None
    ok, out, _ = run([GIT, "log", "-1", "--format=%H%x1f%s%x1f%cI"], timeout=20)
    if not ok or not out:
        return None
    sha, subject, when = (out.split("\x1f") + ["", "", ""])[:3]
    return {"sha": sha[:7], "subject": subject, "time": when}


def code_stamp():
    """Fingerprint of the app's own Python code, to know when an update needs a restart."""
    return tuple((p.name, p.stat().st_mtime_ns, p.stat().st_size) for p in sorted(HERE.glob("*.py")))


def pull():
    """Make the copy match GitHub exactly. It's a read-only mirror, so a hard reset is safe."""
    if not GIT:
        state["pull_error"] = "Git isn't installed, so the app can't fetch updates."
        return
    if DATA.resolve() not in SITE.parents:
        # Started from someone's working clone, not the app's own copy: never overwrite their work.
        state["pull_error"] = "Not the app's own copy, so it isn't auto-updated (pull it yourself)."
        state["commit"] = read_commit()
        return
    if not lock.acquire(blocking=False):
        return
    state["pulling"] = True
    before = code_stamp()
    try:
        ok, branch, _ = run([GIT, "rev-parse", "--abbrev-ref", "HEAD"], timeout=20)
        branch = branch if ok and branch and branch != "HEAD" else "main"
        ok, _, err = run([GIT, "fetch", "--depth", "1", "origin", branch], timeout=180)
        if ok:
            ok, _, err = run([GIT, "reset", "--hard", "--quiet", "FETCH_HEAD"], timeout=60)
        elif branch != "main":  # installed from a test branch that's since been merged and deleted: follow main
            ok, _, err = run([GIT, "fetch", "--depth", "1", "origin", "main"], timeout=180)
            if ok:
                ok, _, err = run([GIT, "checkout", "--quiet", "--force", "-B", "main", "FETCH_HEAD"], timeout=60)
        if ok:
            state["pulled_at"] = time.time()
            state["pull_error"] = None
            if code_stamp() != before:
                state["restart"] = True   # app.py changed (an edit was published): restart into the new code
        else:
            state["pull_error"] = (err.splitlines() or ["update failed"])[-1]
            log("pull failed: " + err)
        state["commit"] = read_commit()
    finally:
        state["pulling"] = False
        lock.release()


def puller():
    while True:
        pull()
        time.sleep(PULL_EVERY)


# ---------- bot status from GitHub and this PC ----------

def gh_json(path):
    if not GH:
        return None, "The GitHub tool (gh) isn't installed."
    ok, out, err = run([GH, "api", path], timeout=30)
    if not ok:
        if "auth" in err.lower() or "login" in err.lower():
            return None, "Not signed in to GitHub. Open PowerShell and run: gh auth login"
        return None, (err.splitlines() or ["GitHub didn't answer"])[-1]
    try:
        return json.loads(out), None
    except ValueError:
        return None, "GitHub sent something unexpected."


def recent_runs():
    out = {}
    for key, (repo, wf) in WORKFLOWS.items():
        data, err = gh_json(f"repos/{repo}/actions/workflows/{wf}/runs?per_page=6")
        if err:
            out[key] = {"error": err}
            continue
        out[key] = {"runs": [{
            "status": r.get("status"), "conclusion": r.get("conclusion"), "event": r.get("event"),
            "started": r.get("run_started_at") or r.get("created_at"), "updated": r.get("updated_at"),
            "url": r.get("html_url"), "title": r.get("display_title"),
        } for r in data.get("workflow_runs", [])]}
    return out


def runner_services():
    """The two GitHub runner services this PC runs the bots with."""
    if os.name != "nt":
        return {"error": "Only shown on Windows."}
    ps = ("Get-Service -Name 'actions.runner.*' -ErrorAction SilentlyContinue | "
          "ForEach-Object { [pscustomobject]@{name=$_.Name; status=$_.Status.ToString(); start=$_.StartType.ToString()} } | "
          "ConvertTo-Json -Compress")
    ok, out, err = run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], timeout=30)
    if not ok:
        return {"error": err or "Couldn't read Windows services."}
    if not out:
        return {"services": []}
    items = json.loads(out)
    items = items if isinstance(items, list) else [items]
    for s in items:
        n = s["name"]
        s["label"] = "Alpaca trader" if "twin-trend-live" in n or "trader" in n else "Website + research bot"
    return {"services": items}


def dispatch(key):
    repo, wf = WORKFLOWS[key]
    if not GH:
        return False, "The GitHub tool (gh) isn't installed."
    ok, _, err = run([GH, "workflow", "run", wf, "-R", repo, "-f", "where=auto"], timeout=60)
    if not ok:  # older gh, or GraphQL trouble: fall back to the plain REST call
        ok, _, err = run([GH, "api", "-X", "POST", f"repos/{repo}/actions/workflows/{wf}/dispatches",
                          "-f", "ref=main", "-f", "inputs[where]=auto"], timeout=60)
    return ok, ("Started. It shows up below within a minute." if ok else (err.splitlines() or ["failed"])[-1])


def vault_index():
    root = SITE / "vault"
    notes = []
    for p in root.rglob("*.md"):
        rel = p.relative_to(root).as_posix()
        if rel.startswith((".obsidian/", ".trash/", "Templates/")):
            continue
        notes.append(rel)
    notes.sort(key=str.lower)
    return notes


def open_outside(target):
    """Open a web link in the normal browser, or a folder in Explorer."""
    if os.name == "nt":
        os.startfile(target)  # noqa: S606 (only http(s) links and our own folders reach here)
    else:
        webbrowser.open(target)


def open_editor():
    """Open Claude Code in a PowerShell window, in Mikey's own clone, to change the app in plain words."""
    script = HERE / "edit-app.ps1"
    if os.name != "nt":
        return False, "Editing opens a PowerShell window, so it only works on Windows."
    try:
        subprocess.Popen(["powershell", "-NoExit", "-ExecutionPolicy", "Bypass", "-File", str(script)],
                         creationflags=0x00000010)  # CREATE_NEW_CONSOLE: its own window
        return True, "Opening Claude Code in a new window…"
    except OSError as e:
        return False, str(e)


# ---------- web server ----------

INJECT = b"""<script>/* Twin Trend Desktop: links to other websites open in the normal browser */
document.addEventListener('click', e => {
  const a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
  const u = new URL(a.href, location.href);
  if (u.origin !== location.origin && /^https?:$/.test(u.protocol)) {
    e.preventDefault();
    fetch('/_app/api/open', {method: 'POST', headers: {'X-App': '1', 'Content-Type': 'application/json'}, body: JSON.stringify({url: u.href})});
  }
}, true);</script>"""


# ---- Kalshi 15-minute BTC/ETH markets, read only (shown live on the home page's 15-minute panel).
# Browsers can't ask Kalshi themselves (Kalshi refuses requests that come from another website), so the
# page asks this app, which asks Kalshi's public API on demand. No account, no key, no orders, no loop:
# nothing is fetched unless a page is open and asking.
KALSHI = "https://api.elections.kalshi.com/trade-api/v2/markets"
K15 = {"BTC": "KXBTC15M", "ETH": "KXETH15M"}
k15_cache = {"open": (0, None), "settled": (0, None)}
k15_lock = threading.Lock()


def _kalshi(series, status, limit):
    q = urllib.parse.urlencode({"series_ticker": series, "status": status, "limit": limit})
    req = urllib.request.Request(f"{KALSHI}?{q}", headers={"User-Agent": "Mozilla/5.0 (Twin Trend Desktop; read only)"})
    with urllib.request.urlopen(req, timeout=8) as r:
        return json.loads(r.read().decode("utf-8")).get("markets") or []


def kalshi15():
    """The open 15-minute market per coin (cached 2 s) and the last 96 settled ones (cached 60 s)."""
    now = time.time()
    out = {"source": "Kalshi live (via the desktop app)", "fetched": now, "coins": {}}
    with k15_lock:
        t_open, opened = k15_cache["open"]
        t_set, settled = k15_cache["settled"]
    try:
        if opened is None or now - t_open > 2:
            opened = {c: sorted(_kalshi(s, "open", 5), key=lambda m: m.get("close_time") or "")[:1] for c, s in K15.items()}
            with k15_lock:
                k15_cache["open"] = (now, opened)
        if settled is None or now - t_set > 60:
            settled = {c: sorted((m for m in _kalshi(s, "settled", 100) if m.get("result") in ("yes", "no")),
                                 key=lambda m: m.get("close_time") or "")[-96:] for c, s in K15.items()}
            with k15_lock:
                k15_cache["settled"] = (now, settled)
    except Exception as e:   # offline, Kalshi down: the page falls back to the hourly snapshot
        if opened is None:
            return {"error": f"Kalshi unreachable: {e}"}
    for c in K15:
        out["coins"][c] = {"series": K15[c], "open": [_k15row(m) for m in (opened or {}).get(c, [])],
                           "settled": [_k15row(m) for m in (settled or {}).get(c, [])]}
    return out


def _k15row(m):
    def f(*keys):
        for k in keys:
            try:
                if m.get(k) not in (None, ""):
                    return float(m[k])
            except (TypeError, ValueError):
                pass
        return None
    return {"ticker": m.get("ticker"), "open": m.get("open_time"), "close": m.get("close_time"),
            "target": f("floor_strike"), "final": f("expiration_value"), "result": m.get("result") or "",
            "status": m.get("status"), "yes_bid": f("yes_bid_dollars"), "yes_ask": f("yes_ask_dollars"),
            "no_bid": f("no_bid_dollars"), "no_ask": f("no_ask_dollars"), "last": f("last_price_dollars"),
            "volume": f("volume_fp", "volume")}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(SITE), **kw)

    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_file(self, path, ctype, inject=False):
        body = path.read_bytes()
        if inject:
            body = body.replace(b"</body>", INJECT + b"</body>", 1) if b"</body>" in body else body + INJECT
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        if path in ("/", "/_app", "/_app/"):
            return self.send_file(UI / "shell.html", "text/html; charset=utf-8")
        if path.startswith("/_app/api/"):
            return self.api_get(path[len("/_app/api/"):])
        if path.startswith("/_app/"):
            f = (UI / path[len("/_app/"):]).resolve()
            if UI.resolve() in f.parents and f.is_file():
                ctype = {".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css",
                         ".ico": "image/x-icon", ".svg": "image/svg+xml"}.get(f.suffix, "application/octet-stream")
                return self.send_file(f, ctype, inject=f.suffix == ".html")
            return self.send_error(404)
        if path.startswith("/.git"):
            return self.send_error(404)
        if path.endswith(".html"):
            f = (SITE / urllib.parse.unquote(path).lstrip("/")).resolve()
            if SITE in f.parents and f.is_file():
                return self.send_file(f, "text/html; charset=utf-8", inject=True)
        if path.endswith(".md"):  # vault notes: make sure Windows doesn't guess a wrong type
            f = (SITE / urllib.parse.unquote(path).lstrip("/")).resolve()
            if SITE in f.parents and f.is_file():
                return self.send_file(f, "text/plain; charset=utf-8")
        return super().do_GET()

    def api_get(self, name):
        if name == "ping":
            return self.send_json({"app": "twin-trend-desktop"})
        if name == "status":
            return self.send_json({
                "copy": str(SITE), "commit": state["commit"], "pulled_at": state["pulled_at"],
                "pull_error": state["pull_error"], "pulling": state["pulling"], "every": PULL_EVERY,
                "has_git": bool(GIT), "has_gh": bool(GH), "web": WEB, "started_at": state["started_at"],
            })
        if name == "runs":
            return self.send_json(recent_runs())
        if name == "runners":
            return self.send_json(runner_services())
        if name == "vault":
            return self.send_json(vault_index())
        if name == "kalshi15":
            return self.send_json(kalshi15())
        return self.send_error(404)

    def do_POST(self):
        # Only our own pages can send the X-App header (other websites would need a CORS preflight we never answer).
        if self.headers.get("X-App") != "1":
            return self.send_error(403)
        n = int(self.headers.get("Content-Length") or 0)
        try:
            body = json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            body = {}
        name = urllib.parse.urlparse(self.path).path[len("/_app/api/"):]
        if name == "pull":
            pull()
            return self.send_json({"ok": state["pull_error"] is None, "msg": state["pull_error"] or "Up to date."})
        if name == "run":
            key = body.get("bot")
            if key not in WORKFLOWS:
                return self.send_error(400)
            ok, msg = dispatch(key)
            log(f"run {key}: {msg}")
            return self.send_json({"ok": ok, "msg": msg})
        if name == "edit":
            ok, msg = open_editor()
            return self.send_json({"ok": ok, "msg": msg})
        if name == "open":
            url = str(body.get("url", ""))
            if url.startswith(("https://", "http://")):
                open_outside(url)
                return self.send_json({"ok": True})
            if url in ("vault", "copy"):
                open_outside(str(SITE / "vault" if url == "vault" else SITE))
                return self.send_json({"ok": True})
            return self.send_error(400)
        return self.send_error(404)


# ---------- the window ----------

def find_browser():
    pf = [os.environ.get(k, "") for k in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA")]
    for base in pf:
        for rel in (r"Microsoft\Edge\Application\msedge.exe", r"Google\Chrome\Application\chrome.exe"):
            p = Path(base) / rel
            if base and p.exists():
                return str(p)
    return None


def open_window(url):
    """Open the app in its own window (Edge 'app mode': no tabs or address bar). Returns the process."""
    exe = find_browser()
    if not exe:
        webbrowser.open(url)
        return None
    profile = DATA / "window"
    return subprocess.Popen([exe, f"--app={url}", f"--user-data-dir={profile}", "--no-first-run",
                             "--window-size=1440,920", "--no-default-browser-check"])


def already_running():
    import urllib.request
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/_app/api/ping", timeout=2) as r:
            return json.load(r).get("app") == "twin-trend-desktop"
    except Exception:
        return False


def start_server(tries=1):
    for i in range(tries):
        try:
            return ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
        except OSError as e:
            if i == tries - 1:
                log(f"can't start on port {PORT}: {e}")
                return None
            time.sleep(1)


def main():
    url = f"http://127.0.0.1:{PORT}/"
    reattach = "--reattach" in sys.argv   # restarted after an update: the window is already open
    if not reattach and already_running():  # second double-click: just open another window
        open_window(url)
        return
    server = start_server(tries=15 if reattach else 1)
    if not server:
        return
    state["commit"] = read_commit()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    # Fresh start: update right away (the page reloads when it lands). After a restart it's already fresh.
    threading.Thread(target=lambda: (time.sleep(PULL_EVERY if reattach else 0), puller()), daemon=True).start()
    log("restarted after an update" if reattach else "started")
    win = None if reattach else open_window(url)
    forever = "--serve" in sys.argv or (win is None and not reattach)
    checked = time.time()
    while True:
        time.sleep(3)
        if state["restart"]:
            # The app's own code changed: hand over to a fresh copy of it. The open window reconnects.
            server.shutdown()
            server.server_close()
            subprocess.Popen([sys.executable, str(HERE / "app.py"), "--reattach"], cwd=str(SITE), creationflags=NO_WINDOW)
            log("restarting into updated code")
            return
        if forever:
            continue
        if win is not None and win.poll() is None:
            continue
        # Edge window gone (or we reattached to one): quit once no app window is left.
        if time.time() - checked > 10:
            checked = time.time()
            if not any_window_open():
                server.shutdown()
                log("closed")
                return


def any_window_open():
    if os.name != "nt":
        return False
    profile = str(DATA / "window").lower()
    ps = ("Get-CimInstance Win32_Process -Filter \"name='msedge.exe' or name='chrome.exe'\" | "
          "Select-Object -ExpandProperty CommandLine")
    ok, out, _ = run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], timeout=30)
    return ok and profile in out.lower()


if __name__ == "__main__":
    main()
