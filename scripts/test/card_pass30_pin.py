"""Shared pin helper for card look pass 30 round tests (TEST ONLY)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def check_pin(test, src, mapsrc, token, clean, before, after, extras=None):
    body = src.read_text(encoding="utf-8")
    test.assertIn(clean, body)
    for extra in extras or ():
        test.assertIn(extra, body)
    test.assertEqual(body.count(token), 1, token)
    test.assertLess(body.index(before), body.index(clean))
    test.assertLess(body.index(clean), body.index(after))
    test.assertEqual(src.read_text(encoding="utf-8"), mapsrc.read_text(encoding="utf-8"))
