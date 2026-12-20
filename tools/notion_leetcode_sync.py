#!/usr/bin/env python3
"""
Idempotent Notion Execution Tracker sync helper for LeetCode automation.
- Reuses existing notion_setup.token() (no hardcoded secrets).
- Fail-open when LEETCODE_NOTION_DB_ID is unset (so existing sync never breaks).
- Deduplicates by rich_text property 'Event ID' before creating a page.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

sys.path.insert(0, "/home/ubuntu/ops/corporatejobs")
NOTION_VERSION = "2022-06-28"
STATE_DB_CFG = "/home/ubuntu/ops/state/leetcode_notion.json"


def get_notion_db_id() -> str:
    env_db = os.getenv("LEETCODE_NOTION_DB_ID", "").strip()
    if env_db:
        return env_db
    try:
        if os.path.exists(STATE_DB_CFG):
            with open(STATE_DB_CFG, "r", encoding="utf-8") as fh:
                return str(json.load(fh).get("database_id", "")).strip()
    except Exception:
        pass
    return ""


def get_notion_token() -> Optional[str]:
    env_tok = os.getenv("NOTION_TOKEN") or os.getenv("NOTION_API_KEY")
    if env_tok:
        return env_tok.strip()
    try:
        import notion_setup
        return notion_setup.token()
    except Exception:
        return None


def _notion_req(url: str, token: str, method: str = "POST", payload: Optional[dict] = None, timeout: int = 15) -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def upsert_leetcode_event(
    event: Dict[str, Any],
    *,
    db_id: Optional[str] = None,
    token: Optional[str] = None,
    req_fn=None,
) -> Dict[str, Any]:
    target_db = (db_id if db_id is not None else get_notion_db_id()).strip()
    if not target_db:
        return {"ok": True, "skipped": "no_db_configured"}
    tok = token or get_notion_token()
    if not tok:
        return {"ok": False, "error": "notion_token_missing"}

    caller = req_fn or _notion_req
    event_id = str(event.get("event_id", ""))
    data = event.get("data") or {}
    triage = event.get("triage") or {}
    title = str(data.get("title") or event.get("key") or event_id)[:180]
    status_name = "Accepted" if event.get("event_type") == "submissions_synced" else "Queued"

    try:
        q = caller(
            f"https://api.notion.com/v1/databases/{target_db}/query",
            tok,
            "POST",
            {"filter": {"property": "Event ID", "rich_text": {"equals": event_id}}, "page_size": 1},
        )
        if q.get("results"):
            return {"ok": True, "deduped": True, "event_id": event_id}

        payload = {
            "parent": {"database_id": target_db},
            "properties": {
                "Problem": {"title": [{"text": {"content": title}}]},
                "Event ID": {"rich_text": [{"text": {"content": event_id}}]},
                "Slug": {"rich_text": [{"text": {"content": str(data.get("slug") or event.get("key") or "")[:180]}}]},
                "Status": {"select": {"name": status_name}},
                "Triage State": {"select": {"name": str(triage.get("state") or "needs-triage")}},
            },
        }
        caller("https://api.notion.com/v1/pages", tok, "POST", payload)
        return {"ok": True, "created": True, "event_id": event_id}
    except Exception as exc:
        return {"ok": False, "error": str(exc)[:160], "event_id": event_id}
