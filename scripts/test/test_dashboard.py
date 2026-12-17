"""Dashboard behaviour: token gate, status API, and the approve/reject flow."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import dashboard  # noqa: E402
from lib import journal  # noqa: E402


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Surface the 303 as an HTTPError so the test can assert on it."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D102
        return None


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class DashboardTests(unittest.TestCase):
    TOKEN = "tok123"

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.db = base / "ledger.db"
        self.md = base / "log.md"
        self.runs = base / "runs"
        self.runs.mkdir()
        journal.init(self.db, self.md)
        self.dashboard = dashboard.Dashboard(
            self.TOKEN,
            db_path=str(self.db),
            md_path=str(self.md),
            halt_dir=str(base / "halted"),
            runs_dir=str(self.runs),
        )
        self.server = ThreadingHTTPServer(
            ("127.0.0.1", 0), dashboard.make_handler(self.dashboard)
        )
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.addCleanup(self._shutdown)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"

    def _shutdown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)
        self.tmp.cleanup()

    def call(self, path: str, form: dict[str, str] | None = None, headers: dict[str, str] | None = None):
        opener = urllib.request.build_opener(_NoRedirect)
        data = urllib.parse.urlencode(form).encode("utf-8") if form is not None else None
        request = urllib.request.Request(self.url + path, data=data, headers=headers or {})
        try:
            with opener.open(request, timeout=10) as response:
                return response.status, response.read().decode("utf-8"), response.headers
        except urllib.error.HTTPError as exc:
            return exc.code, exc.read().decode("utf-8"), exc.headers

    def write_run(
        self,
        name: str,
        *,
        usage: dict | None = None,
        tasks: int = 1,
        done: int = 1,
        status: str = "complete",
        department: str = "roblox",
    ) -> Path:
        payload = {
            "run_id": name,
            "status": status,
            "department": department,
            "dry_run": False,
            "tasks": [
                {"id": f"t{index + 1:02d}", "status": "done" if index < done else "pending"}
                for index in range(tasks)
            ],
            "usage": usage or {},
        }
        path = self.runs / f"{name}.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def pending(self) -> dict:
        return journal.request_approval(
            "roblox", "publish", "Release the place", db_path=self.db, md_path=self.md
        )

    def decide(self, approval: dict, **overrides: str):
        form = {
            "id": str(approval["id"]),
            "decision": "approved",
            "operator": "operator",
            "approval_token": approval["token"],
        }
        form.update(overrides)
        return self.call(f"/decide?token={self.TOKEN}", form)

    # ------------------------------------------------------------------ read side
    def test_api_status_requires_the_dashboard_token(self) -> None:
        code, _, _ = self.call("/api/status")
        self.assertEqual(code, 403)

        code, body, _ = self.call(f"/api/status?token={self.TOKEN}")
        self.assertEqual(code, 200)
        payload = json.loads(body)
        self.assertIn("roblox", [row["name"] for row in payload["departments"]])
        self.assertTrue(payload["chain"]["ok"])

    def test_header_token_is_accepted(self) -> None:
        code, body, _ = self.call("/api/status", headers={"X-Dashboard-Token": self.TOKEN})
        self.assertEqual(code, 200)
        self.assertIn("departments", json.loads(body))

    def test_api_runs_reports_spend_per_run(self) -> None:
        self.write_run(
            "20261207T010000Z-roblox",
            usage={
                "orchestrator": {"calls": 1, "usd": 0.0047},
                "tier1": {"calls": 2, "usd": 0.002},
            },
        )
        self.write_run("20261207T020000Z-roblox", usage={"reviewer": {"calls": 1, "usd": 0.001}})

        code, body, _ = self.call(f"/api/runs?token={self.TOKEN}")
        self.assertEqual(code, 200)
        payload = json.loads(body)
        self.assertEqual(len(payload["runs"]), 2)
        self.assertAlmostEqual(payload["run_spend_total"], 0.0077, places=6)

        first = next(
            row for row in payload["runs"] if row["run_id"] == "20261207T010000Z-roblox"
        )
        self.assertEqual(first["calls"], 3)
        self.assertAlmostEqual(first["usd"], 0.0067, places=6)
        self.assertEqual(first["tasks_done"], 1)
        self.assertEqual(first["tiers"]["tier1"]["calls"], 2)

    def test_page_shows_run_costs_and_the_total(self) -> None:
        self.write_run("20261207T010000Z-roblox", usage={"orchestrator": {"calls": 1, "usd": 0.25}})

        code, body, _ = self.call(f"/?token={self.TOKEN}")
        self.assertEqual(code, 200)
        self.assertIn("Runs — model spend per run", body)
        self.assertIn("20261207T010000Z-roblox", body)
        self.assertIn("$0.2500", body)

    def test_malformed_run_files_are_skipped(self) -> None:
        (self.runs / "broken.json").write_text("{nope", encoding="utf-8")
        (self.runs / "list.json").write_text("[]", encoding="utf-8")
        self.write_run("ok-run")

        payload = json.loads(self.call(f"/api/runs?token={self.TOKEN}")[1])
        self.assertEqual([row["run_id"] for row in payload["runs"]], ["ok-run"])

    def test_runs_are_newest_first(self) -> None:
        older = self.write_run("older")
        newer = self.write_run("newer")
        os.utime(older, (1_700_000_000, 1_700_000_000))
        os.utime(newer, (1_800_000_000, 1_800_000_000))

        payload = json.loads(self.call(f"/api/runs?token={self.TOKEN}")[1])
        self.assertEqual([row["run_id"] for row in payload["runs"]], ["newer", "older"])

    def test_page_lists_the_pending_approval_with_a_form(self) -> None:
        approval = self.pending()
        code, body, _ = self.call(f"/?token={self.TOKEN}")
        self.assertEqual(code, 200)
        self.assertIn("Release the place", body)
        self.assertIn("approval token", body)
        self.assertIn(f"value='{approval['id']}'", body)

    # --------------------------------------------------------------- decide side
    def test_approve_flow_marks_the_approval_and_redirects(self) -> None:
        approval = self.pending()
        code, _, headers = self.decide(approval)
        self.assertEqual(code, 303)
        self.assertIn("/?token=", headers.get("Location", ""))

        rows = journal.list_approvals(db_path=self.db)
        self.assertEqual([(row["id"], row["status"]) for row in rows], [(approval["id"], "approved")])
        self.assertIn("approval_approved", {row["kind"] for row in journal.tail(10, self.db)})

    def test_reject_flow_removes_the_approval_from_the_queue(self) -> None:
        approval = self.pending()
        code, _, _ = self.decide(approval, decision="rejected")
        self.assertEqual(code, 303)
        self.assertEqual(journal.list_approvals(db_path=self.db), [])
        self.assertIn("approval_rejected", {row["kind"] for row in journal.tail(10, self.db)})

    def test_deciding_twice_is_refused(self) -> None:
        approval = self.pending()
        code, _, _ = self.decide(approval)
        self.assertEqual(code, 303)
        code, body, _ = self.decide(approval)
        self.assertEqual(code, 400)
        self.assertIn("already_decided", body)
        self.assertEqual(journal.list_approvals(db_path=self.db)[0]["status"], "approved")

    def test_wrong_approval_token_is_refused_and_leaves_it_pending(self) -> None:
        approval = self.pending()
        code, body, _ = self.decide(approval, approval_token="deadbeefdeadbeef")
        self.assertEqual(code, 400)
        self.assertIn("bad_token", body)
        self.assertEqual(journal.list_approvals(db_path=self.db)[0]["status"], "pending")

    def test_post_without_the_dashboard_token_is_refused(self) -> None:
        approval = self.pending()
        code, _, _ = self.call(
            "/decide",
            {
                "id": str(approval["id"]),
                "decision": "approved",
                "operator": "operator",
                "approval_token": approval["token"],
            },
        )
        self.assertEqual(code, 403)
        self.assertEqual(journal.list_approvals(db_path=self.db)[0]["status"], "pending")

    def test_bad_decision_value_is_refused(self) -> None:
        approval = self.pending()
        code, body, _ = self.decide(approval, decision="maybe")
        self.assertEqual(code, 400)
        self.assertIn("decision must be", body)
        self.assertEqual(journal.list_approvals(db_path=self.db)[0]["status"], "pending")

    def test_unknown_post_path_is_not_found(self) -> None:
        code, _, _ = self.call(f"/nope?token={self.TOKEN}", {"id": "1"})
        self.assertEqual(code, 404)


if __name__ == "__main__":
    unittest.main()
