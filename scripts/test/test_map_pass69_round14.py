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


class Pass69Round14(unittest.TestCase):
    def test_round_14(self):
        self.assertTrue(CHECKER.exists(), "checker missing")
        self.assertIn("ZoneSoundscape.luau", doc())
        lines = doc().splitlines()
        out = []
        for line in lines:
            if line.startswith("| cinder |") and "ZoneSoundscape.luau" in line:
                line = "| cinder | wind | PickaxeSwing | bad | older docs |"
            out.append(line)
        with tempfile.NamedTemporaryFile("w", suffix=".md", prefix="world-map-nosource-", delete=False) as f:
            f.write("\n".join(out) + "\n")
            tmp = Path(f.name)
        try:
            r = subprocess.run([sys.executable, str(CHECKER), "--page", str(tmp)], cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, "checker accepted a row with no source")
        finally:
            tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
