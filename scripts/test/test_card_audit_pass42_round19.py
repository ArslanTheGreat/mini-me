"""Card audit pass 42 round 19: server remote handlers wrap state, party and mode in pcall with safe fallback."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import SERVER, MAP_SERVER, read


class T(unittest.TestCase):
    def test_remote_handlers_pcall_guarded(self) -> None:
        for path in (SERVER, MAP_SERVER):
            with self.subTest(file=path.parent.parent.name):
                src = read(path)
                start = src[src.index("function Cards.start()"):src.index("local hid = hideGirlModels()")]
                self.assertIn("local function failedState(line: string)", start)
                self.assertIn("ok = false,\n\t\tline = line,", start)
                for marker, fallback in (
                    ('stateFn.OnServerInvoke = function(player)', "return failedState(\"Cards state failed.\")"),
                    ('partyFn.OnServerInvoke = function(player, list)', "return failedState(\"Cards party failed.\")"),
                    ('modeFn.OnServerInvoke = function(player, girlId, mode)', "return failedState(\"Cards mode failed.\")"),
                ):
                    block = start[start.index(marker):]
                    self.assertIn("local ok, result = pcall(function()", block, marker)
                    self.assertIn("if ok and type(result) == \"table\" then", block, marker)
                    self.assertIn(fallback, block, marker)
                self.assertIn("s.ok = partyOk\n\t\t\ts.line = line", start)
                self.assertIn("s.ok = modeOk\n\t\t\ts.line = line", start)
                self.assertIn('return { girls = {}, party = {}, max = BOND_MAX, partyMax = PARTY_MAX, total = #Roster.all, counts = Roster.counts,', start)


if __name__ == "__main__":
    unittest.main(verbosity=2)
