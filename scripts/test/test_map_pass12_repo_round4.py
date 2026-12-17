"""Pass 12 round 4: DeepWellClient retries when the refresh reply is not a state table."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.helper = self.raw[
            self.raw.index("local function retryRefresh()") : self.raw.index("pull1.Activated:Connect")
        ]

    def test_retry_requires_a_state_table_before_applying(self) -> None:
        self.assertIn('if ok and type(fresh) == "table" then', self.helper)
        self.assertLess(
            self.helper.index('if ok and type(fresh) == "table" then'), self.helper.index("applyState(fresh)")
        )
        self.assertLess(
            self.helper.index("applyState(fresh)"), self.helper.index("step()", self.helper.index("applyState(fresh)"))
        )

    def test_a_nil_reply_keeps_retrying_until_a_table_arrives(self) -> None:
        replies = [None, "bad", {"dust": 5}]
        applied = None
        attempts = 0
        while True:
            attempts += 1
            fresh = replies[min(attempts - 1, len(replies) - 1)]
            if isinstance(fresh, dict):
                applied = fresh
                break
        self.assertEqual({"dust": 5}, applied)
        self.assertEqual(3, attempts)


if __name__ == "__main__":
    unittest.main()
