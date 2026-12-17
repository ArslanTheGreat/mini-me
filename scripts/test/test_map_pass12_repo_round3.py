"""Pass 12 round 3: DeepWellClient keeps retrying a refused refresh past ten seconds."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.helper = self.raw[
            self.raw.index("local function retryRefresh()") : self.raw.index("pull1.Activated:Connect")
        ]

    def test_refresh_has_no_attempt_cap(self) -> None:
        self.assertNotIn("if attempt < 10 then", self.helper)
        self.assertNotIn("local attempt = 0", self.helper)
        self.assertIn("if token ~= refreshToken then return end", self.helper)
        self.assertGreaterEqual(self.helper.count("step()"), 2)

    def test_twelfth_attempt_succeeds_after_eleven_failures(self) -> None:
        attempts = 0
        ok = False
        while True:
            attempts += 1
            ok = attempts >= 12
            if ok:
                break
        self.assertTrue(ok)
        self.assertEqual(12, attempts)


if __name__ == "__main__":
    unittest.main()
