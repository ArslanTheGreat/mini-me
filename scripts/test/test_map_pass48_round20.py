"""Map audit pass 48 round 20: Carved sign looked interactable but had no front-side read prompt (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round20(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Clutter.luau').read_text(encoding='utf-8')
            for text in (
                'prompt.Name = "SignPrompt"',
                'prompt.ActionText = "Read"',
                'prompt.MaxActivationDistance = 7',
                'prompt.RequiresLineOfSight = true',
                'signBoard.CanQuery = true',
                'prompt.Parent = signBoard',
                'HG_SignRead',
            ):
                self.assertIn(text, s, 'Clutter.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'Clutter.luau/' + base.name)
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == '__main__':
    unittest.main()
