#!/usr/bin/env python3
"""
Crash-proof, fail-open event bus for LeetCode automation.
- Deterministic SHA-256 event_id for idempotent downstream upserts.
- Atomic append to /home/ubuntu/ops/state/leetcode_events.jsonl.
- Bounded HTTP POST to n8n webhook (timeout=5s, 2 retries).
- Fail-open dead-letter queue append to /home/ubuntu/projects/n8n/dead_letters.jsonl.
- Never raises into callers and never logs secrets.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional

DEFAULT_SPOOL = Path("/home/ubuntu/ops/state/leetcode_events.jsonl")
DEFAULT_DLQ = Path("/home/ubuntu/projects/n8n/dead_letters.jsonl")
DEFAULT_WEBHOOK = os.getenv(
    "N8N_LEETCODE_WEBHOOK_URL",
    "http://127.0.0.1:5678/webhook/leetcode-ops",
)


def compute_event_id(event_type: str, key: str, day_iso: Optional[str] = None) -> str:
    day = day_iso or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    raw = f"leetcode|{event_type.strip()}|{key.strip()}|{day}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:24]


def _append_jsonl(path: Path, row: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def _post_json(url: str, payload: Dict[str, Any], timeout: float = 5.0, retries: int = 2) -> tuple[bool, str]:
    body = json.dumps(payload).encode("utf-8")
    last_err = ""
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "application/json", "User-Agent": "leetcode-event-bus/1.0"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                if 200 <= resp.status < 300:
                    return True, f"http_{resp.status}"
                last_err = f"http_{resp.status}"
        except urllib.error.HTTPError as exc:
            last_err = f"http_{exc.code}"
        except Exception as exc:
            last_err = str(exc)[:140]
        if attempt < retries:
            time.sleep(0.5 * (attempt + 1))
    return False, last_err


def emit_event(
    event_type: str,
    key: str,
    data: Optional[Dict[str, Any]] = None,
    triage_category: str = "enhancement",
    triage_state: str = "needs-triage",
    *,
    spool_path: Path = DEFAULT_SPOOL,
    dlq_path: Path = DEFAULT_DLQ,
    webhook_url: str = DEFAULT_WEBHOOK,
    post_fn=None,
    day_iso: Optional[str] = None,
) -> Dict[str, Any]:
    """Emit an idempotent LeetCode event. Fail-open: never raises."""
    now_iso = datetime.now(timezone.utc).isoformat()
    event = {
        "event_id": compute_event_id(event_type, key, day_iso=day_iso),
        "event_type": event_type,
        "source": "leetcode-ops",
        "key": key,
        "ts_utc": now_iso,
        "triage": {"category": triage_category, "state": triage_state},
        "data": data or {},
    }
    try:
        _append_jsonl(spool_path, event)
    except Exception:
        pass

    # Direct fail-open Notion sync (works even when n8n workflow stays inactive)
    notion_res = None
    if post_fn is None and event_type in ("potd_dispatched", "submissions_synced", "session_expired"):
        try:
            import notion_leetcode_sync
            notion_res = notion_leetcode_sync.upsert_leetcode_event(event)
        except Exception:
            notion_res = {"ok": False, "error": "notion_direct_exception"}

    sender = post_fn or _post_json
    ok = False
    detail = ""
    try:
        ok, detail = sender(webhook_url, event)
    except Exception as exc:
        ok, detail = False, str(exc)[:140]

    queued_dlq = False
    if not ok:
        try:
            _append_jsonl(
                dlq_path,
                {
                    "source": "leetcode-ops",
                    "event_id": event["event_id"],
                    "event_type": event_type,
                    "error": detail,
                    "ts_utc": now_iso,
                    "payload": event,
                },
            )
            queued_dlq = True
        except Exception:
            pass

    return {
        "ok": ok,
        "event_id": event["event_id"],
        "detail": detail,
        "queued_dlq": queued_dlq,
        "notion": notion_res,
    }


def replay_dlq(
    *,
    dlq_path: Path = DEFAULT_DLQ,
    quarantine_path: Optional[Path] = None,
    webhook_url: str = DEFAULT_WEBHOOK,
    max_attempts: int = 3,
    limit: int = 10,
    post_fn=None,
) -> Dict[str, Any]:
    """Replay up to `limit` pending `leetcode-ops` DLQ rows. Bounded, atomic, Strike-3 quarantine."""
    if not dlq_path.exists():
        return {"replayed": 0, "remaining": 0, "quarantined": 0}
    q_path = quarantine_path or dlq_path.with_name("leetcode_dlq_quarantine.jsonl")
    sender = post_fn or _post_json
    lines = [ln for ln in dlq_path.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
    keep: list[str] = []
    replayed = 0
    quarantined = 0
    attempted = 0
    for ln in lines:
        try:
            row = json.loads(ln)
        except Exception:
            keep.append(ln)
            continue
        if row.get("source") != "leetcode-ops" or attempted >= limit:
            keep.append(ln)
            continue
        attempted += 1
        ok = False
        err = ""
        try:
            ok, err = sender(webhook_url, row.get("payload") or row)
        except Exception as exc:
            ok, err = False, str(exc)[:140]
        if ok:
            replayed += 1
            continue
        attempts = int(row.get("replay_attempts", 0)) + 1
        row["replay_attempts"] = attempts
        row["last_error"] = err
        if attempts >= max_attempts:
            _append_jsonl(q_path, row)
            quarantined += 1
        else:
            keep.append(json.dumps(row, ensure_ascii=False))
    tmp = dlq_path.with_suffix(".tmp")
    tmp.write_text(("\n".join(keep) + "\n") if keep else "", encoding="utf-8")
    tmp.replace(dlq_path)
    return {"replayed": replayed, "remaining": len(keep), "quarantined": quarantined}
