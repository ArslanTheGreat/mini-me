"""Journal behaviour: append-only enforcement, hash chain, approvals, spend totals."""

from __future__ import annotations

import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib import journal  # noqa: E402


class JournalTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / "ledger.db"
        self.md = Path(self.tmp.name) / "log.md"
        journal.init(self.db, self.md)

    def log(self, kind: str = "note", summary: str = "hello") -> dict:
        return journal.log_event(kind, summary, db_path=self.db, md_path=self.md)

    def test_events_are_hashed_and_chained(self) -> None:
        first = self.log("note", "first")
        second = self.log("note", "second")
        self.assertEqual(first["prev_hash"], "GENESIS")
        self.assertEqual(second["prev_hash"], first["hash"])
        self.assertTrue(journal.verify_chain(self.db)["ok"])

    def test_update_and_delete_are_rejected(self) -> None:
        self.log()
        conn = sqlite3.connect(self.db)
        try:
            with self.assertRaises(sqlite3.DatabaseError):
                conn.execute("UPDATE events SET summary = 'tampered'")
                conn.commit()
            with self.assertRaises(sqlite3.DatabaseError):
                conn.execute("DELETE FROM events")
                conn.commit()
        finally:
            conn.close()

    def test_verify_chain_detects_tampering(self) -> None:
        self.log("note", "original")
        self.log("note", "second")
        conn = sqlite3.connect(self.db)
        try:
            with conn:
                conn.execute("DROP TRIGGER events_append_only_update")
                conn.execute("UPDATE events SET summary = 'rewritten' WHERE id = 1")
        finally:
            conn.close()
        result = journal.verify_chain(self.db)
        self.assertFalse(result["ok"])
        self.assertEqual(result["broken_at"], 1)

    def test_markdown_mirror_receives_rows(self) -> None:
        self.log("note", "piped | summary")
        text = self.md.read_text(encoding="utf-8")
        self.assertIn("Append-only mirror", text)
        self.assertIn("piped \\| summary", text)

    def test_approval_lifecycle_and_single_use(self) -> None:
        request = journal.request_approval(
            "roblox", "ad_spend", "20 credits", db_path=self.db, md_path=self.md
        )
        decided = journal.decide_approval(
            request["id"], "approved", "operator", request["token"], db_path=self.db, md_path=self.md
        )
        self.assertEqual(decided["status"], "approved")

        claimed = journal.claim_approval(
            request["id"], "roblox", "ad_spend", request["token"], db_path=self.db, md_path=self.md
        )
        self.assertEqual(claimed["status"], "consumed")

        with self.assertRaises(journal.ApprovalError) as ctx:
            journal.claim_approval(
                request["id"], "roblox", "ad_spend", request["token"], db_path=self.db
            )
        self.assertEqual(ctx.exception.code, "not_approved")

    def test_approval_rejects_bad_token_and_scope(self) -> None:
        request = journal.request_approval(
            "roblox", "publish", "release", db_path=self.db, md_path=self.md
        )
        with self.assertRaises(journal.ApprovalError) as ctx:
            journal.decide_approval(request["id"], "approved", "operator", "wrong", db_path=self.db)
        self.assertEqual(ctx.exception.code, "bad_token")

        journal.decide_approval(
            request["id"], "approved", "operator", request["token"], db_path=self.db, md_path=self.md
        )
        with self.assertRaises(journal.ApprovalError) as ctx:
            journal.claim_approval(
                request["id"], "roblox", "ad_spend", request["token"], db_path=self.db
            )
        self.assertEqual(ctx.exception.code, "scope_mismatch")

    def test_spend_totals_split_by_kind_and_day(self) -> None:
        journal.record_spend("roblox", "api_usd", 1.5, db_path=self.db)
        journal.record_spend("roblox", "ad_credits", 20, db_path=self.db)
        journal.record_spend("clipping", "api_usd", 9.0, db_path=self.db)
        totals = journal.spend_totals("roblox", db_path=self.db)
        self.assertAlmostEqual(totals["monthly_api_usd"], 1.5)
        self.assertAlmostEqual(totals["monthly_ad_credits"], 20.0)
        self.assertAlmostEqual(totals["daily_ad_credits"], 20.0)


if __name__ == "__main__":
    unittest.main()
