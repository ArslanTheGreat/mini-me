"""Map audit pass 38 round 18: AreaLight.point ignores non-Instance parent."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/AreaLight.luau"
M = ROOT / "projects/hidden-gems/Server/AreaLight.luau"


class MapPass38Round18(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(parent) ~= "Instance" then\n\t\tparent = nil\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(parent) ~= "Instance" then\n\t\tparent = nil\n\tend'), s.rindex('local host = parent'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
