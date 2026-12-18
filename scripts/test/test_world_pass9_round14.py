"""World pass 9 round 14: DeepWellClient single pull rejects a malformed result before drawing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"


class T(unittest.TestCase):
    def test_single_pull_guards_result_shape(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("pull1.Activated:Connect(function()"):s.index("reveal.Activated:Connect(function()")]
            self.assertIn("if type(result.girl) ~= \"table\" or type(result.rank) ~= \"string\"", body, str(p))
            for field in ("name", "id", "role", "line"):
                self.assertIn(f'type(result.girl.{field}) ~= "string"', body, str(p))
            self.assertIn('type(result.pityAfter) ~= "table"', body, str(p))
            self.assertIn('costLabel.Text = "Try again in a moment"', body, str(p))
            self.assertLess(body.index('type(result.girl) ~= "table"'), body.index("nameLabel.Text = result.girl.name"), str(p))
            self.assertLess(body.index('type(result.pityAfter) ~= "table"'), body.index("nameLabel.Text = result.girl.name"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
