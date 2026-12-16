"""Pass 2 round 8: pendingFit skips fit/attach/idle if the tool was already fitted."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau"


class PickaxePass2Round08Test(unittest.TestCase):
    def test_pending_fit_returns_when_already_fitted(self) -> None:
        code = CLIENT.read_text(encoding="utf-8")
        refresh = code[code.index("local function refresh()"):code.index("local function watch(char)")]
        cb = refresh[refresh.index("task.delay(0.5, function()"):]
        self.assertIn("pendingFit[tool] = nil\n\t\t\t\tif fitDone[tool] then\n\t\t\t\t\treturn\n\t\t\t\tend", cb)
        self.assertLess(cb.index("if fitDone[tool] then"), cb.index("fit(tool)"))
        self.assertLess(cb.index("if fitDone[tool] then"), cb.index("PickaxeSwing.attach"))


if __name__ == "__main__":
    unittest.main()
