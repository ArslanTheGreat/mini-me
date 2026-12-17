"""Pass 3 round 20: collection grid uses the viewport width on first draw, plus the pass 3 static guard."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
CLIENT = BETA / "client" / "GirlCardsClient.luau"
COMPANIONS = BETA / "client" / "GirlCompanions.luau"
ART = BETA / "shared" / "CardArt.luau"


def card_files() -> list[tuple[Path, Path]]:
    return [
        (CLIENT, MAP / "Client" / "GirlCardsClient.luau"),
        (COMPANIONS, MAP / "Client" / "GirlCompanions.luau"),
        (ART, MAP / "Shared" / "CardArt.luau"),
    ]


class CardPass3Round20(unittest.TestCase):
    def test_grid_viewport_width_fallback(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        block = (
            "\t\t\tlocal camera = workspace.CurrentCamera\n"
            "\t\t\tlocal viewportW = (camera and camera.ViewportSize.X) or 0\n"
            "\t\t\tlocal gridW = math.max(scroll.AbsoluteSize.X, page.AbsoluteSize.X - 30, viewportW - HudLayout.MARGIN * 2 - 6)"
        )
        self.assertIn(block, body)
        self.assertIn("local cols = CardArt.columns(gridW, HudLayout.CARD_GAP)", body)
        self.assertLess(body.index(block), body.index("local cols = CardArt.columns(gridW, HudLayout.CARD_GAP)"))
        self.assertIn("workspace.CurrentCamera", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), (MAP / "Client" / "GirlCardsClient.luau").read_text(encoding="utf-8"))

    def test_pass3_static_polish_guard(self) -> None:
        for beta, mapped in card_files():
            body = beta.read_text(encoding="utf-8")
            self.assertEqual(body, mapped.read_text(encoding="utf-8"), str(beta))
            low = body.lower()
            for banned in ("rainbow", "halo", "glow"):
                self.assertNotIn(banned, low, f"{banned} in {beta.name}")
            self.assertNotIn("TweenService", body, beta.name)
            self.assertNotIn("TweenInfo", body, beta.name)
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body, beta.name)
            for line in body.splitlines():
                if "Enum.Font." in line and "BuilderSans" not in line:
                    self.fail(f"non BuilderSans font in {beta.name}: {line.strip()}")
        art = ART.read_text(encoding="utf-8")
        self.assertEqual(art.count("TextScaled = true"), 1)
        test_dir = ROOT / "scripts" / "test"
        for n in range(1, 21):
            self.assertTrue((test_dir / f"test_card_pass3_round{n:02d}.py").exists(), f"round {n} test")


if __name__ == "__main__":
    unittest.main(verbosity=2)
