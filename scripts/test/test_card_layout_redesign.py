"""Card layout redesign: bigger wider card, top half portrait, bottom half data.

TEST ONLY: source checks, 0 Studio Play frames. Covers Master's card layout redesign order:
the floating shoulder card and the card view are bigger and wider, the top half is a clear
edge-to-edge portrait of the girl, and the bottom half holds her name and all of her data.
TEST ONLY proof frames live in captures/card-redesign/ and the report is docs/CARD-REDESIGN.md.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
MAP = ROOT / "projects" / "hidden-gems"
CARDART = BETA / "src" / "shared" / "CardArt.luau"
MAP_ART = MAP / "Shared" / "CardArt.luau"
CARDS = BETA / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = MAP / "Client" / "GirlCardsClient.luau"
COMPANIONS = BETA / "src" / "client" / "GirlCompanions.luau"
MAP_COMPANIONS = MAP / "Client" / "GirlCompanions.luau"
REPORT = ROOT / "docs" / "CARD-REDESIGN.md"
PROOF = ROOT / "captures" / "card-redesign"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def num(src: str, name: str) -> float:
    found = re.search(r"^(?:CardArt\.|local )%s = ([0-9.]+)$" % name, src, re.M)
    if not found:
        raise AssertionError("%s is missing" % name)
    return float(found.group(1))


def rect(src: str, name: str) -> dict[str, float]:
    found = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src, re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", found.group(1))}


class CardFaceRedesign(unittest.TestCase):
    def test_card_is_bigger_and_wider(self) -> None:
        src = read(CARDART)
        w, h = num(src, "W"), num(src, "H")
        self.assertEqual((w, h), (132, 200), "the pass 41 card is 132 x 200")
        self.assertGreater(w, 96, "wider than the old 96 px face")
        self.assertGreater(h, 152, "taller than the pass 39 132 x 152 face")
        self.assertLessEqual(w / h, 0.70, "vertical portrait card ratio")
        self.assertGreaterEqual(w / h, 0.62, "still a card, not a thin strip")

    def test_top_half_is_edge_to_edge_inside_the_frame(self) -> None:
        src = read(CARDART)
        w, h, frame = num(src, "W"), num(src, "H"), num(src, "FRAME_W")
        hero = rect(src, "HERO")
        data = rect(src, "DATA")
        self.assertEqual(hero, {"x": 2.0, "y": 2.0, "w": 128.0, "h": 112.0})
        self.assertEqual(data, {"x": 2.0, "y": 114.0, "w": 128.0, "h": 84.0})
        self.assertEqual(hero["x"], frame)
        self.assertEqual(hero["y"], frame)
        self.assertEqual(hero["x"] + hero["w"], w - frame, "hero spans inner width edge to edge")
        self.assertEqual(data["x"], frame)
        self.assertEqual(data["x"] + data["w"], w - frame, "data spans inner width edge to edge")
        self.assertEqual(hero["y"] + hero["h"], data["y"], "top half and bottom half meet")
        self.assertEqual(data["y"] + data["h"], h - frame, "data ends at the inner bottom edge")
        self.assertGreater(hero["h"], data["h"], "HERO owns the larger top portion")
        self.assertAlmostEqual(hero["h"] / h, 0.56, delta=0.03)
        self.assertAlmostEqual(data["h"] / h, 0.42, delta=0.03)

    def test_top_half_draws_the_big_portrait_and_picture(self) -> None:
        src = read(CARDART)
        self.assertIn("local function heroPortrait(parent, g)", src)
        self.assertIn('local stage = frame(parent, "Hero stage", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), clothOf(g))', src)
        self.assertIn('local head = frame(stage, "Hero head", UDim2.fromScale(0.17, 0.08), UDim2.fromScale(0.66, 0.86), clothOf(g))', src)
        for part in ('"Hero shoulders"', '"Hero collar"', '"Hero hair back"', '"Hero face"', '"Hero hair fringe"',
                     '"Hero eye"', '"Hero brow"', '"Hero mouth"'):
            self.assertIn(part, src, "the big portrait is missing %s" % part)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        self.assertIn('local cover = frame(root, "Redesign", UDim2.fromOffset(0, 0), UDim2.fromOffset(CardArt.W, CardArt.H), FRAME)', draw)
        self.assertIn('local hero = frame(cover, "Hero", UDim2.fromOffset(CardArt.HERO.x, CardArt.HERO.y),', draw)
        self.assertIn("UDim2.fromOffset(CardArt.HERO.w, CardArt.HERO.h), clothOf(g))", draw)
        self.assertIn("hero.ClipsDescendants = true", draw)
        self.assertIn("heroPortrait(hero, g)", draw)
        self.assertIn('picture.Name = "Hero picture"', draw)
        self.assertIn("picture.Position = UDim2.fromScale(0, 0)", draw)
        self.assertIn("picture.Size = UDim2.fromScale(1, 1.08)", draw)
        self.assertIn("picture.ScaleType = Enum.ScaleType.Crop", draw)
        self.assertIn("picture.Parent = hero", draw)
        self.assertIn("portrait(art, g)", draw, "the old fallback portrait stays for the hidden layer")
        self.assertLess(draw.index("portrait(art, g)"), draw.index("heroPortrait(hero, g)"))

    def test_bottom_half_holds_name_and_all_the_data(self) -> None:
        src = read(CARDART)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        self.assertIn('local data = frame(cover, "Data", UDim2.fromOffset(CardArt.DATA.x, CardArt.DATA.y),', draw)
        self.assertIn("UDim2.fromOffset(CardArt.DATA.w, CardArt.DATA.h), FOOTER_INK)", draw)
        self.assertIn('local dataTop = frame(cover, "Data accent", UDim2.fromOffset(CardArt.DATA.x, CardArt.DATA.y),', draw)
        self.assertIn('local heroName = line(data, "Hero name", 10, 3, 84, 32, getHeroNameSize(displayName), Enum.Font.BuilderSansBold, PAPER, displayName)', draw)
        self.assertIn('local heroRarity = line(data, "Hero rarity", 10, 36, 62, 13, CardArt.LINE_SIZE, Enum.Font.BuilderSans, rank.colour, word)', draw)
        self.assertIn('local heroRank = line(data, "Hero rank", 98, 4, 20, 20, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, rank.colour, rank.rank, true)', draw)
        self.assertIn('local heroToken = frame(data, "Hero token", UDim2.fromOffset(105, 26), UDim2.fromOffset(10, 10), rank.colour)', draw)
        self.assertIn('local heroAbility = line(data, "Hero ability", 10, 54, 108, 13, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, PAPER, attackName)', draw)
        self.assertIn('local heroStats = line(data, "Hero stats", 10, 69, 108, 13, CardArt.LINE_SIZE, Enum.Font.BuilderSansExtraBold, LINE_INK, statText(level, bondPercent))', draw)
        for old in ('line(root, "Name"', 'line(root, "Rarity"', 'line(root, "Ability"', 'line(root, "Stats"'):
            self.assertIn(old, draw, "existing data element must stay in the source: %s" % old)

    def test_cover_sits_above_the_old_face_and_veil_covers_everything(self) -> None:
        src = read(CARDART)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        self.assertIn("cover.ZIndex = 20", draw)
        self.assertIn("cover.ClipsDescendants = true", draw)
        self.assertLess(draw.index('local veil = frame(root, "Not met"'), draw.index('local cover = frame(root, "Redesign"'))
        self.assertIn('local coverVeil = frame(cover, "Redesign veil", UDim2.fromOffset(0, 0), UDim2.fromOffset(CardArt.W, CardArt.H), Color3.fromRGB(12, 10, 14))', draw)
        self.assertIn("coverVeil.ZIndex = 28", draw)
        self.assertIn('line(coverVeil, "Redesign tag", 0, 24, CardArt.W, 18,', draw)
        self.assertIn('line(coverVeil, "Redesign where", 0, 42, CardArt.W, 18,', draw)


class CardViewRedesign(unittest.TestCase):
    def metrics(self, view_w: int, view_h: int) -> dict[str, float]:
        src = read(CARDS)
        art = read(CARDART)
        max_w = num(src, "DETAIL_MAX_W")
        max_h = num(src, "DETAIL_MAX_H")
        margin = num(src, "DETAIL_MARGIN")
        pad = num(src, "DETAIL_PAD")
        gap = num(src, "DETAIL_GAP")
        card_max = num(src, "DETAIL_CARD_MAX")
        page_min = num(src, "DETAIL_PAGE_MIN")
        page_max = num(src, "DETAIL_PAGE_MAX")
        card_w = num(art, "W")
        card_h = num(art, "H")
        panel_w = min(max_w, max(200, view_w - margin * 2))
        panel_h = max(160, min(max_h, view_h - margin * 2))
        inner_w = panel_w - pad * 2 - 4
        detail_w = max(card_w, min(card_max, int(inner_w * 0.62)))
        detail_h = int(detail_w * card_h / card_w + 0.5)
        page_h = min(page_max, max(page_min, int(inner_w * 0.85)))
        page_y = pad + detail_h + gap
        content_h = page_y + page_h + pad
        return {
            "panel_w": panel_w, "panel_h": panel_h, "inner_w": inner_w, "card_w": detail_w,
            "card_h": detail_h, "page_h": page_h, "page_y": page_y, "content_h": content_h,
            "viewport_h": panel_h - 36,
        }

    def test_detail_card_is_bigger_and_wider(self) -> None:
        src = read(CARDS)
        self.assertIn("local DETAIL_CARD_MAX = 260", src)
        self.assertIn("local cardW = math.clamp(math.floor(innerW * 0.62), CardArt.W, DETAIL_CARD_MAX)", src)
        tall = self.metrics(320, 568)
        wide = self.metrics(720, 1024)
        self.assertEqual((tall["card_w"], tall["card_h"]), (166, 252))
        self.assertEqual((wide["card_w"], wide["card_h"]), (243, 368))
        self.assertGreater(tall["card_w"], 128, "card view is wider than the old 128 px card at 320")
        self.assertGreater(wide["card_w"], 188, "card view is wider than the old 188 px card at 720")
        self.assertGreater(wide["card_h"], 213, "card view is taller than the old 188 x 273 card at 720")

    def test_card_view_keeps_clear_of_edges_and_short_viewport_scrolls(self) -> None:
        src = read(CARDS)
        for needle in (
            "detailMount.Position = UDim2.fromOffset(math.floor((m.innerW - m.cardW) / 2) - 2, DETAIL_PAD - 2)",
            "detailCard.Position = UDim2.fromOffset(math.floor((m.innerW - m.cardW) / 2), DETAIL_PAD)",
            "detailPage.Position = UDim2.fromOffset(0, m.pageY)",
            "detailScroll.CanvasSize = UDim2.new(0, 0, 0, m.contentH)",
        ):
            self.assertIn(needle, src)
        for width, height in ((320, 568), (720, 1024)):
            m = self.metrics(width, height)
            with self.subTest(width=width, height=height):
                self.assertLessEqual(m["card_w"], m["inner_w"], "card fits inside the panel")
                self.assertLessEqual(m["panel_w"], width - 24)
                self.assertEqual(m["page_y"], 12 + m["card_h"] + 8)
                self.assertGreater(m["page_y"], 12 + m["card_h"])
                self.assertGreater(m["content_h"], m["viewport_h"], "taller portrait card scrolls with the page")
        short = self.metrics(320, 400)
        self.assertLessEqual(short["card_w"], short["inner_w"], "short 320 x 400 viewport card stays readable")
        self.assertEqual(short["card_w"], 166, "short viewport keeps the same full-size card in the scroll")

    def test_reveal_and_hide_rules_stay(self) -> None:
        src = read(CARDS)
        self.assertIn("local CINEMA_START_W = 150", src)
        self.assertIn("local CINEMA_FULL_W = 264", src)
        self.assertIn("cinemaCard.Size = UDim2.new(0, growWidth, 0, growWidth * CardArt.H / CardArt.W)", src)
        comp = read(COMPANIONS)
        self.assertIn("local cardsOn = true", comp)
        self.assertIn("Enum.KeyCode.B", comp)
        self.assertIn("local show = cardsOn and not overlayOpen()", comp)
        self.assertIn('if pg:GetAttribute("HG_RevealCardOpen") == true then', comp)
        self.assertIn('if shown("DeepWellGui", "Reveal") then', comp)
        self.assertIn('if shown("GirlCards", "Reveal") then', comp)
        self.assertIn('local edge = pg:GetAttribute("EdgeMenu")', comp)


class FloatingCardRedesign(unittest.TestCase):
    def test_shoulder_card_is_bigger_and_closer(self) -> None:
        src = read(COMPANIONS)
        self.assertIn("local CARD_W_SCALE = 4.0", src)
        self.assertIn("local CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W", src)
        self.assertIn("gui.Size = UDim2.fromScale(CARD_W_SCALE, CARD_H_SCALE)", src)
        self.assertIn("c.gui.Size = UDim2.fromScale(CARD_W_SCALE * breathe, CARD_H_SCALE * breathe)", src)
        offsets = re.search(r"local OFFSETS = \{\n(.*?)\n\}", src, re.S)
        self.assertIsNotNone(offsets, "OFFSETS is missing")
        rows = re.findall(r"CFrame\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", offsets.group(1))
        self.assertEqual(len(rows), 3)
        for i, row in enumerate(rows):
            x, y, z = (float(v) for v in row)
            self.assertGreater(z, 4.4, "card %d stays closer to the camera than the old z" % (i + 1))
            self.assertGreater(x, 0.0, "card %d stays right of the shoulder" % (i + 1))
        lead = tuple(float(v) for v in rows[0])
        self.assertLess(lead[0], 8.8, "lead card is pulled back closer to the shoulder than pass 40")
        self.assertLessEqual(lead[1], -1.0, "taller lead card sits low enough under the board and HUD")
        self.assertGreaterEqual(lead[2], 5.4, "lead card stays close to the camera")
        self.assertEqual(rows, [("4.8", "-1.7", "5.8"), ("10.2", "-1.0", "6.2"), ("15.2", "-1.7", "5.6")])
        self.assertIn("local show = cardsOn and not overlayOpen()", src)
        self.assertIn("if not show then\n\t\t\treturn\n\t\tend", src)


class ParityAndProof(unittest.TestCase):
    def test_beta_and_map_card_files_are_identical(self) -> None:
        for left, right in ((CARDART, MAP_ART), (CARDS, MAP_CARDS), (COMPANIONS, MAP_COMPANIONS)):
            with self.subTest(file=left.name):
                self.assertEqual(read(left), read(right))

    def test_redesign_report_and_proof_files_exist(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/CARD-REDESIGN.md is missing")
        page = read(REPORT)
        for word in ("TEST ONLY", "0 Studio Play frames", "132 x 152", "top half", "bottom half",
                     "320 x 400", "CARD_W_SCALE = 4.0"):
            self.assertIn(word, page)
        for name in ("card-face.svg", "card-view-320.svg", "card-view-720.svg", "floating-card.svg", "proof.md"):
            self.assertTrue((PROOF / name).is_file(), "captures/card-redesign/%s is missing" % name)
        note = read(PROOF / "proof.md")
        self.assertIn("TEST ONLY", note)
        self.assertIn("0 Studio Play frames", note)
        self.assertIn("320 x 400", note)
        self.assertIn("synthetic", note.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
