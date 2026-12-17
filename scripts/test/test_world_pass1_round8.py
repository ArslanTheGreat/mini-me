"""World pass 1 round 8: DayCycle noon/daylight must stop washing the surface white."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class DayCycleBrightnessTest(unittest.TestCase):
    def test_daylight_rows_are_toned_down(self) -> None:
        src = read(BETA)
        rows = 0
        for line in src.splitlines():
            if "{ h =" not in line:
                continue
            h = float(re.search(r"h = ([0-9.]+)", line).group(1))
            if not (5.9 <= h <= 18.2):
                continue
            rows += 1
            b = float(re.search(r"\bb = ([0-9.]+)", line).group(1))
            exp = float(re.search(r"\bexp = ([0-9.]+)", line).group(1))
            den = float(re.search(r"\bden = ([0-9.]+)", line).group(1))
            haze = float(re.search(r"\bhaze = ([0-9.]+)", line).group(1))
            self.assertLessEqual(b, 1.80, f"h={h} brightness {b}")
            self.assertLessEqual(exp, 0.18, f"h={h} exposure {exp}")
            self.assertGreaterEqual(den, 0.24, f"h={h} density {den}")
            self.assertGreaterEqual(haze, 1.8, f"h={h} haze {haze}")
            for key, ceiling in (("top", 238), ("out", 172), ("fog", 155), ("atmo", 200), ("decay", 130)):
                m = re.search(rf"\b{key} = \{{ (\d+), (\d+), (\d+) \}}", line)
                self.assertIsNotNone(m, f"h={h} missing {key}")
                self.assertLessEqual(max(int(v) for v in m.groups()), ceiling, f"h={h} {key} too bright")
        self.assertGreaterEqual(rows, 5)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
