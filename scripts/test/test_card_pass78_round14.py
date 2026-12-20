"""Pass 78 round 14: coverage checker works on a scratch copy of CardArtIds and has fallback helper."""
from __future__ import annotations
import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_scratch_copy_and_fallback_helper(self) -> None:
        mod = load_cover_module()
        self.assertTrue(hasattr(mod, "fallback_state"), "coverage checker must expose fallback_state")
        for girl in missing_girls()[:3]:
            state = mod.fallback_state(girl, parse_ids(BETA_IDS))
            self.assertEqual(state["artId"], 0)
            self.assertFalse(state["hasPicture"])
            self.assertEqual(state["artMode"], "drawn")
            self.assertIsNone(state["error"])
        state = mod.fallback_state("mica", parse_ids(BETA_IDS))
        self.assertNotEqual(state["artId"], 0)
        self.assertEqual(state["artMode"], "picture")
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            beta, mapd = copy_ids(tmp)
            result = run_cover(["--beta-ids", str(beta), "--map-ids", str(mapd)])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("CARD ART IDS CHECK: OK - 22/43 ids present, 21 draw the fallback", result.stdout)
            self.assertIn(f"NO ID {missing_girls()[0]}", result.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
