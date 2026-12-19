"""World pass 9 round 10: AreaLight start is idempotent and sets started after check."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "AreaLight.luau"


class T(unittest.TestCase):
    def test_start_guards_repeat_and_marks_after_check(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            before = s[:s.index("function Light.start()")]
            self.assertIn("local started = false", before, str(p))
            body = s[s.index("function Light.start()"):s.index("-- every rig light must sit near a floor")]
            self.assertIn("if started then\n\t\treturn\n\tend", body, str(p))
            self.assertLess(body.index("if started then"), body.index('workspace:FindFirstChild("HG_AreaLight")'), str(p))
            self.assertIn("started = true", body, str(p))
            self.assertLess(body.index("Light.check()"), body.index("started = true"), str(p))
            self.assertLess(body.index("[Light] total lights"), body.index("started = true"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
