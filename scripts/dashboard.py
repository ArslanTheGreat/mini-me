#!/usr/bin/env python3
"""Local operator dashboard (plan §2): caps, halts, approvals, latest digest.

Stdlib only, so there is no install step. It binds 127.0.0.1 and refuses to start without
a token. Every request needs `?token=...`; approvals additionally need the single-use
approval token printed by `lead.py request`.

    LEAD_DASHBOARD_TOKEN=$(python3 -c 'import secrets;print(secrets.token_urlsafe(24))') \\
        python3 scripts/dashboard.py --port 8787

Do not bind this to a public interface: it reads the journal and writes approval decisions.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import secrets
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from string import Template
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import env, journal, shield as shield_lib  # noqa: E402

DIGEST_DIR = ROOT / "digests"
RUNS_DIR = ROOT / "state" / "runs"
MAX_BODY = 10_000


def latest_digest() -> Path | None:
    if not DIGEST_DIR.is_dir():
        return None
    files = sorted(DIGEST_DIR.glob("*.md"))
    return files[-1] if files else None


class Dashboard:
    def __init__(
        self,
        token: str,
        *,
        rules_path: str | None = None,
        db_path: str | None = None,
        md_path: str | None = None,
        halt_dir: str | None = None,
        runs_dir: str | None = None,
    ) -> None:
        self.token = token
        self.db_path = db_path
        self.md_path = md_path
        # Runs live in state/runs (overnight) and state/pipeline/runs (pipeline); show both.
        self.runs_dirs = (
            [Path(runs_dir)]
            if runs_dir
            else [RUNS_DIR, ROOT / "state" / "pipeline" / "runs"]
        )
        journal.init(db_path, md_path)
        self.shield = shield_lib.Shield(
            rules_path, db_path=db_path, md_path=md_path, halt_dir=halt_dir
        )

    def authorised(self, supplied: str | None) -> bool:
        return bool(supplied) and secrets.compare_digest(str(supplied), self.token)

    def runs(self, limit: int = 15) -> list[dict[str, Any]]:
        """Per-run model spend from the saved run state, newest first.

        `usage` is what the runner estimated per route and booked to the spend ledger, so the
        total here is the run's own cost, not the department's month-to-date figure.
        """
        files = [
            path
            for directory in self.runs_dirs
            if directory.is_dir()
            for path in directory.glob("*.json")
        ]
        files = sorted(files, key=lambda path: path.stat().st_mtime, reverse=True)[:limit]
        rows: list[dict[str, Any]] = []
        for path in files:
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if not isinstance(data, dict):
                continue
            usage = {
                str(name): row
                for name, row in (data.get("usage") or {}).items()
                if isinstance(row, dict)
            }
            tasks = [row for row in (data.get("tasks") or []) if isinstance(row, dict)]
            rows.append(
                {
                    "run_id": str(data.get("run_id") or path.stem),
                    "department": str(data.get("department") or "-"),
                    "status": str(data.get("status") or "unknown"),
                    "dry_run": bool(data.get("dry_run")),
                    "tasks_done": sum(1 for row in tasks if row.get("status") == "done"),
                    "tasks": len(tasks),
                    "calls": sum(int(row.get("calls", 0)) for row in usage.values()),
                    "usd": round(sum(float(row.get("usd", 0.0)) for row in usage.values()), 6),
                    "tiers": {
                        name: {"calls": int(row.get("calls", 0)), "usd": float(row.get("usd", 0.0))}
                        for name, row in usage.items()
                    },
                }
            )
        return rows

    def status(self) -> dict[str, Any]:
        departments = []
        for name in self.shield.departments():
            spend = self.shield.spend_summary(name)
            departments.append(
                {
                    "name": name,
                    "halted": spend["halted"],
                    "simulation_only": spend["simulation_only"],
                    "api_usd": spend["monthly_api_usd"],
                    "api_cap": spend["monthly_api_usd_cap"],
                    "ad_month": spend["monthly_ad_credits"],
                    "ad_month_cap": spend["monthly_ad_credit_cap"],
                    "ad_day": spend["daily_ad_credits"],
                    "ad_day_cap": spend["daily_ad_credit_cap"],
                }
            )
        digest = latest_digest()
        return {
            "mode": self.shield.rules.get("mode", "unknown"),
            "departments": departments,
            "approvals": journal.list_approvals(db_path=self.db_path),
            "events": journal.tail(10, self.db_path),
            "chain": journal.verify_chain(self.db_path),
            "digest": digest.name if digest else None,
            "runs": self.runs(),
            "run_spend_total": round(sum(row["usd"] for row in self.runs()), 6),
        }


def _render(status: dict[str, Any], token: str, message: str = "") -> str:
    quoted = html.escape(token)
    rows = []
    for dept in status["departments"]:
        state = "HALTED" if dept["halted"] else ("simulation" if dept["simulation_only"] else "active")
        rows.append(
            "<tr><td>{}</td><td>${:.2f} / ${:.2f}</td><td>{} / {}</td>"
            "<td>{} / {}</td><td>{}</td></tr>".format(
                html.escape(dept["name"]),
                dept["api_usd"],
                dept["api_cap"],
                dept["ad_month"],
                dept["ad_month_cap"],
                dept["ad_day"],
                dept["ad_day_cap"],
                state,
            )
        )

    approvals = []
    for row in status["approvals"]:
        safe_id = int(row["id"])
        approvals.append(
            "<li>#{} {}/{} — {}{}<form method='post' action='/decide?token={}'>"
            "<input type='hidden' name='id' value='{}'>"
            "<input name='operator' placeholder='operator' required>"
            "<input name='approval_token' placeholder='approval token' required>"
            "<button name='decision' value='approved'>Approve</button>"
            "<button name='decision' value='rejected'>Reject</button>"
            "</form></li>".format(
                safe_id,
                html.escape(row["department"]),
                html.escape(row["action"]),
                html.escape(row["summary"]),
                "<br><em>{}</em>".format(html.escape(row["status"])) if row["status"] != "pending" else "",
                quoted,
                safe_id,
            )
        )
    if not approvals:
        approvals.append("<li>none</li>")

    events = "".join(
        "<li>#{} {} {} · {} · {}</li>".format(
            int(row["id"]),
            html.escape(str(row["ts"])),
            html.escape(str(row["department"] or "-")),
            html.escape(str(row["kind"])),
            html.escape(str(row["summary"])[:160]),
        )
        for row in status["events"]
    )
    run_rows = []
    for run in status["runs"]:
        tiers = " · ".join(
            f"{name} {int(row['calls'])}/\${float(row['usd']):.4f}"
            for name, row in sorted(run["tiers"].items())
        )
        run_rows.append(
            "<tr><td><code>{}</code><br><small>{}</small></td><td>{}</td><td>{}</td>"
            "<td>{} / {}</td><td>{}</td><td>${:.4f}</td></tr>".format(
                html.escape(run["run_id"]),
                html.escape(tiers or "no model calls"),
                html.escape(run["department"]),
                html.escape(run["status"]),
                run["tasks_done"],
                run["tasks"],
                run["calls"],
                run["usd"],
            )
        )
    if not run_rows:
        run_rows.append("<tr><td colspan='6'>no runs yet</td></tr>")

    chain = "ok" if status["chain"]["ok"] else "BROKEN"
    digest_link = (
        "<p><a href='/digest?token={}'>latest digest: {}</a></p>".format(
            quoted, html.escape(str(status["digest"]))
        )
        if status["digest"]
        else "<p>no digest yet</p>"
    )
    note = "<p class='msg'>{}</p>".format(html.escape(message)) if message else ""

    return Template("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Lead HQ</title>
<style>
body{font:14px/1.5 ui-sans-serif,system-ui,sans-serif;margin:2rem;max-width:60rem;color:#1b1b1b}
table{border-collapse:collapse;width:100%;margin:.5rem 0 1.5rem}
th,td{text-align:left;padding:.35rem .5rem;border-bottom:1px solid #ddd}
th{font-weight:600;color:#444}code{background:#f2f2f2;padding:.1rem .25rem}
form{display:inline-block;margin:.35rem 0}input{padding:.25rem;margin-right:.25rem}
button{padding:.3rem .6rem;margin-right:.25rem;cursor:pointer}
.msg{background:#eef6ee;padding:.5rem .75rem;border-left:3px solid #3a7d44}
ul{padding-left:1.1rem}
</style></head><body>
<h1>Lead HQ</h1>
<p>mode <code>$mode</code> · chain <strong>$chain</strong> · $digest</p>
$note
<h2>Departments</h2>
<table><tr><th>department</th><th>API $$ / month</th><th>ad credits / month</th>
<th>ad credits / day</th><th>state</th></tr>$rows</table>
<h2>Approvals</h2><ul>$approvals</ul>
<h2>Runs — model spend per run</h2>
<table><tr><th>run</th><th>department</th><th>status</th><th>tasks</th><th>calls</th>
<th>est. USD</th></tr>$run_rows</table>
<p>Total across listed runs: <strong>$$$run_total</strong> — estimates booked to the spend
ledger, not invoices.</p>
<h2>Recent events</h2><ul>$events</ul>
</body></html>""").substitute(
        mode=html.escape(str(status["mode"])),
        chain=chain,
        digest=digest_link,
        note=note,
        rows="".join(rows),
        approvals="".join(approvals),
        run_rows="".join(run_rows),
        run_total="{:.4f}".format(status["run_spend_total"]),
        events=events,
    )


def make_handler(dashboard: Dashboard):
    class Handler(BaseHTTPRequestHandler):
        server_version = "LeadHQ/1.0"

        def log_message(self, *args: Any) -> None:  # keep the console quiet
            return

        def _token(self, query: dict[str, list[str]]) -> str | None:
            supplied = (query.get("token") or [None])[0]
            return supplied or self.headers.get("X-Dashboard-Token")

        def _send(self, code: int, body: str, content_type: str = "text/html; charset=utf-8") -> None:
            payload = body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(payload)

        def do_GET(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            query = urllib.parse.parse_qs(parsed.query)
            if not dashboard.authorised(self._token(query)):
                self._send(403, "forbidden: append ?token=<dashboard token>")
                return
            if parsed.path == "/api/status":
                self._send(200, json.dumps(dashboard.status(), indent=2), "application/json")
                return
            if parsed.path == "/api/runs":
                payload = {
                    "runs": dashboard.runs(),
                    "run_spend_total": round(
                        sum(row["usd"] for row in dashboard.runs()), 6
                    ),
                }
                self._send(200, json.dumps(payload, indent=2), "application/json")
                return
            if parsed.path == "/digest":
                digest = latest_digest()
                self._send(
                    200,
                    digest.read_text(encoding="utf-8") if digest else "no digest yet",
                    "text/plain; charset=utf-8",
                )
                return
            message = (query.get("msg") or [""])[0]
            self._send(200, _render(dashboard.status(), dashboard.token, message))

        def do_POST(self) -> None:
            parsed = urllib.parse.urlparse(self.path)
            query = urllib.parse.parse_qs(parsed.query)
            if not dashboard.authorised(self._token(query)):
                self._send(403, "forbidden")
                return
            if parsed.path != "/decide":
                self._send(404, "not found")
                return
            length = int(self.headers.get("Content-Length") or 0)
            if length <= 0 or length > MAX_BODY:
                self._send(400, "bad request body")
                return
            form = urllib.parse.parse_qs(self.rfile.read(length).decode("utf-8", "replace"))
            try:
                approval_id = int((form.get("id") or [""])[0])
                decision = (form.get("decision") or [""])[0]
                operator = (form.get("operator") or [""])[0].strip()
                approval_token = (form.get("approval_token") or [""])[0]
                if decision not in ("approved", "rejected"):
                    raise ValueError("decision must be approved or rejected")
                journal.decide_approval(
                    approval_id,
                    decision,
                    operator,
                    approval_token,
                    db_path=dashboard.db_path,
                    md_path=dashboard.md_path,
                )
            except (ValueError, journal.ApprovalError) as exc:
                self._send(400, f"refused: {exc}")
                return
            target = "/?token={}&msg={}".format(
                urllib.parse.quote(dashboard.token),
                urllib.parse.quote(f"approval #{approval_id} {decision}"),
            )
            self.send_response(303)
            self.send_header("Location", target)
            self.end_headers()

    return Handler


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="dashboard", description="Local Lead HQ dashboard")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8787)
    parser.add_argument("--token", default=os.environ.get("LEAD_DASHBOARD_TOKEN", ""))
    parser.add_argument("--rules", help="override shield rules path")
    parser.add_argument("--db", help="override ledger database path")
    parser.add_argument("--md", help="override Markdown mirror path")
    parser.add_argument("--halt-dir", help="override halt-marker directory")
    parser.add_argument("--runs-dir", help="override saved-run directory")
    args = parser.parse_args(argv)

    if not args.token:
        print(
            "refusing to start without a token: set LEAD_DASHBOARD_TOKEN or pass --token",
            file=sys.stderr,
        )
        return 2
    if args.host not in ("127.0.0.1", "localhost", "::1"):
        print(f"refusing to bind {args.host}: this dashboard is localhost-only", file=sys.stderr)
        return 2

    dashboard = Dashboard(
        args.token,
        rules_path=args.rules,
        db_path=args.db,
        md_path=args.md,
        halt_dir=args.halt_dir,
        runs_dir=args.runs_dir,
    )
    server = ThreadingHTTPServer((args.host, args.port), make_handler(dashboard))
    print(f"Lead HQ on http://{args.host}:{args.port}/ (token required)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    env.load()
    raise SystemExit(main())
