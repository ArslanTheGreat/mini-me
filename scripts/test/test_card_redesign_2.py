"""Card redesign pass 41: taller portrait face, headroom, closer shoulder card, clean face.

TEST ONLY: source checks and synthetic-frame checks, 0 Studio Play frames. Covers Master's
new card changes: a taller vertical/portrait card with a larger HERO top portion, portrait
framing with top headroom, the floating shoulder card pulled closer to the body while still
clearing the FOLLOW THE BEAMS board, Lost Meridian portal and HUD with three cards apart,
hidden backing layers around the floating face, the server GirlCards persist fix, and bigger
collection cards with less empty space on a wide screen.
"""

from __future__ import annotations

import math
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
SERVER = BETA / "src" / "server" / "GirlCards.luau"
MAP_SERVER = MAP / "Server" / "GirlCards.luau"
REPORT = ROOT / "docs" / "CARD-REDESIGN.md"
PROOF = ROOT / "captures" / "card-redesign-2"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def constant(src: str, name: str) -> float:
    found = re.search(r"^CardArt\.%s = ([0-9.]+)$" % name, src, re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return float(found.group(1))


def rect(src: str, name: str) -> dict[str, float]:
    found = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src, re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", found.group(1))}


def offsets(src: str) -> list[tuple[float, float, float]]:
    block = re.search(r"local OFFSETS = \{\n(.*?)\n\}", src, re.S)
    if not block:
        raise AssertionError("OFFSETS is missing")
    rows = re.findall(r"CFrame\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", block.group(1))
    if len(rows) != 3:
        raise AssertionError("expected three OFFSETS rows")
    return [tuple(float(v) for v in row) for row in rows]


def projected_rect(offset: tuple[float, float, float], view_w: float, view_h: float,
                   camera_depth: float = 20.0, card_scale: float = 4.0) -> tuple[float, float, float, float]:
    focal = (view_h / 2.0) / math.tan(math.radians(35.0))
    depth = camera_depth - offset[2]
    width = focal * card_scale / depth
    height = focal * (card_scale * 200.0 / 132.0) / depth
    cx = view_w / 2.0 + focal * offset[0] / depth
    cy = view_h / 2.0 + focal * (1.5 - offset[1]) / depth
    return (cx - width / 2.0, cy - height / 2.0, cx + width / 2.0, cy + height / 2.0)


def overlap(a: tuple[float, float, float, float], b: tuple[float, float, float, float],
            gap: float = 0.0) -> bool:
    return not (a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1])


def grid_layout(view_w: float) -> tuple[int, int, float]:
    grid_w = view_w - 30.0
    cols = max(2, min(8, int((grid_w + 6) // 176)))
    card_w = max(132, min(220, (grid_w - 6 * (cols - 1)) // cols))
    card_h = int(card_w * 200.0 / 132.0 + 0.5)
    return cols, card_w, card_h


class TallerPortraitFace(unittest.TestCase):
    def test_card_is_taller_and_vertical(self) -> None:
        src = read(CARDART)
        w, h = constant(src, "W"), constant(src, "H")
        self.assertEqual((w, h), (132, 200))
        self.assertGreater(h, 152, "the card is taller than the 132 x 152 pass 39 face")
        self.assertLessEqual(w / h, 0.70, "the card reads as a vertical portrait card")
        self.assertGreaterEqual(w / h, 0.62, "still a card, not a thin strip")

    def test_hero_has_the_larger_top_portion_and_data_fits_below(self) -> None:
        src = read(CARDART)
        w, h, frame = constant(src, "W"), constant(src, "H"), constant(src, "FRAME_W")
        hero, data = rect(src, "HERO"), rect(src, "DATA")
        self.assertEqual(hero, {"x": 2.0, "y": 2.0, "w": 128.0, "h": 112.0})
        self.assertEqual(data, {"x": 2.0, "y": 114.0, "w": 128.0, "h": 84.0})
        self.assertEqual(hero["x"], frame)
        self.assertEqual(hero["y"], frame)
        self.assertEqual(hero["x"] + hero["w"], w - frame)
        self.assertEqual(data["x"], frame)
        self.assertEqual(data["x"] + data["w"], w - frame)
        self.assertEqual(hero["y"] + hero["h"], data["y"])
        self.assertEqual(data["y"] + data["h"], h - frame)
        self.assertGreater(hero["h"], data["h"], "the HERO portrait owns the larger top portion")
        self.assertGreater(hero["h"] / h, 0.5)
        self.assertGreater(hero["h"], 74, "HERO is taller than the old 74 px hero window")

    def test_portrait_has_headroom_and_the_picture_keeps_the_top(self) -> None:
        src = read(CARDART)
        portrait = src[src.index("local function heroPortrait(parent, g)"):src.index('-- "Steady Hand')]
        head_line = 'local head = frame(stage, "Hero head", UDim2.fromScale(0.17, 0.08), UDim2.fromScale(0.66, 0.86), clothOf(g))'
        self.assertIn(head_line, portrait)
        head = re.search(r'local head = frame\(stage, "Hero head", UDim2\.fromScale\(([0-9.]+), ([0-9.]+)\), UDim2\.fromScale\(([0-9.]+), ([0-9.]+)\)', portrait)
        self.assertIsNotNone(head)
        x, y, hw, hh = (float(v) for v in head.groups())
        self.assertGreaterEqual(y, 0.08, "top headroom is kept above her head")
        self.assertLessEqual(y + hh, 0.96, "the head stays inside the hero window with bottom room")
        self.assertGreaterEqual(x, 0.05)
        self.assertLessEqual(x + hw, 0.95)
        self.assertIn('frame(head, "Hero hair back"', portrait)
        self.assertIn('frame(head, "Hero face"', portrait)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        self.assertIn("hero.ClipsDescendants = true", draw)
        self.assertIn("picture.ScaleType = Enum.ScaleType.Crop", draw)
        self.assertIn("picture.Position = UDim2.fromScale(0, 0)", draw)
        self.assertIn("picture.Size = UDim2.fromScale(1, 1.08)", draw, "picture is top-anchored and taller, so the top of her head is not cropped")
        self.assertIn("UDim2.fromOffset(CardArt.HERO.w, CardArt.HERO.h), clothOf(g))", draw)

    def test_bottom_data_rows_stay_inside_the_data_window_and_readable(self) -> None:
        src = read(CARDART)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        data = rect(src, "DATA")
        hero_name = rect(src, "HERO_NAME")
        self.assertEqual(hero_name, {"x": 10.0, "y": 3.0, "w": 84.0, "h": 32.0})
        expected = {
            "Hero name": (10, 3, 84, 32),
            "Hero rarity": (10, 35, 84, 15),
            "Hero rank": (98, 4, 20, 20),
            "Hero ability": (10, 52, 108, 15),
            "Hero stats": (10, 67, 108, 15),
        }
        for name, values in expected.items():
            found = re.search(r'line\(data, "%s", ([0-9]+), ([0-9]+), ([0-9]+), ([0-9]+)' % re.escape(name), draw)
            self.assertIsNotNone(found, "%s line missing" % name)
            self.assertEqual(tuple(int(v) for v in found.groups()), values, name)
            x, y, w, h = values
            self.assertGreaterEqual(x, 0)
            self.assertGreaterEqual(y, 0)
            self.assertLessEqual(x + w, data["w"], "%s runs past the data width" % name)
            self.assertLessEqual(y + h, data["h"], "%s runs past the data height" % name)
        token = re.search(r'frame\(data, "Hero token", UDim2\.fromOffset\(([0-9]+), ([0-9]+)\), UDim2\.fromOffset\(([0-9]+), ([0-9]+)\)', draw)
        self.assertIsNotNone(token)
        tx, ty, tw, th = (int(v) for v in token.groups())
        self.assertEqual((tx, ty, tw, th), (105, 26, 10, 10))
        self.assertLessEqual(tx + tw, data["w"])
        self.assertLessEqual(ty + th, data["h"])
        rule = re.search(r'frame\(data, "Data rule", UDim2\.fromOffset\(([0-9]+), ([0-9]+)\), UDim2\.fromOffset\(([0-9]+), ([0-9]+)\)', draw)
        self.assertIsNotNone(rule)
        self.assertEqual(tuple(int(v) for v in rule.groups()), (10, 51, 108, 1))
        # The name row, divider, ability row and stat row stack without covering each other.
        rows = {"name": (3, 35), "rule": (51, 52), "ability": (52, 67), "stats": (67, 82)}
        order = ("name", "rule", "ability", "stats")
        for left, right in zip(order, order[1:]):
            self.assertLessEqual(rows[left][1], rows[right][0], "%s overlaps %s" % (left, right))
        self.assertIn('local heroName = line(data, "Hero name", 10, 3, 84, 32, getHeroNameSize(displayName), Enum.Font.BuilderSansBold, PAPER, displayName)', draw)
        self.assertIn("heroName.TextWrapped = true", draw)
        self.assertIn("heroName.TextTruncate = Enum.TextTruncate.None", draw)
        self.assertIn("local getHeroNameSize = nil", src)
        self.assertIn("CardArt.heroNameSize = getHeroNameSize", src)
        self.assertGreater(src.index("CardArt.HERO_NAME ="), src.index("CardArt.DATA ="))
        self.assertLess(src.index("CardArt.HERO_NAME ="), src.index("local function heroPortrait"))


class FloatingCardCloserAndClean(unittest.TestCase):
    def test_lead_shoulder_card_moved_closer_to_the_body(self) -> None:
        src = read(COMPANIONS)
        rows = offsets(src)
        self.assertEqual(rows[0], (4.8, -1.7, 5.8))
        self.assertEqual(rows, [(4.8, -1.7, 5.8), (10.2, -1.0, 6.2), (15.2, -1.7, 5.6)])
        old_distance = math.hypot(8.8, 0.4)
        new_distance = math.hypot(rows[0][0], rows[0][1])
        self.assertLess(new_distance, old_distance, "lead card hovers closer to the shoulder than the old offset")
        self.assertLess(new_distance, 6.0)
        self.assertLess(rows[0][0], 8.8, "lead x is pulled back toward the body")
        self.assertGreaterEqual(rows[0][0], 4.0)
        for i, row in enumerate(rows):
            self.assertGreater(row[0], 0.0, "card %d stays on the right shoulder side" % (i + 1))
            self.assertLessEqual(row[1], -1.0, "card %d sits low enough under the board and HUD" % (i + 1))
            self.assertGreaterEqual(row[2], 5.4, "card %d stays close to the camera" % (i + 1))
            self.assertLessEqual(row[2], 6.4)
        self.assertIn("local CARD_W_SCALE = 4.0", src)
        self.assertIn("local CARD_H_SCALE = CARD_W_SCALE * CardArt.H / CardArt.W", src)

    def test_three_cards_do_not_overlap_and_clear_board_portal_hud(self) -> None:
        rows = offsets(read(COMPANIONS))
        for view_w, view_h in ((1280, 720), (1920, 863), (1920, 1080)):
            for depth in (20.0, 35.0):
                rects = [projected_rect(row, view_w, view_h, depth) for row in rows]
                with self.subTest(view=(view_w, view_h), depth=depth):
                    for i in range(len(rects)):
                        for j in range(i + 1, len(rects)):
                            self.assertFalse(overlap(rects[i], rects[j], gap=4.0),
                                             "cards %d and %d overlap" % (i + 1, j + 1))
                        self.assertGreaterEqual(rects[i][0], 12.0, "card %d runs off the left edge" % (i + 1))
                        self.assertLessEqual(rects[i][2], view_w - 12.0, "card %d runs off the right edge" % (i + 1))
                        self.assertGreaterEqual(rects[i][1], 12.0, "card %d runs off the top" % (i + 1))
                        self.assertLessEqual(rects[i][3], view_h - 12.0, "card %d runs off the bottom" % (i + 1))
                if depth != 20.0:
                    continue
                board = (view_w * 0.65, view_h * 0.266, view_w * 0.755, view_h * 0.394)
                portal = (view_w * 0.10, view_h * 0.17, view_w * 0.42, view_h * 0.81)
                hud_top = view_h * 0.11
                hud_bottom = view_h * 0.88
                for i, r in enumerate(rects):
                    with self.subTest(view=(view_w, view_h), card=i + 1):
                        self.assertFalse(overlap(r, board, gap=8.0), "card %d overlaps the FOLLOW THE BEAMS board" % (i + 1))
                        self.assertFalse(overlap(r, portal, gap=8.0), "card %d overlaps the Lost Meridian portal" % (i + 1))
                        self.assertGreater(r[1], hud_top + 4.0, "card %d overlaps the top HUD" % (i + 1))
                        self.assertLess(r[3], hud_bottom - 4.0, "card %d overlaps the bottom HUD" % (i + 1))

    def test_backing_layers_are_hidden_so_only_the_face_shows(self) -> None:
        src = read(COMPANIONS)
        for needle in (
            "backShadow.Visible = false",
            "backDrop.Visible = false",
            "back.Visible = false",
        ):
            self.assertIn(needle, src, "floating backing layer must be hidden: %s" % needle)
        self.assertLess(src.index("backShadow.Visible = false"), src.index("return { part = part"))
        self.assertLess(src.index("backDrop.Visible = false"), src.index("return { part = part"))
        self.assertLess(src.index("back.Visible = false"), src.index("return { part = part"))
        self.assertNotIn("holder.Visible = false", src)
        self.assertTrue(src.rfind("holder.Parent = gui") < src.rfind("backShadow.Visible = false") or
                        src.rfind("backShadow.Visible = false") < src.index("return { part = part"))
        gui_children = re.findall(r"\.Parent = gui", src)
        self.assertEqual(len(gui_children), 4, "only backShadow, backDrop, back and holder parent to gui")

    def test_cards_on_b_toggle_and_overlay_hide_rules_stay(self) -> None:
        src = read(COMPANIONS)
        self.assertIn("local cardsOn = true", src)
        self.assertIn("if input.KeyCode == Enum.KeyCode.B then", src)
        self.assertIn("cardsOn = not cardsOn", src)
        self.assertIn("local show = cardsOn and not overlayOpen()", src)
        self.assertIn("c.gui.Enabled = show", src)
        for needle in (
            'if pg:GetAttribute("HG_RevealCardOpen") == true then',
            'if shown("VillageReveal", "Card") then',
            'if shown("GirlCards", "Reveal") then',
            'if shown("DeepWellGui", "Reveal") then',
            'local edge = pg:GetAttribute("EdgeMenu")',
        ):
            self.assertIn(needle, src)


class ServerCardTapFix(unittest.TestCase):
    def test_persist_helper_is_defined_before_set_party(self) -> None:
        for path in (SERVER, MAP_SERVER):
            src = read(path)
            with self.subTest(file=path.parent.parent.name):
                self.assertEqual(src.count("local function persist(player)"), 1)
                helper = src[src.index("local function persist(player)"):src.index("local function persist(player)") + 420]
                self.assertIn("local _, Save = saved(player)", helper)
                self.assertIn("if Save then", helper)
                self.assertIn("Save.push(player)", helper)
                self.assertIn("Save.save(player)", helper)
                self.assertLess(src.index("local function persist(player)"), src.index("function Cards.setParty"))
                party = src[src.index("function Cards.setParty"):src.index("function Cards.setMode")]
                self.assertIn("persist(player)", party)
                self.assertLess(party.index("push(player)"), party.index("persist(player)"))
                self.assertIn("persist(player)", party)

    def test_server_file_is_card_lane_and_not_boofy_read_only(self) -> None:
        self.assertEqual(str(SERVER.relative_to(ROOT)).replace("\\", "/"),
                         "projects/hidden-gems-beta/src/server/GirlCards.luau")
        self.assertEqual(str(MAP_SERVER.relative_to(ROOT)).replace("\\", "/"),
                         "projects/hidden-gems/Server/GirlCards.luau")


class WiderCollectionCards(unittest.TestCase):
    def test_columns_and_cell_width_use_the_wide_screen(self) -> None:
        art = read(CARDART)
        self.assertIn("local cols = math.floor((w + g) / (170 + g))", art)
        self.assertIn("return math.min(8, cols)", art)
        cards = read(CARDS)
        self.assertIn("local cellW = math.clamp(math.floor((gridW - HudLayout.CARD_GAP * (cols - 1)) / cols), CardArt.W, 220)", cards)
        self.assertIn("local cellH = math.floor(cellW * CardArt.H / CardArt.W + 0.5)", cards)
        self.assertIn("layout.CellSize = UDim2.fromOffset(cellW, cellH)", cards)
        self.assertIn("local gridH = rows * (cellH + HudLayout.CARD_GAP) - HudLayout.CARD_GAP", cards)
        self.assertIn("mountScale.Scale = cellW / CardArt.W", cards)
        self.assertIn("mountScale.Parent = mount", cards)
        expected = {320: (2, 142), 360: (2, 162), 480: (2, 220), 720: (3, 220),
                    1024: (5, 194), 1280: (7, 173), 1920: (8, 220)}
        for view_w, (cols, card_w) in expected.items():
            got_cols, got_w, got_h = grid_layout(view_w)
            with self.subTest(view_w=view_w):
                self.assertEqual(got_cols, cols)
                self.assertEqual(got_w, card_w)
                self.assertGreaterEqual(got_w, 132)
                self.assertLessEqual(got_w, 220)
                self.assertGreater(got_h, 200, "collection card keeps the portrait ratio")
        for view_w in (1024, 1280, 1920):
            cols, card_w, _ = grid_layout(view_w)
            grid_w = view_w - 30
            row_w = cols * card_w + 6 * (cols - 1)
            with self.subTest(wide=view_w):
                self.assertGreater(card_w, 160, "wide-screen cards read bigger than 132 px")
                self.assertGreaterEqual(row_w / grid_w, 0.92, "wide screen has less empty side space")


class ParityAndFrames(unittest.TestCase):
    def test_card_lane_copies_match_and_forbidden_rules_stay(self) -> None:
        self.assertEqual(read(CARDART), read(MAP_ART))
        self.assertEqual(read(CARDS), read(MAP_CARDS))
        self.assertEqual(read(COMPANIONS), read(MAP_COMPANIONS))
        for path in (CARDART, CARDS, COMPANIONS):
            body = read(path)
            self.assertNotIn("Right Shoulder.Transform", body)
            self.assertNotIn("R15", body)

    def test_frames_and_report_show_this_pass(self) -> None:
        for name in ("card-face.svg", "portrait-framing.svg", "floating-card.svg",
                     "collection-wide.svg", "collection-320.svg", "proof.md", "fail-first.txt"):
            self.assertTrue((PROOF / name).is_file(), "captures/card-redesign-2/%s is missing" % name)
        note = read(PROOF / "proof.md")
        for word in ("TEST ONLY", "0 Studio Play frames", "synthetic", "132 x 200", "4.8, -1.7, 5.8",
                     "backing", "persist", "collection", "headroom"):
            self.assertIn(word, note)
        face = read(PROOF / "card-face.svg")
        self.assertIn("132 x 200", face)
        self.assertIn("HERO 128 x 112", face)
        self.assertIn("DATA 128 x 84", face)
        floating = read(PROOF / "floating-card.svg")
        self.assertIn("4.8, -1.7, 5.8", floating)
        self.assertIn("FOLLOW THE BEAMS", floating)
        self.assertIn("LOST MERIDIAN", floating)
        self.assertIn("backing layers hidden", floating)
        wide = read(PROOF / "collection-wide.svg")
        self.assertIn("1920", wide)
        self.assertIn("220", wide)
        report = read(REPORT)
        for word in ("Pass 41", "132 x 200", "HERO", "4.8, -1.7, 5.8", "backing", "persist",
                     "collection", "TEST ONLY"):
            self.assertIn(word, report)
        fail_log = read(PROOF / "fail-first.txt")
        self.assertTrue("FAILED" in fail_log or "FAIL:" in fail_log)


if __name__ == "__main__":
    unittest.main(verbosity=2)
