"""Shared pin helper for card look pass 16 round tests (TEST ONLY)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def check_pin(test, name, clean, before, after):
    body = ART.read_text(encoding="utf-8")
    test.assertIn(clean, body)
    test.assertIn(f'"{name}"', body)
    test.assertEqual(body.count(f'"{name}"'), 1)
    test.assertLess(body.index(before), body.index(clean))
    test.assertLess(body.index(clean), body.index(after))
    test.assertEqual(body.count("TextScaled = true"), 1)
    test.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))
