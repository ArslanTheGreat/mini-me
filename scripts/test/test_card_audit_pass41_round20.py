"""Card audit pass 41 round 20: server persist rejects nil or bad player and reports success."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import SERVER, MAP_SERVER, read


class T(unittest.TestCase):
    def test_persist_player_guard_and_return(self) -> None:
        for path in (MAP_SERVER, SERVER):
            with self.subTest(file=path.name):
                src = read(path)
                block = src[src.index("local function persist(player)"):src.index("local revealEvent = nil")]
                self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn false\n\tend', block)
                self.assertIn("local _, Save = saved(player)", block)
                self.assertIn("Save.push(player)", block)
                self.assertIn("Save.save(player)", block)
                self.assertIn("return true", block)
                self.assertLess(block.index('if typeof(player) ~= "Instance"'), block.index("local _, Save = saved(player)"))
                helper = src[src.index("local function persist(player)"):src.index("local function persist(player)") + 220]
                for token in ("local _, Save = saved(player)", "if Save then", "Save.push(player)", "Save.save(player)"):
                    self.assertIn(token, helper)


if __name__ == "__main__":
    unittest.main(verbosity=2)
