"""Pass 52 round 11: a brand-new profile starts with mica met and 42 girls not met."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import SERVER, CLIENT, MAP_CLIENT, read, mirror, complete_ok


class T(unittest.TestCase):
    def test_starter_mica_first_run(self) -> None:
        server = read(SERVER)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn('local STARTER = "mica"', server)
        self.assertIn("local met, bond, mode, revealed = { [STARTER] = true }, {}, {}, {}", server)
        self.assertIn("met[STARTER] = true", server)
        self.assertTrue(complete_ok(client), "Complete must require all 43 met")


if __name__ == "__main__":
    unittest.main(verbosity=2)
