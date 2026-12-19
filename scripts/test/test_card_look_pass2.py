"""Card look pass 2: flipped detail view, binder card mounts and framed art corners.

TEST ONLY: source checks, 0 Studio Play frames. Covers Master's card look job from 2026-12-17:
research first (Pokemon TCG, Yu-Gi-Oh, Roblox card games), bolder card anatomy with the approved
layout (full card above the expanded description, full size in narrow panels, two columns, tap to
flip), 320 px and 720 px width math, portrait fallback kept, subtle rarity cues only, and the
companion card shown by default with B.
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
CARDIDS = BETA / "src" / "shared" / "CardArtIds.luau"
MAP_IDS = MAP / "Shared" / "CardArtIds.luau"
CARDS = BETA / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = MAP / "Client" / "GirlCardsClient.luau"
COMPANIONS = BETA / "src" / "client" / "GirlCompanions.luau"
MAP_COMPANIONS = MAP / "Client" / "GirlCompanions.luau"
RESEARCH = ROOT / "docs" / "CARD-LOOK-RESEARCH.md"
PROOF = ROOT / "captures" / "card-look-redesign"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def num(src: str, name: str) -> float:
    found = re.search(r"^(?:CardArt\.|local )%s = ([0-9.]+)$" % name, src, re.M)
    if not found:
        raise AssertionError("%s is missing" % name)
    return float(found.group(1))


class Research(unittest.TestCase):
    def test_research_keeps_all_three_families_and_adds_fresh_sources(self) -> None:
        page = read(RESEARCH)
        for group in ("Pokemon TCG", "Yu-Gi-Oh", "Roblox card and inventory games"):
            self.assertIn(group, page)
        for host in ("getzukan.com", "yugipedia.com", "playqub.it", "create.roblox.com",
                     "outof.games", "robloxguimaker.dev", "roblox-omniskills"):
            self.assertIn(host, page, "fresh research source missing: %s" % host)

    def test_research_records_what_we_took(self) -> None:
        page = read(RESEARCH).lower()
        for part in ("frame", "art window", "name bar", "rarity or type strip", "stat strip",
                     "description box", "art corner", "binder", "flip"):
            self.assertIn(part, page)


class ParityAndArt(unittest.TestCase):
    def test_beta_and_map_card_files_are_identical(self) -> None:
        self.assertEqual(read(CARDART), read(MAP_ART))
        self.assertEqual(read(CARDS), read(MAP_CARDS))
        self.assertEqual(read(COMPANIONS), read(MAP_COMPANIONS))
        self.assertEqual(read(CARDIDS), read(MAP_IDS))

    def test_portrait_art_and_fallback_are_untouched(self) -> None:
        src = read(CARDART)
        ids = read(CARDIDS)
        self.assertEqual(len(re.findall(r'([a-z]+) = "(\d+)"', ids)), 22)
        block = re.search(r"CardArt\.ART = \{(.*?)\n\}", src, re.S)
        self.assertIsNotNone(block)
        self.assertEqual(len(re.findall(r"(\w+) = 0", block.group(1))), 43)
        self.assertIn("portrait(art, g)", src)
        self.assertLess(src.index("portrait(art, g)"), src.index("if CardArt.hasPicture(g) then"))
        self.assertIn("picture.ScaleType = Enum.ScaleType.Crop", src)

    def test_card_anatomy_and_art_corners_stay_subtle(self) -> None:
        src = read(CARDART)
        self.assertEqual(src.count("corner.CornerRadius = UDim.new(0, CardArt.RADIUS)"), 2,
                         "one 8 px frame shape on card and page, nothing per rarity")
        self.assertEqual(src.count('"Art corner"'), 1, "the four art corners are one static loop")
        self.assertIn("local cornerMark = frame(root, \"Art corner\"", src)
        self.assertIn("cornerMark.BackgroundTransparency = 0.35", src)
        for part in ('"Title bar"', '"Rarity strip"', '"Text box"', '"Stats"', '"Description box"'):
            self.assertIn(part, src)
        low = src.lower()
        for banned in ("rainbow", "halo", "glow", "tweenservice", "tweeninfo", "ranktoken", "ranktframe"):
            self.assertNotIn(banned, low)
        self.assertEqual(src.count("TextScaled = true"), 1, "only the description page scales")
        self.assertNotIn('Instance.new("UITextSizeConstraint")', src)
        for gold in ("fromrgb(240, 192, 96)", "f0c060", "fromrgb(232, 226, 214)"):
            self.assertNotIn(gold, src.lower())


class FlipDetail(unittest.TestCase):
    def test_tap_opens_card_above_description_page(self) -> None:
        src = read(CARDS)
        self.assertIn("detail = Instance.new(\"TextButton\")", src)
        self.assertIn("detailPanel = Instance.new(\"TextButton\")", src)
        self.assertIn("detailPanel.BackgroundColor3 = Color3.fromRGB(54, 47, 40)", src)
        self.assertIn("detailPage = Instance.new(\"Frame\")", src)
        self.assertIn("CardArt.draw(detailCard, row, { met = girl.met, bond = bondValue, count = girl.level })", src)
        self.assertIn("CardArt.page(detailPage, row, { met = girl.met, bond = bondValue, count = girl.level })", src)
        self.assertIn("openDetail(girl)", src)
        self.assertIn("detailCard.Position = UDim2.fromOffset(math.floor((m.innerW - m.cardW) / 2), DETAIL_PAD)", src)
        self.assertIn("detailPage.Position = UDim2.fromOffset(0, m.pageY)", src)
        self.assertLess(src.index("detailCard.Position ="), src.index("detailPage.Position ="))
        self.assertIn('pageHint.Text = "tap a card to flip"', src)
        self.assertIn("if detail then\n\t\tdetail.Visible = false\n\tend", src)

    def test_binder_mount_and_lead_rim(self) -> None:
        src = read(CARDS)
        self.assertIn("mount.Name = \"Card mount\"", src)
        self.assertIn("mount.Size = UDim2.fromOffset(CardArt.W + 4, CardArt.H + 4)", src)
        self.assertIn("mountEdge.Color = Color3.fromRGB(110, 103, 92)", src)
        self.assertIn("local leadId = type(state.party) == \"table\" and state.party[1] or nil", src)
        self.assertIn("mountEdge.Color = Color3.fromRGB(246, 240, 230)", src)
        self.assertEqual(src.count('"Card mount"'), 1)

    def test_card_files_keep_fonts_and_no_banned_finish(self) -> None:
        for path in (CARDS, COMPANIONS):
            body = read(path)
            low = body.lower()
            for banned in ("rainbow", "halo", "glow", "tweenservice", "tweeninfo"):
                self.assertNotIn(banned, low, "%s in %s" % (banned, path.name))
            self.assertNotIn("UITextSizeConstraint", body)
            for line in body.splitlines():
                if "Enum.Font." in line:
                    self.assertIn("BuilderSans", line, line.strip())

    def test_companion_stays_hidden_by_default_with_b(self) -> None:
        src = read(COMPANIONS)
        self.assertIn("local cardsOn = true", src, "the floating card starts shown")
        self.assertIn("if input.KeyCode == Enum.KeyCode.B then", src)
        self.assertIn("cardsOn = not cardsOn", src)
        self.assertIn("local show = cardsOn and not overlayOpen()", src)
        self.assertIn("c.gui.Enabled = show", src)


class WidthFit(unittest.TestCase):
    def metrics(self, view_w: int, view_h: int) -> dict[str, float]:
        src = read(CARDS)
        max_w = num(src, "DETAIL_MAX_W")
        max_h = num(src, "DETAIL_MAX_H")
        margin = num(src, "DETAIL_MARGIN")
        pad = num(src, "DETAIL_PAD")
        header = num(src, "DETAIL_HEADER_H")
        gap = num(src, "DETAIL_GAP")
        card_max = num(src, "DETAIL_CARD_MAX")
        page_min = num(src, "DETAIL_PAGE_MIN")
        page_max = num(src, "DETAIL_PAGE_MAX")
        card_w = num(read(CARDART), "W")
        card_h = num(read(CARDART), "H")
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
            "viewport_h": panel_h - header,
        }

    def test_320_and_720_widths_have_no_overlap_and_readable_page(self) -> None:
        src = read(CARDS)
        for needle in (
            "local function detailMetrics(viewW, viewH)",
            "detailScroll.CanvasSize = UDim2.new(0, 0, 0, m.contentH)",
            "detailCard.Size = UDim2.fromOffset(m.cardW, m.cardH)",
            "detailPage.Size = UDim2.fromOffset(m.innerW, m.pageH)",
            "detailPage.Position = UDim2.fromOffset(0, m.pageY)",
        ):
            self.assertIn(needle, src)
        for width, height, expect_panel, expect_card in ((320, 568, 296, 166), (720, 1024, 420, 243)):
            m = self.metrics(width, height)
            with self.subTest(width=width):
                self.assertEqual(m["panel_w"], expect_panel)
                self.assertEqual(m["card_w"], expect_card)
                self.assertGreaterEqual(m["card_w"], 132, "the card never draws under its 132 px design width")
                self.assertGreaterEqual(m["card_h"], 152, "the card never draws under its 152 px design height")
                self.assertLessEqual(m["panel_w"], width - 24, "panel keeps 12 px clear each side")
                self.assertLessEqual(m["panel_h"], height - 24)
                self.assertGreaterEqual(m["inner_w"], 200)
                self.assertEqual(m["page_y"], 12 + m["card_h"] + 8, "description sits below the card with an 8 px gap")
                self.assertGreater(m["page_y"], 12 + m["card_h"], "no card/page overlap")
                self.assertEqual(m["content_h"], m["page_y"] + m["page_h"] + 12)
                self.assertGreaterEqual(m["page_h"], 267, "page bond line stays at least 12 px tall")
                self.assertGreaterEqual(m["page_h"] * 0.045, 12.0)
                self.assertLessEqual(m["page_h"] * 0.38, m["page_h"])
                self.assertGreater(m["content_h"], m["viewport_h"], "taller portrait card scrolls with the page")
                if width == 320:
                    self.assertEqual(m["card_h"], 252)
                if width == 720:
                    self.assertEqual(m["card_h"], 368)

    def test_two_columns_keep_full_cards_at_320(self) -> None:
        src = read(CARDART)
        self.assertIn("if fit < 2 then\n\t\treturn 2", src)
        self.assertIn("layout.CellSize = UDim2.fromOffset(cellW, cellH)", read(CARDS))
        self.assertIn("scale.Scale = math.max(1, math.min(slot.X / CardArt.W, slot.Y / CardArt.H))", src)


class ProofFiles(unittest.TestCase):
    def test_proof_is_labelled_test_only_and_synthetic(self) -> None:
        page = read(PROOF / "proof.md")
        self.assertIn("TEST ONLY", page)
        self.assertIn("0 Studio Play frames", page)
        self.assertIn("synthetic", page.lower())
        self.assertIn("320", page)
        self.assertIn("720", page)
        for name in ("card-face.svg", "card-page.svg", "card-detail.svg"):
            self.assertTrue((PROOF / name).is_file(), name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
