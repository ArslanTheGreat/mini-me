"""Pass 77 round 18: proof captures exist for fail-first, install modes, rollback and runtime."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_captures_and_readme(self) -> None:
        names = ("fail-first.log", "dry-run.log", "apply.log", "conflict.log", "rollback.log",
                 "runtime-proof.log", "status.log", "focused.log", "card-suite.log",
                 "proof-ledger.log", "queue.log", "merge-heading.log")
        for name in names:
            self.assertTrue((CAPTURES / name).is_file(), f"captures/card-audit-pass77/{name} must exist")
        self.assertTrue((CAPTURES / "README.md").is_file(), "captures/card-audit-pass77/README.md must exist")
        self.assertIn("CARD ART INSTALL: DRY RUN OK", capture("dry-run.log"))
        self.assertIn("CARD ART INSTALL: OK", capture("apply.log"))
        self.assertIn("rolled back", capture("rollback.log").lower())
        self.assertIn("hasPicture=true", capture("runtime-proof.log"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
