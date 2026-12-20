"""Target 1 report names edge, root, geometry, lower level and route guard."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_report_target1(self) -> None:
        doc = report_text(self)
        for token in ("Target 1", "Great Tree", "edge", "root", "geometry", "lower level", "ROUTE_DROP_LIMIT", "4.5", "ROUTE_SIDE_STEP", "2.4", "routeGuardCFrame"):
            self.assertIn(token.lower(), doc.lower(), token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
