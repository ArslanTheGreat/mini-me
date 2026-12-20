"""NPC pass 70 round 17: read-only hash guard, map copies and protected files."""
from __future__ import annotations
import hashlib, json, subprocess, unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round17(unittest.TestCase):
    def test_round17(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["open_count"], 0)
        self.assertTrue(all(v["identical"] for v in report["pairs"].values()))
        self.assertEqual(sum(1 for v in report["pairs"].values() if v["identical"]), 8)
        guard = json.loads((H.ROOT / "docs" / "HUD-READONLY-HASHES.json").read_text())
        files = guard["files"]
        self.assertEqual(len(files), 26)
        for rel, expected in files.items():
            actual = hashlib.sha256((H.ROOT / rel).read_bytes()).hexdigest()
            self.assertEqual(actual, expected, rel)
        protected = [
            "projects/hidden-gems-beta/src/client/Pickaxe.luau",
            "projects/hidden-gems-beta/src/client/Tools.luau",
            "projects/hidden-gems-beta/src/client/PickaxeJuice.luau",
            "projects/hidden-gems-beta/src/server/Tools.luau",
        ]
        for rel in protected:
            path = H.ROOT / rel
            if path.exists():
                run = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", rel],
                                     cwd=H.ROOT, capture_output=True, text=True)
                self.assertEqual(run.stdout.strip(), "", rel)

if __name__ == "__main__":
    unittest.main()
