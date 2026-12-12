"""Pass 114: the painted card pictures, only for the girls whose art is finished.

Every number is read from the source; no game and no network. The upload itself is out of scope here, so this
file proves the switch, the band and that the plate did not change.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
CARDART = BETA / "src" / "shared" / "CardArt.luau"
UPLOAD = BETA / "tools" / "card_upload.py"
MEASURED = BETA / "captures" / "p114" / "card-320.txt"

FINISHED = {
    "mica", "corin", "rook", "tove", "ines", "ivo", "ysolde", "nell", "ode", "tamsin", "sera",
    "odile", "pip", "anwe", "cass", "mira", "dora", "nan", "tobit", "elska", "kit", "bree",
}


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def pending() -> list[str]:
    src = text(CARDART)
    block = src[src.index("CardArt.PENDING = {"):]
    block = block[: block.index("}")]
    return re.findall(r'"([a-z]+)"', block)


def art_table() -> dict[str, int]:
    src = text(CARDART)
    block = src[src.index("CardArt.ART = {"):]
    block = block[: block.index("}")]
    return {k: int(v) for k, v in re.findall(r"([a-z]+) = (\d+)", block)}


class OnlyTheFinishedOnes(unittest.TestCase):
    def test_the_list_is_exactly_the_twenty_two(self) -> None:
        self.assertEqual(len(pending()), 22)
        self.assertEqual(set(pending()), FINISHED, "the finished list must be these 22 and no others")

    def test_every_other_girl_stays_out(self) -> None:
        others = set(art_table()) - FINISHED
        self.assertEqual(len(others), 21, "43 girls, so 21 are still on the old art")
        self.assertFalse(set(others) & set(pending()), "a not-redrawn girl must not be in this pass")

    def test_no_id_is_faked_before_an_upload(self) -> None:
        table = art_table()
        for girl in FINISHED:
            self.assertIn(girl, table, f"{girl} must have a row to fill")
            self.assertEqual(table[girl], 0, f"{girl} has no picture yet, so the id must stay 0")

    def test_a_girl_without_art_keeps_the_drawn_plate(self) -> None:
        # Pass 115: the drawn head is built for every girl, and a picture is only laid over it. An id that does not
        # load (the 22 supplied ids are Decal assets and do not) therefore leaves her drawn face, never an empty band.
        src = text(CARDART)
        self.assertIn("portrait(root, g)\n\tif CardArt.hasPicture(g) then", src,
                      "the drawn head must be built for every girl, picture or not")

    def test_the_ids_arrive_from_their_own_table(self) -> None:
        src = text(CARDART)
        self.assertIn('require(script.Parent:WaitForChild("CardArtIds"))', src)
        ids = text(BETA / "src" / "shared" / "CardArtIds.luau")
        pairs = re.findall(r'([a-z]+) = "(\d+)"', ids)
        self.assertEqual(len(pairs), 22, "the 22 uploaded pictures, exactly")
        self.assertEqual({k for k, _ in pairs}, FINISHED, "the ids must be the finished 22 and no others")


class ThePictureSlot(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(CARDART)

    def test_the_band_sits_above_the_plate(self) -> None:
        match = re.search(r"CardArt\.PICTURE = \{ x = ([0-9.]+), y = ([0-9.]+), w = ([0-9.]+), h = ([0-9.]+) \}", self.src)
        self.assertIsNotNone(match, "the picture band must have one home")
        x, y, w, h = (float(v) for v in match.groups())
        top = float(re.search(r"local PLATE = \{\n\ttop = ([0-9.]+)", self.src).group(1))
        self.assertEqual((x, y, w), (0.0, 0.0, 1.0), "the picture fills the card width")
        self.assertAlmostEqual(h, top, places=2, msg="the picture ends exactly where the plate starts")

    def test_the_picture_is_cropped_above_the_drawn_head_and_the_plate_still_draws(self) -> None:
        self.assertIn('picture.Name = "Picture"', self.src)
        self.assertIn("picture.ScaleType = Enum.ScaleType.Crop", self.src)
        self.assertIn("picture.ZIndex = 2", self.src, "over the drawn head (1), under the rarity strip (3) and the number (6)")
        self.assertIn('frame(root, "Plate", UDim2.fromScale(0, PLATE.top)', self.src)
        plate_z = re.search(r'local p = frame\(root, "Plate".*?\n\tp\.ZIndex = (\d+)', self.src, re.S)
        self.assertIsNotNone(plate_z)
        self.assertGreater(int(plate_z.group(1)), 2, "the plate must draw on top of the picture")

    def test_the_picture_sits_in_the_frame_it_does_not_replace_it(self) -> None:
        self.assertIn('local root = frame(parent, "Card", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), INK)', self.src)
        picture_parent = re.search(r"picture\.Parent = (\w+)", self.src)
        self.assertEqual(picture_parent.group(1), "root", "the picture goes inside the card frame")


class ThePlateDidNotChange(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(CARDART)

    def test_the_five_things_are_still_there(self) -> None:
        for part in ('text(p, "Name"', 'text(p, "Role"', 'frame(p, "Rule"', 'frame(p, "Ability pill"',
                     'text(p, "Ability line"', 'frame(root, "Card number"'):
            self.assertIn(part, self.src, f"the plate must still draw {part}")

    def test_the_plate_fractions_are_the_same(self) -> None:
        for line in ('name = { x = 0.06, y = 0.04, w = 0.70, h = 0.26 }',
                     'role = { x = 0.06, y = 0.31, w = 0.70, h = 0.12 }',
                     'pill = { x = 0.06, y = 0.50, w = 0.58, h = 0.17 }',
                     'line = { x = 0.06, y = 0.70, w = 0.88, h = 0.14 }'):
            self.assertIn(line, self.src)

    def test_no_new_colour_or_shape_creeping_in(self) -> None:
        lowered = self.src.lower()
        for banned in ("rainbow", "halo", "glow"):
            self.assertNotIn(banned, lowered, f"the frame design must not grow a {banned}")
        self.assertIn("tint(Color3.fromRGB(40, 34, 36), clothOf(g), 0.30)", self.src, "the pill keeps her cloth tint")
        self.assertIn("corner.CornerRadius = UDim.new(0.045, 0)", self.src, "the card corner is unchanged")

    def test_the_page_under_the_card_keeps_its_lines(self) -> None:
        page = self.src[self.src.index("function CardArt.page("):]
        self.assertIn('text(page, "Name"', page)
        self.assertIn('frame(page, "Ability pill"', page)
        self.assertIn('text(page, "Ability sentence"', page)
        self.assertIn('text(page, "Facts"', page)
        self.assertIn('text(page, "Heritage"', page)


class SmallWidth(unittest.TestCase):
    def test_the_text_does_not_shrink_when_the_picture_goes_in(self) -> None:
        self.assertTrue(MEASURED.exists(), "the 320 px proof must be in the repo")
        body = MEASURED.read_text(encoding="utf-8")
        rows = dict(re.findall(r"\| (with picture|plate only) \| (\d+) px \| (\d+) px \| (\d+) px \|", body)
                    and {k: (a, b, c) for k, a, b, c in
                         re.findall(r"\| (with picture|plate only) \| (\d+) px \| (\d+) px \| (\d+) px \|", body)})
        self.assertEqual(set(rows), {"with picture", "plate only"})
        self.assertEqual(rows["with picture"], rows["plate only"],
                         "the picture must not take space from the name, the pill or the ability line")
        self.assertEqual(rows["with picture"], ("33", "22", "18"), "the pass 108 numbers must not move")
        self.assertGreaterEqual(min(int(v) for v in rows["with picture"]), 9, "nothing below the 9 px floor")


class TheUploadTool(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(UPLOAD)

    def test_it_reads_the_finished_list_from_one_place(self) -> None:
        self.assertIn('text.index("CardArt.PENDING = {")', self.src, "one home for the 22 ids")

    def test_it_checks_the_file_and_the_size_before_uploading(self) -> None:
        self.assertIn("WANT_SIZE = (512, 512)", self.src)
        self.assertIn("not a JPEG", self.src)
        self.assertIn(",\\xff\\xd8" if False else "b\"\\xff\\xd8\"", self.src)

    def test_it_never_writes_a_fake_id(self) -> None:
        self.assertIn("BLOCKED", self.src)
        self.assertIn("if not key:", self.src)
        self.assertIn("write_id(r[\"id\"], asset)", self.src)
        self.assertNotIn("write_id(r[\"id\"], 0)", self.src)

    def test_it_can_run_without_uploading(self) -> None:
        self.assertIn("--upload", self.src)
        self.assertIn("check only", self.src)


class Safety(unittest.TestCase):
    def test_nothing_was_deleted_to_make_room(self) -> None:
        self.assertNotIn(":Destroy()", text(CARDART).split("function CardArt.page")[0].replace(
            "c:Destroy()", ""), "the card must keep every part it had")


if __name__ == "__main__":
    unittest.main()
