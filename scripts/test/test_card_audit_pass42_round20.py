"""Card audit pass 42 round 20: server Studio hooks are pcall guarded and keep every hook name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import SERVER, MAP_SERVER, read


class T(unittest.TestCase):
    def test_studio_hook_pcall_wrapper(self) -> None:
        for path in (SERVER, MAP_SERVER):
            with self.subTest(file=path.parent.parent.name):
                src = read(path)
                block = src[src.index("local function hook(name, fn)"):src.index("hook(\"Bond\", function(girlId, amount, source)")]
                for token in (
                    "f.OnInvoke = function(...)",
                    "local ok, result = pcall(fn, ...)",
                    "if ok then\n\t\t\t\treturn result\n\t\t\tend",
                    'return "error: " .. tostring(result)',
                ):
                    self.assertIn(token, block, token)
                for hook_name in ("Bond", "Meet", "Party", "Mode", "State", "Table"):
                    self.assertIn('hook("%s", function(' % hook_name, src)
                self.assertLess(src.index("local function hook(name, fn)"), src.index('hook("Bond", function('))


if __name__ == "__main__":
    unittest.main(verbosity=2)
