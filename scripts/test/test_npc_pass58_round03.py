"""Pass 58 round 03: a third hint arriving inside the 3 second gap queues and never drops."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass58_helpers as H

class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair('Guidance'):
            s=H.text(p)
            for needle in (
                '-- Pass 58 target 1: a third hint arriving inside the gap queues behind the rest, never drops.',
                'if hintBusy[player] then',
                'table.insert(queue, text)\n\t\treturn\n\tend',
                'table.insert(queue, text)\n\tif not hintBusy[player] then',
            ):
                self.assertIn(needle,s,p)
if __name__ == "__main__":
    unittest.main()
