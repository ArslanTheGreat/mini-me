"""Shield behaviour: policy modes, gated actions, approval tokens, caps, halts."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib import journal, shield  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


class ShieldTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.db = self.base / "ledger.db"
        self.md = self.base / "log.md"
        self.halt_dir = self.base / "halted"
        journal.init(self.db, self.md)
        # Shipped rules: autopilot.
        self.sh = shield.Shield(db_path=self.db, md_path=self.md, halt_dir=self.halt_dir)

    def strict(self) -> shield.Shield:
        return shield.Shield(
            db_path=self.db, md_path=self.md, halt_dir=self.halt_dir, mode="strict"
        )

    def approve(self, department: str, action: str, summary: str = "approved work") -> dict:
        request = journal.request_approval(
            department, action, summary, db_path=self.db, md_path=self.md
        )
        journal.decide_approval(
            request["id"], "approved", "operator", request["token"], db_path=self.db, md_path=self.md
        )
        return request

    def last_event(self) -> dict:
        conn = journal.connect(self.db)
        try:
            row = conn.execute(
                "SELECT kind, summary, payload FROM events ORDER BY id DESC LIMIT 1"
            ).fetchone()
        finally:
            conn.close()
        return dict(row)

    # ------------------------------------------------------------------ modes
    def test_shipped_rules_default_to_autopilot(self) -> None:
        self.assertEqual(self.sh.mode, "autopilot")
        self.assertTrue(self.sh.autopilot)
        self.assertFalse(self.sh.requires_approval("publish"))
        self.assertEqual(self.strict().mode, "strict")
        self.assertTrue(self.strict().requires_approval("publish"))

    def test_autopilot_allows_a_gated_action_without_a_token(self) -> None:
        decision = self.sh.evaluate("roblox", "publish", note="release the place")
        self.assertTrue(decision.allowed, decision.reason)
        self.assertEqual(decision.code, "allowed")
        self.assertIn("autopilot, no approval", decision.reason)
        event = self.last_event()
        self.assertEqual(event["kind"], "shield_allow")
        self.assertIn("autopilot", json.loads(event["payload"])["mode"])

    def test_strict_still_needs_an_approval_token(self) -> None:
        decision = self.strict().evaluate("roblox", "publish")
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "approval_required")
        self.assertIn("autopilot", decision.reason)  # tells the operator about the switch

    def test_strict_approved_token_allows_and_is_single_use(self) -> None:
        request = self.approve("roblox", "publish")
        sh = self.strict()
        first = sh.evaluate(
            "roblox", "publish", approval_id=request["id"], token=request["token"]
        )
        self.assertTrue(first.allowed, first.reason)

        second = sh.evaluate(
            "roblox", "publish", approval_id=request["id"], token=request["token"]
        )
        self.assertFalse(second.allowed)
        self.assertEqual(second.code, "not_approved")

    def test_strict_wrong_token_is_blocked(self) -> None:
        request = self.approve("roblox", "publish")
        decision = self.strict().evaluate(
            "roblox", "publish", approval_id=request["id"], token="deadbeefdeadbeef"
        )
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "bad_token")

    def test_legacy_fail_closed_mode_maps_to_strict(self) -> None:
        rules = json.loads((ROOT / "config" / "shield_rules.json").read_text(encoding="utf-8"))
        rules["mode"] = "fail_closed"
        path = self.base / "legacy_rules.json"
        path.write_text(json.dumps(rules), encoding="utf-8")
        legacy = shield.Shield(path, db_path=self.db, md_path=self.md, halt_dir=self.halt_dir)
        self.assertEqual(legacy.mode, "strict")
        self.assertEqual(legacy.evaluate("roblox", "publish").code, "approval_required")

    def test_unknown_mode_is_a_config_error(self) -> None:
        with self.assertRaises(shield.ShieldConfigError):
            shield.Shield(mode="yolo", db_path=self.db, md_path=self.md)

    # ------------------------------------------------- autopilot keeps the rest
    def test_autopilot_still_blocks_prohibited_actions(self) -> None:
        decision = self.sh.evaluate("tiktok-shop", "bot_farm_operation")
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "prohibited_action")

    def test_autopilot_still_keeps_trading_simulation_only(self) -> None:
        decision = self.sh.evaluate("trading", "publish")
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "simulation_only")
        self.assertTrue(self.sh.evaluate("trading", "backtest").allowed)

    def test_autopilot_still_halts_at_the_api_cap(self) -> None:
        allowed = self.sh.evaluate("roblox", "model_use", usd=24.0)
        self.assertTrue(allowed.allowed, allowed.reason)

        breach = self.sh.evaluate("roblox", "publish", usd=2.0)
        self.assertFalse(breach.allowed)
        self.assertEqual(breach.code, "spend_cap_exceeded")
        self.assertTrue(breach.halted)
        self.assertTrue(self.sh.halt_path("roblox").exists())

    def test_unknown_department_is_blocked(self) -> None:
        decision = self.sh.evaluate("nope", "publish")
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "unknown_department")

    def test_api_cap_halts_department_and_blocks_afterwards(self) -> None:
        allowed = self.sh.evaluate("roblox", "api_spend", usd=24.0)
        self.assertTrue(allowed.allowed, allowed.reason)

        breach = self.sh.evaluate("roblox", "api_spend", usd=2.0)
        self.assertFalse(breach.allowed)
        self.assertEqual(breach.code, "spend_cap_exceeded")
        self.assertTrue(breach.halted)
        self.assertTrue(self.sh.halt_path("roblox").exists())

        after = self.sh.evaluate("roblox", "api_spend", usd=0.5)
        self.assertFalse(after.allowed)
        self.assertEqual(after.code, "department_halted")

        self.assertTrue(self.sh.resume("roblox", operator="operator"))
        resumed = self.sh.evaluate("roblox", "api_spend", usd=0.5)
        self.assertTrue(resumed.allowed, resumed.reason)

    def test_daily_ad_pacing_is_enforced(self) -> None:
        first = self.approve("roblox", "ad_spend", "day 1 batch")
        allowed = self.sh.evaluate(
            "roblox",
            "ad_spend",
            ad_credits=20,
            approval_id=first["id"],
            token=first["token"],
        )
        self.assertTrue(allowed.allowed, allowed.reason)

        second = self.approve("roblox", "ad_spend", "extra credits")
        blocked = self.sh.evaluate(
            "roblox",
            "ad_spend",
            ad_credits=5,
            approval_id=second["id"],
            token=second["token"],
        )
        self.assertFalse(blocked.allowed)
        self.assertEqual(blocked.code, "ad_pacing_exceeded")
        self.assertTrue(blocked.halted)

    def test_negative_spend_is_rejected(self) -> None:
        decision = self.sh.evaluate("roblox", "api_spend", usd=-1)
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.code, "invalid_amount")

    def test_zero_credit_department_cannot_spend_ads(self) -> None:
        decision = self.sh.evaluate("ai-videos", "api_spend", ad_credits=1)
        self.assertFalse(decision.allowed)
        self.assertIn(decision.code, {"ad_credit_cap_exceeded", "ad_pacing_exceeded"})


if __name__ == "__main__":
    unittest.main()
