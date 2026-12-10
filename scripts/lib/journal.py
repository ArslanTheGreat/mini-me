"""Append-only audit ledger for the Lead Agent OS.

Events are written to SQLite in WAL mode (``journal/ledger.db``) and mirrored to
``journal/log.md``. Triggers reject UPDATE and DELETE on the event table, and each row
carries a sha256 hash chained to its predecessor so out-of-band edits are detectable with
``verify_chain``.

Stdlib only: no install step, no daemon.
"""

from __future__ import annotations

import hashlib
import json
import secrets
import sqlite3
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB = ROOT / "journal" / "ledger.db"
DEFAULT_MD = ROOT / "journal" / "log.md"

MD_HEADER = """# Lead Agent Journal

Append-only mirror of `journal/ledger.db`. Each row is one sha256-chained ledger event.
`verify_chain` detects any row edited outside the ledger API.

| Timestamp (UTC) | Actor | Department | Kind | Summary | Hash |
| --- | --- | --- | --- | --- | --- |
"""

SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    ts         TEXT NOT NULL,
    actor      TEXT NOT NULL,
    department TEXT,
    kind       TEXT NOT NULL,
    summary    TEXT NOT NULL,
    payload    TEXT,
    prev_hash  TEXT NOT NULL,
    hash       TEXT NOT NULL UNIQUE
);

CREATE TRIGGER IF NOT EXISTS events_append_only_update
BEFORE UPDATE ON events
BEGIN
    SELECT RAISE(ABORT, 'journal is append-only: UPDATE rejected');
END;

CREATE TRIGGER IF NOT EXISTS events_append_only_delete
BEFORE DELETE ON events
BEGIN
    SELECT RAISE(ABORT, 'journal is append-only: DELETE rejected');
END;

CREATE INDEX IF NOT EXISTS events_kind_idx ON events(kind);
CREATE INDEX IF NOT EXISTS events_department_idx ON events(department);

CREATE TABLE IF NOT EXISTS approvals (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    ts_requested TEXT NOT NULL,
    department   TEXT NOT NULL,
    action       TEXT NOT NULL,
    summary      TEXT NOT NULL,
    status       TEXT NOT NULL CHECK (status IN ('pending','approved','rejected','consumed')),
    requested_by TEXT NOT NULL,
    decided_by   TEXT,
    decided_ts   TEXT,
    consumed_ts  TEXT,
    token        TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS approvals_status_idx ON approvals(status);

CREATE TABLE IF NOT EXISTS spend (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    ts         TEXT NOT NULL,
    department TEXT NOT NULL,
    kind       TEXT NOT NULL CHECK (kind IN ('api_usd','ad_credits')),
    amount     REAL NOT NULL,
    note       TEXT,
    event_id   INTEGER REFERENCES events(id)
);

CREATE INDEX IF NOT EXISTS spend_department_idx ON spend(department);
"""


class ApprovalError(Exception):
    """Raised when an approval cannot be requested, decided, or claimed."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


def utc_now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def connect(db_path: str | Path | None = None) -> sqlite3.Connection:
    """Open the ledger, creating the directory and schema when missing."""
    path = Path(db_path or DEFAULT_DB)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.executescript(SCHEMA)
    return conn


def _digest(
    prev_hash: str,
    ts: str,
    actor: str,
    department: str | None,
    kind: str,
    summary: str,
    payload: str | None,
) -> str:
    body = "\x1f".join(
        [prev_hash, ts, actor, department or "", kind, summary, payload or ""]
    )
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def _mirror_path(db_path: str | Path | None, md_path: str | Path | None) -> Path:
    """Pick the Markdown mirror: explicit path, else next to the database, else the repo default.

    Test fixtures write to a temporary database, so they must not append their fake events
    to the real ``journal/log.md``.
    """
    if md_path:
        return Path(md_path)
    if db_path:
        return Path(db_path).with_name("log.md")
    return DEFAULT_MD


def _append_md(
    md_path: str | Path | None,
    db_path: str | Path | None,
    ts: str,
    actor: str,
    department: str | None,
    kind: str,
    summary: str,
    digest: str,
) -> None:
    path = _mirror_path(db_path, md_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(MD_HEADER, encoding="utf-8")
    safe_summary = summary.replace("|", "\\|").replace("\n", " ")
    line = (
        f"| {ts} | {actor} | {department or '-'} | {kind} | "
        f"{safe_summary} | `{digest[:12]}` |\n"
    )
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line)


def init(db_path: str | Path | None = None, md_path: str | Path | None = None) -> dict[str, Any]:
    """Create or migrate the ledger and ensure the Markdown mirror exists."""
    conn = connect(db_path)
    try:
        events = conn.execute("SELECT COUNT(*) AS n FROM events").fetchone()["n"]
        approvals = conn.execute("SELECT COUNT(*) AS n FROM approvals").fetchone()["n"]
        spend = conn.execute("SELECT COUNT(*) AS n FROM spend").fetchone()["n"]
        mode = conn.execute("PRAGMA journal_mode").fetchone()[0]
    finally:
        conn.close()

    md = _mirror_path(db_path, md_path)
    md.parent.mkdir(parents=True, exist_ok=True)
    if not md.exists():
        md.write_text(MD_HEADER, encoding="utf-8")

    return {
        "db": str(Path(db_path or DEFAULT_DB)),
        "md": str(md),
        "journal_mode": mode,
        "events": events,
        "approvals": approvals,
        "spend_rows": spend,
    }


def log_event(
    kind: str,
    summary: str,
    *,
    actor: str = "lead",
    department: str | None = None,
    payload: Any | None = None,
    db_path: str | Path | None = None,
    md_path: str | Path | None = None,
) -> dict[str, Any]:
    """Append one event and mirror it to Markdown. Returns id/hash metadata."""
    conn = connect(db_path)
    ts = utc_now()
    payload_json = (
        json.dumps(payload, sort_keys=True, default=str) if payload is not None else None
    )
    try:
        with conn:
            previous = conn.execute(
                "SELECT hash FROM events ORDER BY id DESC LIMIT 1"
            ).fetchone()
            prev_hash = previous["hash"] if previous else "GENESIS"
            digest = _digest(prev_hash, ts, actor, department, kind, summary, payload_json)
            cursor = conn.execute(
                "INSERT INTO events (ts, actor, department, kind, summary, payload, prev_hash, hash) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (ts, actor, department, kind, summary, payload_json, prev_hash, digest),
            )
            event_id = int(cursor.lastrowid)
    finally:
        conn.close()

    _append_md(md_path, db_path, ts, actor, department, kind, summary, digest)
    return {"id": event_id, "ts": ts, "hash": digest, "prev_hash": prev_hash}


def tail(limit: int = 10, db_path: str | Path | None = None) -> list[dict[str, Any]]:
    conn = connect(db_path)
    try:
        rows = conn.execute(
            "SELECT id, ts, actor, department, kind, summary, hash FROM events "
            "ORDER BY id DESC LIMIT ?",
            (max(1, int(limit)),),
        ).fetchall()
    finally:
        conn.close()
    return [dict(row) for row in rows]


def verify_chain(db_path: str | Path | None = None) -> dict[str, Any]:
    """Recompute every hash. Returns ok/broken_at so tampering is visible."""
    conn = connect(db_path)
    try:
        rows = conn.execute(
            "SELECT id, ts, actor, department, kind, summary, payload, prev_hash, hash "
            "FROM events ORDER BY id ASC"
        ).fetchall()
    finally:
        conn.close()

    prev = "GENESIS"
    for row in rows:
        expected = _digest(
            prev,
            row["ts"],
            row["actor"],
            row["department"],
            row["kind"],
            row["summary"],
            row["payload"],
        )
        if row["prev_hash"] != prev or row["hash"] != expected:
            return {"ok": False, "events": len(rows), "broken_at": row["id"]}
        prev = row["hash"]
    return {"ok": True, "events": len(rows), "broken_at": None}


def spend_totals(
    department: str, *, db_path: str | Path | None = None
) -> dict[str, Any]:
    stamp = utc_now()
    month, day = stamp[:7], stamp[:10]
    conn = connect(db_path)
    try:
        rows = conn.execute(
            "SELECT ts, kind, amount FROM spend WHERE department = ?", (department,)
        ).fetchall()
    finally:
        conn.close()

    monthly_usd = 0.0
    monthly_ad = 0.0
    daily_ad = 0.0
    for row in rows:
        in_month = row["ts"][:7] == month
        if row["kind"] == "api_usd" and in_month:
            monthly_usd += float(row["amount"])
        elif row["kind"] == "ad_credits":
            if in_month:
                monthly_ad += float(row["amount"])
            if row["ts"][:10] == day:
                daily_ad += float(row["amount"])

    return {
        "department": department,
        "month": month,
        "day": day,
        "monthly_api_usd": round(monthly_usd, 4),
        "monthly_ad_credits": round(monthly_ad, 2),
        "daily_ad_credits": round(daily_ad, 2),
    }


def record_spend(
    department: str,
    kind: str,
    amount: float,
    note: str = "",
    *,
    event_id: int | None = None,
    db_path: str | Path | None = None,
) -> dict[str, Any]:
    if kind not in ("api_usd", "ad_credits"):
        raise ValueError(f"unknown spend kind: {kind}")
    if amount < 0:
        raise ValueError("spend amount must be non-negative")
    conn = connect(db_path)
    try:
        with conn:
            conn.execute(
                "INSERT INTO spend (ts, department, kind, amount, note, event_id) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (utc_now(), department, kind, float(amount), note or None, event_id),
            )
    finally:
        conn.close()
    return spend_totals(department, db_path=db_path)


def request_approval(
    department: str,
    action: str,
    summary: str,
    *,
    requested_by: str = "lead",
    db_path: str | Path | None = None,
    md_path: str | Path | None = None,
) -> dict[str, Any]:
    token = secrets.token_hex(8)
    conn = connect(db_path)
    try:
        with conn:
            cursor = conn.execute(
                "INSERT INTO approvals (ts_requested, department, action, summary, status, "
                "requested_by, token) VALUES (?, ?, ?, ?, 'pending', ?, ?)",
                (utc_now(), department, action, summary, requested_by, token),
            )
            approval_id = int(cursor.lastrowid)
    finally:
        conn.close()

    log_event(
        "approval_requested",
        summary,
        actor=requested_by,
        department=department,
        payload={"approval_id": approval_id, "action": action},
        db_path=db_path,
        md_path=md_path,
    )
    return {
        "id": approval_id,
        "department": department,
        "action": action,
        "summary": summary,
        "status": "pending",
        "token": token,
    }


def _fetch_approval(approval_id: int, db_path: str | Path | None) -> dict[str, Any]:
    conn = connect(db_path)
    try:
        row = conn.execute(
            "SELECT * FROM approvals WHERE id = ?", (int(approval_id),)
        ).fetchone()
    finally:
        conn.close()
    if row is None:
        raise ApprovalError("not_found", f"approval {approval_id} does not exist")
    return dict(row)


def decide_approval(
    approval_id: int,
    decision: str,
    operator: str,
    token: str,
    *,
    db_path: str | Path | None = None,
    md_path: str | Path | None = None,
) -> dict[str, Any]:
    if decision not in ("approved", "rejected"):
        raise ApprovalError("bad_decision", "decision must be 'approved' or 'rejected'")
    row = _fetch_approval(approval_id, db_path)
    if row["status"] != "pending":
        raise ApprovalError("already_decided", f"approval {approval_id} is {row['status']}")
    if not secrets.compare_digest(str(row["token"]), str(token or "")):
        raise ApprovalError("bad_token", "token does not match the approval digest")
    if not operator or not operator.strip():
        raise ApprovalError("no_operator", "an operator name is required to decide")

    conn = connect(db_path)
    try:
        with conn:
            conn.execute(
                "UPDATE approvals SET status = ?, decided_by = ?, decided_ts = ? WHERE id = ?",
                (decision, operator.strip(), utc_now(), int(approval_id)),
            )
    finally:
        conn.close()

    log_event(
        "approval_" + decision,
        row["summary"],
        actor=operator.strip(),
        department=row["department"],
        payload={"approval_id": int(approval_id), "action": row["action"]},
        db_path=db_path,
        md_path=md_path,
    )
    return _fetch_approval(approval_id, db_path)


def claim_approval(
    approval_id: int,
    department: str,
    action: str,
    token: str,
    *,
    operator: str | None = None,
    db_path: str | Path | None = None,
    md_path: str | Path | None = None,
) -> dict[str, Any]:
    """Consume an approved token exactly once for its department and action."""
    row = _fetch_approval(approval_id, db_path)
    if row["status"] != "approved":
        raise ApprovalError("not_approved", f"approval {approval_id} is {row['status']}")
    if not secrets.compare_digest(str(row["token"]), str(token or "")):
        raise ApprovalError("bad_token", "token does not match the approval digest")
    if row["department"] != department or row["action"] != action:
        raise ApprovalError(
            "scope_mismatch",
            f"approval {approval_id} is for {row['department']}/{row['action']}, "
            f"not {department}/{action}",
        )

    conn = connect(db_path)
    try:
        with conn:
            cursor = conn.execute(
                "UPDATE approvals SET status = 'consumed', consumed_ts = ? "
                "WHERE id = ? AND status = 'approved'",
                (utc_now(), int(approval_id)),
            )
            if cursor.rowcount != 1:
                raise ApprovalError("already_consumed", "approval was consumed concurrently")
    finally:
        conn.close()

    log_event(
        "approval_consumed",
        row["summary"],
        actor=operator or "shield",
        department=department,
        payload={"approval_id": int(approval_id), "action": action},
        db_path=db_path,
        md_path=md_path,
    )
    return _fetch_approval(approval_id, db_path)


def list_approvals(*, db_path: str | Path | None = None) -> list[dict[str, Any]]:
    """Approvals still actionable: pending requests plus approved-but-unused tokens."""
    conn = connect(db_path)
    try:
        rows = conn.execute(
            "SELECT id, ts_requested, department, action, summary, status, requested_by "
            "FROM approvals WHERE status IN ('pending', 'approved') ORDER BY id ASC"
        ).fetchall()
    finally:
        conn.close()
    return [dict(row) for row in rows]
