#!/usr/bin/env /home/ubuntu/scraping-suite/.venv/bin/python3
"""
Headless Chromium LeetCode Auto-Sync Engine
===========================================
Enterprise stealth-browser automation engine for LeetCode.
Uses Patchright (stealth Chromium) to bypass Cloudflare bot detection,
extract accepted submissions, format solutions, and push to GitHub.

Author: Amz34 / Antigravity
"""

import base64
import fcntl
import os
import shutil
import signal
import sys
import json
import time
import subprocess
from pathlib import Path

ALERT_STATE_FILE = Path("/home/ubuntu/ops/state/leetcode_sync_alerts.json")
LOCK_FILE = Path("/tmp/headless_chromium_sync.lock")
EXPIRY_WARN_HOURS = 48
ALERT_COOLDOWN_SEC = 86400  # 24h dedup

# Paths
REPO_DIR = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = REPO_DIR / "solutions"
CONFIG_FILE = Path("/home/ubuntu/.config/leetcode/config.json")
TELEGRAM_CFG = Path("/home/ubuntu/.config/telegram/azgem_bot.json")
CHROME_PATH = "/usr/bin/google-chrome"

def send_telegram(html_text: str) -> bool:
    try:
        if not TELEGRAM_CFG.exists():
            return False
        with open(TELEGRAM_CFG, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        token = cfg.get("token")
        chat_id = cfg.get("chat_id")
        if not token or not chat_id:
            return False
        import urllib.request
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = json.dumps({
            "chat_id": chat_id,
            "text": html_text,
            "parse_mode": "HTML",
            "disable_web_page_preview": True
        }).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=6) as resp:
            return resp.status == 200
    except Exception as e:
        print(f"⚠️ Telegram notification skipped: {e}")
        return False

LANG_EXT_MAP = {
    "python3": "py",
    "python": "py",
    "javascript": "js",
    "typescript": "ts",
    "cpp": "cpp",
    "golang": "go",
    "rust": "rs",
    "java": "java",
    "csharp": "cs",
    "c": "c",
    "ruby": "rb",
    "swift": "swift",
    "kotlin": "kt",
    "scala": "scala",
    "php": "php"
}

def load_config():
    if not CONFIG_FILE.exists():
        raise FileNotFoundError(f"Configuration file not found at {CONFIG_FILE}")
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _send_dedup_alert(key: str, html_text: str, cooldown_sec: int = ALERT_COOLDOWN_SEC) -> None:
    now = time.time()
    state = {}
    try:
        if ALERT_STATE_FILE.exists():
            state = json.loads(ALERT_STATE_FILE.read_text(encoding="utf-8"))
    except Exception:
        state = {}
    if now - float(state.get(key, 0)) < cooldown_sec:
        return
    if send_telegram(html_text):
        state[key] = now
        try:
            ALERT_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
            tmp = ALERT_STATE_FILE.with_suffix(".tmp")
            tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
            tmp.replace(ALERT_STATE_FILE)
        except Exception:
            pass


def check_session_expiry_alert(session_jwt: str) -> None:
    """Decode JWT expiry locally (no secret logged) and warn if <48h remain."""
    try:
        parts = session_jwt.split(".")
        if len(parts) < 2:
            return
        payload_b64 = parts[1] + "=" * (-len(parts[1]) % 4)
        payload = json.loads(base64.urlsafe_b64decode(payload_b64).decode("utf-8"))
        refreshed_at = float(payload.get("refreshed_at", 0))
        expiry_dur = float(payload.get("_session_expiry", 0))
        if refreshed_at <= 0 or expiry_dur <= 0:
            return
        hours_left = ((refreshed_at + expiry_dur) - time.time()) / 3600.0
        if hours_left <= EXPIRY_WARN_HOURS:
            _send_dedup_alert(
                "expiry_warn",
                f"🟡 <b>LeetCode Session Expiring Soon</b>\n"
                f"Account: <code>@amz34</code> | Remaining: <b>{max(0.0, hours_left):.1f}h</b>\n"
                f"Refresh <code>{CONFIG_FILE}</code> before expiry.",
            )
    except Exception:
        pass


def save_refreshed_cookies(config: dict, cookies: list[dict]) -> None:
    """Persist rotated LEETCODE_SESSION / csrftoken cookies and sync GH Actions secrets."""
    cookie_map = {c.get("name"): c.get("value", "") for c in cookies}
    new_session = cookie_map.get("LEETCODE_SESSION") or config["session"]
    new_csrf = cookie_map.get("csrftoken") or config["csrf_token"]
    if new_session == config["session"] and new_csrf == config["csrf_token"]:
        return

    updated = {**config, "session": new_session, "csrf_token": new_csrf}
    tmp_path = CONFIG_FILE.with_suffix(".tmp")
    tmp_path.write_text(json.dumps(updated, indent=2), encoding="utf-8")
    tmp_path.chmod(0o600)
    tmp_path.replace(CONFIG_FILE)
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] 🔄 Persisted refreshed LeetCode cookies to {CONFIG_FILE}")

    for secret_name, secret_val in (("LEETCODE_SESSION", new_session), ("LEETCODE_CSRF_TOKEN", new_csrf)):
        synced = False
        last_err = ""
        for attempt in (1, 2):
            try:
                res = subprocess.run(
                    ["gh", "secret", "set", secret_name, "-R", "Amz34/leetcode-solutions"],
                    input=secret_val,
                    text=True,
                    capture_output=True,
                    timeout=15,
                    check=False,
                )
                if res.returncode == 0:
                    synced = True
                    break
                last_err = (res.stderr or f"rc={res.returncode}").strip()[:120]
            except Exception as exc:
                last_err = str(exc)[:120]
            if attempt == 1:
                time.sleep(2)
        if not synced:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ⚠️ Failed to sync GH secret {secret_name}: {last_err}")
            _send_dedup_alert(
                f"gh_secret_fail_{secret_name}",
                f"🔴 <b>LeetCode GH Secret Parity Drift</b>\n"
                f"Secret: <code>{secret_name}</code> on <code>Amz34/leetcode-solutions</code>\n"
                f"Error: <code>{last_err}</code>",
                cooldown_sec=21600,
            )


def get_mem_available_mb() -> int:
    try:
        with open("/proc/meminfo", "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("MemAvailable:"):
                    return int(line.split()[1]) // 1024
    except Exception:
        pass
    return 9999


def check_host_resources(min_mem_mb: int = 500, max_load_1m: float = 15.0) -> None:
    """Pre-launch RAM/load guard; MUST exit non-zero on abort so failures are never masked as OK."""
    mem_mb = get_mem_available_mb()
    load_1m = os.getloadavg()[0]
    if mem_mb < min_mem_mb or load_1m > max_load_1m:
        print(
            f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ❌ Aborting Chromium sync under host pressure "
            f"(MemAvailable={mem_mb}MB < {min_mem_mb}MB or load_1m={load_1m:.2f} > {max_load_1m})."
        )
        sys.exit(1)


def _reap_orphaned_chrome_profiles(new_profile_names: set[str], parent_pid: int) -> None:
    """Kill orphaned Chrome processes tied to newly-created temp profiles and remove those dirs."""
    try:
        for entry in os.scandir("/proc"):
            if not entry.name.isdigit():
                continue
            pid = int(entry.name)
            if pid == parent_pid:
                continue
            try:
                cmdline_raw = Path(entry.path, "cmdline").read_bytes()
                cmdline = cmdline_raw.replace(b"\x00", b" ").decode("utf-8", "ignore")
            except OSError:
                continue
            if "chrome" not in cmdline:
                continue
            matched_profile = any(name in cmdline for name in new_profile_names)
            is_direct_child = False
            if not matched_profile:
                try:
                    stat_txt = Path(entry.path, "stat").read_text(encoding="utf-8", errors="ignore")
                    rparen = stat_txt.rfind(")")
                    if rparen != -1:
                        ppid = int(stat_txt[rparen + 2 :].split()[1])
                        is_direct_child = ppid == parent_pid
                except Exception:
                    pass
            if matched_profile or is_direct_child:
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    pass
    except OSError:
        pass

    for name in new_profile_names:
        shutil.rmtree(Path("/tmp") / name, ignore_errors=True)


def _set_auth_state(status: str) -> None:
    try:
        state = {}
        if ALERT_STATE_FILE.exists():
            state = json.loads(ALERT_STATE_FILE.read_text(encoding="utf-8"))
        if state.get("auth_status") == status:
            return
        state["auth_status"] = status
        state["auth_updated_ts"] = time.time()
        ALERT_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        tmp = ALERT_STATE_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
        tmp.replace(ALERT_STATE_FILE)
    except Exception:
        pass


def _preflight_session_status(config: dict) -> bool | None:
    """Fast stdlib GraphQL auth probe (<1s) before spawning 250MB Patchright Chrome.

    Returns True if signed in, False if LeetCode HTTP 200 reports isSignedIn=False,
    or None if Cloudflare/network requires full stealth browser fallback.
    """
    import urllib.request
    q = json.dumps({"query": "query { userStatus { isSignedIn username } }"}).encode("utf-8")
    cookie = f"LEETCODE_SESSION={config.get('session', '')}; csrftoken={config.get('csrf_token', '')}"
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=q,
        headers={
            "Content-Type": "application/json",
            "Cookie": cookie,
            "x-csrftoken": config.get("csrf_token", ""),
            "Referer": "https://leetcode.com",
            "User-Agent": "Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            if resp.status != 200:
                return None
            payload = json.loads(resp.read().decode("utf-8", errors="replace"))
            user_status = (payload.get("data") or {}).get("userStatus")
            if isinstance(user_status, dict) and "isSignedIn" in user_status:
                return bool(user_status["isSignedIn"])
    except Exception:
        return None
    return None


def run_headless_sync(dry_run: bool = False):
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] 🚀 Starting Headless Chromium Sync{' (dry-run)' if dry_run else ''}...")
    config = load_config()
    session = config["session"]
    csrf = config["csrf_token"]
    username = config.get("username", "amz34")

    preflight_signed_in = _preflight_session_status(config)
    if dry_run:
        print(json.dumps({"ok": True, "dry_run": True, "username": username, "preflight_signed_in": preflight_signed_in}))
        return
    if preflight_signed_in is False:
        _set_auth_state("EXPIRED")
        print(
            f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ⚠️ [AUTH-HOLD] LeetCode session revoked server-side "
            f"(isSignedIn=False on fast GraphQL probe). Skipping 250MB Chrome launch; refresh {CONFIG_FILE}."
        )
        _send_dedup_alert(
            "session_expired",
            f"🟡 <b>LeetCode Session Needs Refresh (Auth Hold)</b>\n"
            f"Account: <code>@{username}</code> returned <code>isSignedIn=False</code>.\n"
            f"Browser spawn skipped cleanly (24h dedup). Refresh <code>{CONFIG_FILE}</code> to resume sync.",
        )
        return

    check_host_resources()

    from patchright.sync_api import sync_playwright

    new_syncs = 0
    launch_env = os.environ.copy()
    launch_env["DBUS_SESSION_BUS_ADDRESS"] = "/dev/null"
    pre_profiles = {p.name for p in Path("/tmp").glob("playwright_chromiumdev_profile-*")}
    with sync_playwright() as p:
        browser = None
        context = None
        is_authenticated = False
        try:
            browser = p.chromium.launch(
                headless=True,
                executable_path=CHROME_PATH,
                env=launch_env,
                timeout=60000,
                args=[
                    "--no-sandbox",
                    "--disable-gpu",
                    "--disable-features=Vulkan",
                    "--disable-software-rasterizer",
                    "--disable-dev-shm-usage",
                    "--disable-blink-features=AutomationControlled"
                ]
            )
            context = browser.new_context(
                viewport={"width": 1280, "height": 800}
            )
            context.add_cookies([
                {"name": "LEETCODE_SESSION", "value": session, "domain": ".leetcode.com", "path": "/"},
                {"name": "csrftoken", "value": csrf, "domain": ".leetcode.com", "path": "/"}
            ])

            page = context.new_page()
            last_nav_err = None
            for attempt in range(1, 3):
                try:
                    page.goto("https://leetcode.com", wait_until="domcontentloaded", timeout=25000)
                    last_nav_err = None
                    break
                except Exception as exc:
                    last_nav_err = exc
                    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ⚠️ Navigation attempt {attempt} failed: {exc}")
                    time.sleep(3)
            if last_nav_err is not None:
                raise last_nav_err

            # Persist any refreshed csrf/session cookies issued on initial navigation
            live_cookies = context.cookies("https://leetcode.com")
            live_csrf = next((c["value"] for c in live_cookies if c.get("name") == "csrftoken" and c.get("value")), csrf)

            # 1. Verify authentication + fetch recent accepted submission list
            list_query = """
            query recentAcSubmissions($username: String!, $limit: Int!) {
                userStatus {
                    isSignedIn
                    username
                }
                recentAcSubmissionList(username: $username, limit: $limit) {
                    id
                    title
                    titleSlug
                    timestamp
                }
            }
            """
            raw_list = page.evaluate("""async ({query, username, csrf}) => {
                const resp = await fetch("https://leetcode.com/graphql", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                        "x-csrftoken": csrf
                    },
                    body: JSON.stringify({
                        query: query,
                        variables: { username: username, limit: 30 }
                    })
                });
                return await resp.json();
            }""", {"query": list_query, "username": username, "csrf": live_csrf})

            data = raw_list.get("data") or {}
            user_status = data.get("userStatus") or {}
            if not user_status.get("isSignedIn"):
                print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ❌ LeetCode session expired or invalid (isSignedIn=False). Refresh {CONFIG_FILE}.")
                _send_dedup_alert(
                    "session_expired",
                    f"🔴 <b>LeetCode Session Expired</b>\n"
                    f"Account: <code>@{username}</code> returned <code>isSignedIn=False</code>.\n"
                    f"Refresh <code>{CONFIG_FILE}</code> to resume sync.",
                )
                try:
                    sys.path.insert(0, str(Path(__file__).resolve().parent))
                    import leetcode_event_bus
                    leetcode_event_bus.emit_event(
                        "session_expired",
                        username,
                        {"reason": "isSignedIn=False"},
                        triage_category="bug",
                        triage_state="ready-for-human",
                    )
                except Exception:
                    pass
                sys.exit(1)

            is_authenticated = True
            _set_auth_state("OK")
            save_refreshed_cookies(config, context.cookies("https://leetcode.com"))
            config = load_config()
            check_session_expiry_alert(config["session"])

            submissions = data.get("recentAcSubmissionList") or []
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] 📋 Retrieved {len(submissions)} recent submissions for @{username}.")

            if not submissions:
                print("No submissions to sync.")
                return

            detail_query = """
            query submissionDetails($submissionId: Int!) {
                submissionDetails(submissionId: $submissionId) {
                    runtime
                    runtimeDisplay
                    memoryDisplay
                    code
                    timestamp
                    lang {
                        name
                        verboseName
                    }
                    question {
                        questionFrontendId
                        title
                        titleSlug
                        difficulty
                        content
                        topicTags {
                            name
                        }
                    }
                }
            }
            """

            for sub in submissions:
                sub_id = int(sub["id"])
                title_slug = sub["titleSlug"]

                # Detail fetch
                sub_detail_raw = page.evaluate("""async ({query, subId, csrf}) => {
                    const resp = await fetch("https://leetcode.com/graphql", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json",
                            "x-csrftoken": csrf
                        },
                        body: JSON.stringify({
                            query: query,
                            variables: { submissionId: subId }
                        })
                    });
                    return await resp.json();
                }""", {"query": detail_query, "subId": sub_id, "csrf": live_csrf})

                detail = (sub_detail_raw.get("data") or {}).get("submissionDetails")
                if not detail:
                    print(f"  ⚠️ Empty submissionDetails for {sub_id} ({title_slug}); skipping.")
                    continue

                q = detail.get("question", {})
                qid = q.get("questionFrontendId", "0").zfill(4)
                title = q.get("title", sub["title"])
                diff = q.get("difficulty", "Medium")
                tags = [t["name"] for t in q.get("topicTags", [])]
                lang_name = detail.get("lang", {}).get("name", "python3")
                code = detail.get("code", "")
                runtime_str = detail.get("runtimeDisplay", "")
                memory_str = detail.get("memoryDisplay", "")

                ext = LANG_EXT_MAP.get(lang_name, "txt")
                folder_name = f"{qid}-{title_slug}"
                target_dir = SOLUTIONS_DIR / folder_name
                target_dir.mkdir(parents=True, exist_ok=True)

                sol_file = target_dir / f"solution.{ext}"
                readme_file = target_dir / "README.md"
                meta_file = target_dir / ".meta.json"

                # Check if this exact code was already written
                is_new = False
                if not sol_file.exists():
                    is_new = True
                else:
                    with open(sol_file, "r", encoding="utf-8") as f:
                        if f.read().strip() != code.strip():
                            is_new = True

                if is_new:
                    with open(sol_file, "w", encoding="utf-8") as f:
                        f.write(code)

                    # Generate clean Markdown description only if README doesn't already have a problem description
                    if not readme_file.exists() or "## Problem Description" not in readme_file.read_text(encoding="utf-8"):
                        readme_content = f"""# {int(qid)}. {title}

**Difficulty:** {diff}  
**Tags:** {', '.join(tags)}  
**LeetCode Link:** [https://leetcode.com/problems/{title_slug}/](https://leetcode.com/problems/{title_slug}/)

---

## Performance
- **Runtime:** {runtime_str}
- **Memory:** {memory_str}

## Solution ({detail.get('lang', {}).get('verboseName', lang_name)})
```{lang_name}
{code}
```
"""
                        with open(readme_file, "w", encoding="utf-8") as f:
                            f.write(readme_content)

                    existing_meta = {}
                    if meta_file.exists():
                        try:
                            existing_meta = json.loads(meta_file.read_text(encoding="utf-8"))
                        except Exception:
                            existing_meta = {}
                    meta = {
                        **existing_meta,
                        "question_id": existing_meta.get("question_id") or qid,
                        "frontend_id": existing_meta.get("frontend_id") or q.get("questionFrontendId", str(int(qid))),
                        "submission_id": sub_id,
                        "slug": title_slug,
                        "title": title,
                        "difficulty": diff,
                        "tags": existing_meta.get("tags") or tags,
                        "lang": lang_name,
                        "runtime": runtime_str,
                        "memory": memory_str
                    }
                    with open(meta_file, "w", encoding="utf-8") as f:
                        json.dump(meta, f, indent=2)

                    print(f"  ✨ Synced: [{qid}] {title} ({runtime_str}, {memory_str})")
                    new_syncs += 1
        finally:
            if context is not None and is_authenticated:
                try:
                    save_refreshed_cookies(config, context.cookies("https://leetcode.com"))
                except Exception:
                    pass
            if browser is not None:
                try:
                    browser.close()
                except Exception:
                    pass
            post_profiles = {p.name for p in Path("/tmp").glob("playwright_chromiumdev_profile-*")}
            new_profiles = post_profiles - pre_profiles
            if new_profiles or browser is None:
                _reap_orphaned_chrome_profiles(new_profiles, os.getpid())

    if new_syncs > 0:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] 💾 Committing & pushing {new_syncs} updates to GitHub...")
        os.chdir(REPO_DIR)
        subprocess.run(["python3", "tools/leetcode_cli.py", "dashboard"], check=False)
        subprocess.run(["git", "add", "."], check=False)
        msg = f"chore(sync): automated headless chromium sync ({new_syncs} problems)"
        subprocess.run(["git", "commit", "-m", msg], check=False)
        rebase_res = subprocess.run(["git", "pull", "--rebase", "--autostash", "origin", "main"], check=False)
        if rebase_res.returncode != 0:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ❌ git pull --rebase failed (rc={rebase_res.returncode}).")
            sys.exit(rebase_res.returncode)
        push_res = subprocess.run(["git", "push", "origin", "main"], check=False)
        if push_res.returncode != 0:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ❌ git push failed (rc={push_res.returncode}).")
            sys.exit(push_res.returncode)
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ✅ Synced and pushed successfully!")

        tele_alert = f"""🤖 <b>Stealth Chromium: Synced {new_syncs} Accepted Problem(s)</b>
<b>Account:</b> @amz34
<b>Vault:</b> <a href="https://github.com/Amz34/leetcode-solutions">Amz34/leetcode-solutions</a>
✅ <b>Dynamic Dashboard Updated & Pushed</b>"""
        send_telegram(tele_alert)
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            import leetcode_event_bus
            leetcode_event_bus.emit_event(
                "submissions_synced",
                f"{username}-{new_syncs}",
                {"count": new_syncs, "username": username, "title": f"Synced {new_syncs} Accepted Problem(s)"},
                triage_category="enhancement",
                triage_state="needs-triage",
            )
        except Exception:
            pass
    else:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ☕ Everything up to date. No new submissions.")

if __name__ == "__main__":
    if "--dry-run" in sys.argv:
        run_headless_sync(dry_run=True)
        sys.exit(0)
    LOCK_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOCK_FILE.open("w", encoding="utf-8") as lock_fh:
        try:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] ℹ️ Another headless_chromium_sync instance is running. Exiting cleanly.")
            sys.exit(0)
        run_headless_sync()
