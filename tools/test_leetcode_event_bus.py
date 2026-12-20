import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leetcode_event_bus as bus


def test_event_id_is_deterministic():
    a = bus.compute_event_id("potd_dispatched", "two-sum", day_iso="2026-12-20")
    b = bus.compute_event_id("potd_dispatched", "two-sum", day_iso="2026-12-20")
    c = bus.compute_event_id("potd_dispatched", "two-sum", day_iso="2026-12-21")
    assert a == b
    assert a != c
    assert len(a) == 24


def test_emit_event_success_writes_spool_not_dlq(tmp_path):
    spool = tmp_path / "events.jsonl"
    dlq = tmp_path / "dlq.jsonl"
    calls = []

    def fake_post(url, payload):
        calls.append((url, payload))
        return True, "http_200"

    res = bus.emit_event(
        "submissions_synced",
        "batch-2",
        {"count": 2},
        spool_path=spool,
        dlq_path=dlq,
        webhook_url="http://example.invalid/hook",
        post_fn=fake_post,
        day_iso="2026-12-20",
    )
    assert res["ok"] is True
    assert res["queued_dlq"] is False
    assert len(calls) == 1
    assert not dlq.exists()
    rows = [json.loads(line) for line in spool.read_text().splitlines()]
    assert len(rows) == 1
    assert rows[0]["event_id"] == res["event_id"]
    assert rows[0]["triage"]["category"] == "enhancement"


def test_emit_event_failure_queues_dlq_fail_open(tmp_path):
    spool = tmp_path / "events.jsonl"
    dlq = tmp_path / "dlq.jsonl"

    def broken_post(url, payload):
        raise RuntimeError("n8n down")

    res = bus.emit_event(
        "session_expired",
        "amz34",
        {"reason": "isSignedIn=False"},
        triage_category="bug",
        triage_state="ready-for-human",
        spool_path=spool,
        dlq_path=dlq,
        webhook_url="http://example.invalid/hook",
        post_fn=broken_post,
        day_iso="2026-12-20",
    )
    assert res["ok"] is False
    assert res["queued_dlq"] is True
    dlq_rows = [json.loads(line) for line in dlq.read_text().splitlines()]
    assert len(dlq_rows) == 1
    assert dlq_rows[0]["source"] == "leetcode-ops"
    assert dlq_rows[0]["event_type"] == "session_expired"
    assert dlq_rows[0]["payload"]["triage"]["state"] == "ready-for-human"


def test_replay_dlq_recovers_and_quarantines_after_strike_3(tmp_path):
    dlq = tmp_path / "dlq.jsonl"
    q = tmp_path / "quarantine.jsonl"
    rows = [
        {"source": "other", "event_id": "keep-me"},
        {"source": "leetcode-ops", "event_id": "ok-1", "payload": {"event_id": "ok-1"}, "replay_attempts": 0},
        {"source": "leetcode-ops", "event_id": "bad-3", "payload": {"event_id": "bad-3"}, "replay_attempts": 2},
    ]
    dlq.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    def selective_post(url, payload):
        return (payload.get("event_id") == "ok-1", "http_200" if payload.get("event_id") == "ok-1" else "http_502")

    res = bus.replay_dlq(dlq_path=dlq, quarantine_path=q, post_fn=selective_post, max_attempts=3)
    assert res == {"replayed": 1, "remaining": 1, "quarantined": 1}
    remaining = [json.loads(l) for l in dlq.read_text().splitlines()]
    assert len(remaining) == 1 and remaining[0]["source"] == "other"
    q_rows = [json.loads(l) for l in q.read_text().splitlines()]
    assert len(q_rows) == 1 and q_rows[0]["event_id"] == "bad-3" and q_rows[0]["replay_attempts"] == 3
