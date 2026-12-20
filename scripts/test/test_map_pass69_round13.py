import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "WORLD-MAP.md"
CAP = ROOT / "captures" / "map-audit-pass69"
CHECKER = ROOT / "scripts" / "test" / "world_map_check.py"

def read(path):
    return Path(path).read_text(encoding="utf-8") if Path(path).exists() else ""

def doc():
    return read(DOC)

def cap(name):
    return read(CAP / name)


class Pass69Round13(unittest.TestCase):
    def test_round_13(self):
        self.assertTrue(DOC.exists(), "doc missing")
        self.assertTrue(CHECKER.exists(), "checker missing")
        self.assertIn("0.14/0.11/0.08/0.05", doc())
        with tempfile.NamedTemporaryFile("w", suffix=".md", prefix="world-map-broken-", delete=False) as f:
            f.write(doc().replace("0.14/0.11/0.08/0.05", "0.99/0.11/0.08/0.05"))
            tmp = Path(f.name)
        try:
            r = subprocess.run([sys.executable, str(CHECKER), "--page", str(tmp)], cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, "checker accepted broken zone volume")
            self.assertNotIn("WORLD MAP CHECK OK", r.stdout)
        finally:
            tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
