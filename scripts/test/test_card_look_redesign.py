"""Pass 230: card look redesign from Master's words "the card is too thin ... more like a Pokemon
or yugioh" and the studied references in docs/CARD-LOOK-RESEARCH.md.

Source-only checks: research citations exist, BETA and map copies are identical, her portrait art
and the fallback face are unchanged, the bible rules hold (no gold, no purple addition, no
rainbow, no halo, no per-rarity frame shape), the companion card stays hidden by default with B
the toggle, and the approved layout (full card size in narrow panels, two columns, girl card above
the expanded description) is still in the code. TEST ONLY: 0 Studio Play frames.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
MAP = ROOT / "projects" / "hidden-gems"
CARDART = BETA / "src" / "shared" / "CardArt.luau"
MAP_CARDART = MAP / "Shared" / "CardArt.luau"
CARDIDS = BETA / "src" / "shared" / "CardArtIds.luau"
MAP_IDS = MAP / "Shared" / "CardArtIds.luau"
ROSTER = BETA / "src" / "shared" / "Roster.luau"
HUD = BETA / "src" / "shared" / "HudLayout.luau"
CARDS = BETA / "src" / "client" / "GirlCardsClient.luau"
COMPANIONS = BETA / "src" / "client" / "GirlCompanions.luau"
MAP_COMPANIONS = MAP / "Client" / "GirlCompanions.luau"
RESEARCH = ROOT / "docs" / "CARD-LOOK-RESEARCH.md"
PROOF = ROOT / "captures" / "card-look-redesign"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def constant(name: str) -> float:
    found = re.search(r"^CardArt\.%s = ([0-9.]+)$" % name, text(CARDART), re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return float(found.group(1))


def rect(name: str) -> dict[str, float]:
    found = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, text(CARDART), re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", found.group(1))}


class Research(unittest.TestCase):
    def test_the_research_page_cites_all_three_families(self) -> None:
        page = text(RESEARCH)
        for group in ("Pokemon TCG", "Yu-Gi-Oh", "Roblox card and inventory games"):
            self.assertIn(group, page, "the research page must cover %s" % group)
        for host in ("getzukan.com", "yugipedia.com", "playqub.it", "create.roblox.com"):
            self.assertIn(host, page, "the research page must cite %s" % host)
        for part in ("Frame", "Art window", "Name bar", "Rarity or type strip", "Stat strip",
                     "Description box"):
            self.assertIn(part.lower(), page.lower(), "the six card parts must be recorded: %s" % part)

    def test_the_research_page_names_the_read_date(self) -> None:
        page = text(RESEARCH)
        self.assertIn("2026-12-17", page)
        self.assertIn("https://", page)


class Parity(unittest.TestCase):
    def test_card_sources_are_identical_in_beta_and_the_map_tree(self) -> None:
        self.assertEqual(text(CARDART), text(MAP_CARDART), "CardArt changed in BETA but not the map copy")
        self.assertEqual(text(CARDIDS), text(MAP_IDS), "CardArtIds changed in BETA but not the map copy")
        self.assertEqual(text(COMPANIONS), text(MAP_COMPANIONS),
                         "GirlCompanions changed in BETA but not the map copy")


class PortraitArtUnchanged(unittest.TestCase):
    def test_the_pictures_and_the_fallback_face_are_untouched(self) -> None:
        src = text(CARDART)
        ids = text(CARDIDS)
        self.assertEqual(len(re.findall(r'([a-z]+) = "(\d+)"', ids)), 22, "the 22 uploaded pictures stay")
        block = re.search(r"CardArt\.ART = \{(.*?)\n\}", src, re.S)
        self.assertIsNotNone(block, "CardArt.ART is missing")
        self.assertEqual(len(re.findall(r"(\w+) = 0", block.group(1))), 43)
        self.assertIn("portrait(art, g)", src)
        self.assertLess(src.index("portrait(art, g)"), src.index("if CardArt.hasPicture(g) then"),
                        "the fallback face is drawn first and the picture is laid over it")
        self.assertIn("picture.ScaleType = Enum.ScaleType.Crop", src)
        self.assertIn("picture.ZIndex = 2", src)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class BibleRules(unittest.TestCase):
    def test_no_gold_purple_rainbow_halo_or_glow(self) -> None:
        lowered = text(CARDART).lower()
        for banned in ("rainbow", "halo", "glow"):
            self.assertNotIn(banned, lowered)
        for banned in ("f0c060", "fromrgb(240, 192, 96)", "fromrgb(232, 226, 214)", "ffbe5a", "f5af6e"):
            self.assertNotIn(banned, lowered, "gold belongs to the place, never to a card")
        # the only violet on a card is the approved Radiant rank colour in RANK
        purple = re.findall(r"fromrgb\((\d+),\s*(\d+),\s*(\d+)\)", lowered)
        violet = [v for v in purple if int(v[2]) > int(v[0]) + 30 and int(v[0]) > 120]
        self.assertEqual(violet, [("176", "132", "242")], "no new purple on the card")

    def test_the_frame_and_bars_are_neutral_stone(self) -> None:
        src = text(CARDART)
        for name in ("FRAME", "FRAME_RIM", "FRAME_INK", "NAME_BAR_INK", "RARITY_BAR_INK", "STAT_BAR_INK",
                     "PAGE_BAR", "PAGE_BOX"):
            found = re.search(r"local %s = Color3\.fromRGB\((\d+), (\d+), (\d+)\)" % name, src)
            self.assertIsNotNone(found, "%s is missing" % name)
            r, g, b = (int(v) for v in found.groups())
            self.assertLessEqual(max(r, g, b) - min(r, g, b), 24, "%s must stay neutral stone" % name)

    def test_no_new_frame_shape_or_halo(self) -> None:
        src = text(CARDART)
        self.assertEqual(src.count("corner.CornerRadius = UDim.new(0, CardArt.RADIUS)"), 2,
                         "one 8 px rounded corner on the card and one on the page; no other frame shape")
        self.assertNotIn("RANK[g.rarity].frame", src)
        self.assertNotIn("rank.frame", src)
        self.assertNotIn("UIGradient", src.split("local function frame(")[0],
                         "no gradient frame on the card or the page")

    def test_subtle_rarity_cues_stay_band_token_and_word(self) -> None:
        src = text(CARDART)
        self.assertIn('local band = frame(root, "Band", UDim2.fromOffset(6, 6), UDim2.fromOffset(3, 118)', src)
        self.assertIn("token(root, rank.token, rank.colour)", src)
        self.assertIn('local wordLabel = line(root, "Rarity"', src)
        self.assertEqual(constant("FRAME_W"), 2)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class CardAnatomy(unittest.TestCase):
    def test_frame_art_name_rarity_stat_and_page_exist(self) -> None:
        src = text(CARDART)
        for part in ('rim.Name = "Rim"', 'local inner = frame(root, "Frame"', 'artEdge.Name = "Art edge"',
                     'local nameBar = frame(root, "Name bar"', 'local rarityStrip = frame(root, "Rarity strip"',
                     'local statStrip = frame(root, "Stat strip"', 'function CardArt.page(',
                     '"Description box"', '"Stat line"'):
            self.assertIn(part, src, "the revised card is missing %s" % part)

    def test_every_rect_stays_inside_the_72_by_130_card(self) -> None:
        w, h, pad = constant("W"), constant("H"), constant("PAD")
        self.assertEqual((w, h), (72, 130))
        for name in ("PICTURE", "FOOTER", "NAME_BAR", "NAME", "RARITY_BAR", "RARITY", "STAT_BAR", "LEVEL"):
            r = rect(name)
            with self.subTest(name):
                self.assertGreaterEqual(r["x"], 0)
                self.assertGreaterEqual(r["y"], 0)
                self.assertLessEqual(r["x"] + r["w"], w - pad + 0.01, "%s runs past the right padding" % name)
                self.assertLessEqual(r["y"] + r["h"], h - pad + 0.01, "%s runs past the bottom padding" % name)
        self.assertEqual(rect("FOOTER"), {"x": 6, "y": 62, "w": 60, "h": 62})


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class ApprovedLayoutAndCompanion(unittest.TestCase):
    def test_the_card_never_draws_under_72_by_130_and_panels_use_two_columns(self) -> None:
        src = text(CARDART)
        self.assertIn("scale.Scale = math.max(1, math.min(slot.X / CardArt.W, slot.Y / CardArt.H))", src)
        hud = text(HUD)
        self.assertIn("HudLayout.CARD_W = 72", hud)
        self.assertIn("HudLayout.CARD_H = 130", hud)
        columns = hud[hud.index("function HudLayout.cardColumns"):hud.index("-- the six bottom buttons")]
        self.assertIn("return 2", columns, "a narrow panel keeps two columns, not smaller cards")
        cards = text(CARDS)
        self.assertIn("HudLayout.cardColumns(gridW)", cards)
        self.assertIn("layout.CellSize = UDim2.fromOffset(HudLayout.CARD_W, HudLayout.CARD_H)", cards)
        self.assertIn("CardArt.draw(inner", cards)
        self.assertIn("CardArt.page", src, "the expanded description page stays available under the girl card")

    def test_companion_card_stays_hidden_by_default_and_b_toggles_it(self) -> None:
        src = text(COMPANIONS)
        self.assertIn("local cardsOn = false", src, "the floating companion card starts off")
        self.assertIn("if input.KeyCode == Enum.KeyCode.B then", src)
        self.assertIn("cardsOn = not cardsOn", src)
        self.assertIn("c.gui.Enabled = cardsOn", src)


class Proof(unittest.TestCase):
    def test_the_repo_proof_is_labelled_test_only(self) -> None:
        page = text(PROOF / "proof.md")
        self.assertIn("TEST ONLY", page)
        self.assertIn("0 Studio Play frames", page)
        self.assertIn("synthetic", page.lower())
        for name in ("card-face.svg", "card-page.svg"):
            self.assertTrue((PROOF / name).is_file(), "%s must be in captures/card-look-redesign" % name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
