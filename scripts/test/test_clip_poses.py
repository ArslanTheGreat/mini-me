"""The clip tool: a known spike lands on its known frame, a still clip says so, and the table is in order.

No video is used. Each test makes a synthetic clip of PNG frames in a temporary folder, so the answer is
known before the tool reads it, and the test needs no ffmpeg and no Studio.
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import clip_poses  # noqa: E402

W, H, SQUARE = 96, 48, 12


def frame(x: int, y: int = 16) -> Image.Image:
    img = Image.new("RGB", (W, H), (20, 22, 26))
    ImageDraw.Draw(img).rectangle([x, y, x + SQUARE, y + SQUARE], fill=(240, 236, 220))
    return img


def write_folder(folder: Path, xs: list[int]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for i, x in enumerate(xs):
        frame(x).save(folder / f"f{i:03d}.png")


def swing_clip(folder: Path) -> int:
    """A move with a known shape: right, left (turnaround), a hard spike, right, left, then still.

    Returns the frame of the spike.
    """
    xs, x = [], 4
    for _ in range(7):                 # 0..6 wind up to the right
        xs.append(x)
        x += 3
    for _ in range(6):                 # 7..12 swing back left: turnaround at frame 7
        xs.append(x)
        x -= 3
    x += 30                            # frame 13: the spike, the biggest move in the clip
    xs.append(x)
    for _ in range(7):                 # 14..20 follow to the right
        x += 2
        xs.append(x)
    for _ in range(5):                 # 21..25 turn back: end of follow near frame 21
        x -= 2
        xs.append(x)
    for _ in range(4):                 # 26..29 still
        xs.append(x)
    write_folder(folder, xs)
    return 13


def run(argv: list[str]) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            code = clip_poses.main(argv)
        except SystemExit as stop:
            code = int(stop.code or 0)
    return code, out.getvalue()


class SyntheticClipTest(unittest.TestCase):
    def test_the_spike_lands_on_the_known_frame(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            expected = swing_clip(folder)
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--fps", "10", "--name", "swing", "--out", str(out)])
            self.assertEqual(0, code, printed)
            numbers = json.loads((out / "swing" / "numbers.json").read_text())
            self.assertTrue(numbers["motion_found"])
            self.assertEqual(expected, numbers["contact"]["frame"], printed)
            self.assertAlmostEqual(expected / 10.0, numbers["contact"]["time_s"], places=2)
            self.assertIn(f"contact (likely): frame {expected}", printed)

    def test_the_two_turnarounds_are_found_and_named(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            swing_clip(folder)
            out = Path(tmp) / "captures"
            run(["--frames", str(folder), "--name", "swing", "--out", str(out)])
            numbers = json.loads((out / "swing" / "numbers.json").read_text())
            self.assertIsNotNone(numbers["chamber"], "no chamber found before the spike")
            self.assertIsNotNone(numbers["follow_end"], "no follow turnaround after the spike")
            self.assertLess(numbers["chamber"]["frame"], numbers["contact"]["frame"])
            self.assertGreater(numbers["follow_end"]["frame"], numbers["contact"]["frame"])

    def test_the_contact_sheet_holds_one_tile_per_frame(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            swing_clip(folder)
            out = Path(tmp) / "captures"
            run(["--frames", str(folder), "--name", "swing", "--out", str(out)])
            sheet = out / "swing" / "frames.png"
            self.assertTrue(sheet.is_file(), "no contact sheet")
            with Image.open(sheet) as img:
                frames = len(clip_poses.frames_in(folder))
                frames_n = len(clip_poses.frames_in(folder))
                loaded = clip_poses.load(folder)
                tile_w = loaded[0].shape[1]
                cols = min(clip_poses.COLUMNS, frames_n)
                rows = (frames_n + clip_poses.COLUMNS - 1) // clip_poses.COLUMNS
                self.assertEqual(cols * tile_w + (cols + 1) * clip_poses.TILE_GAP, img.width)
                self.assertGreater(img.height, rows * clip_poses.LABEL_BAR)


class StillClipTest(unittest.TestCase):
    def test_a_still_clip_reports_no_motion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            write_folder(folder, [10] * 12)
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--name", "still", "--out", str(out)])
            self.assertEqual(3, code, "a still clip must not pass as a spec")
            self.assertIn("no motion found", printed)
            numbers = json.loads((out / "still" / "numbers.json").read_text())
            self.assertFalse(numbers["motion_found"])
            self.assertIsNone(numbers["contact"])
            self.assertIsNone(numbers["chamber"])
            self.assertIn("No motion found", (out / "still" / "timing.md").read_text())


class TableTest(unittest.TestCase):
    def test_the_timing_table_is_in_order_and_uses_the_fixed_labels(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            swing_clip(folder)
            out = Path(tmp) / "captures"
            run(["--frames", str(folder), "--name", "swing", "--out", str(out)])
            numbers = json.loads((out / "swing" / "numbers.json").read_text())
            frames = [row["frame"] for row in numbers["table"]]
            self.assertEqual(frames, sorted(set(frames)), "the table is out of order or repeats a frame")
            self.assertEqual(0, frames[0])
            self.assertEqual(numbers["frames"] - 1, frames[-1])
            for row in numbers["table"]:
                self.assertIn(row["label"], clip_poses.LABELS)
                self.assertTrue(row["why"], "a row has no reason")
            labels = [row["label"] for row in numbers["table"]]
            self.assertIn("contact", labels)
            self.assertEqual("idle", labels[0])
            self.assertEqual("loop", labels[-1])

    def test_every_number_carries_its_frame(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            swing_clip(folder)
            out = Path(tmp) / "captures"
            run(["--frames", str(folder), "--name", "swing", "--out", str(out)])
            numbers = json.loads((out / "swing" / "numbers.json").read_text())
            for key in ("contact", "chamber", "follow_end"):
                self.assertIn("frame", numbers[key], key)
                self.assertIn("time_s", numbers[key], key)


class HonestGapTest(unittest.TestCase):
    def test_it_never_claims_a_joint_angle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            swing_clip(folder)
            out = Path(tmp) / "captures"
            run(["--frames", str(folder), "--name", "swing", "--out", str(out)])
            numbers = json.loads((out / "swing" / "numbers.json").read_text())
            self.assertIn("joint angles", " ".join(numbers["not_measured"]))
            self.assertNotIn("angle_deg", json.dumps(numbers))

    def test_an_mp4_without_ffmpeg_says_one_line_and_stops(self) -> None:
        if clip_poses.shutil.which("ffmpeg"):
            self.skipTest("ffmpeg is installed here, so the mp4 path runs for real")
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "clip.mp4"
            clip.write_bytes(b"not really a video")
            code, printed = run(["--mp4", str(clip), "--out", tmp])
            self.assertEqual(2, code)
            self.assertIn("frame folder", printed)


class PhoneClipTest(unittest.TestCase):
    """The owner's clip is a phone recording: it has cuts and burned-in text. Neither is a swing."""

    def test_a_cut_is_not_a_contact(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            folder.mkdir()
            xs = [4 + 2 * i for i in range(10)]          # 0..9: a small move
            for i, x in enumerate(xs):
                frame(x).save(folder / f"f{i:03d}.png")
            for i in range(10, 21):                       # 10: the scene jumps, then a real move at 13
                img = Image.new("RGB", (W, H), (210, 208, 200))
                x = 6 + (30 if i >= 13 else 0) + 2 * max(0, i - 13)
                ImageDraw.Draw(img).rectangle([x, 16, x + SQUARE, 16 + SQUARE], fill=(20, 22, 26))
                img.save(folder / f"f{i:03d}.png")
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--name", "cut", "--fps", "10", "--out", str(out)])
            self.assertEqual(0, code, printed)
            numbers = json.loads((out / "cut" / "numbers.json").read_text())
            self.assertEqual([10], numbers["cuts"], printed)
            self.assertNotEqual(10, numbers["contact"]["frame"], "a cut was read as a contact")
            self.assertEqual(13, numbers["contact"]["frame"], printed)
            self.assertIn("cuts, not moves", printed)

    def test_burned_in_text_is_outside_the_measurement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            folder.mkdir()
            for i in range(21):
                img = Image.new("RGB", (W, H), (20, 22, 26))
                draw = ImageDraw.Draw(img)
                draw.rectangle([0, 0, W, 7], fill=(240, 240, 240))          # a subtitle strip, top
                draw.rectangle([0, H - 6, W, H], fill=(30, 30, 30))          # a progress bar, bottom
                x = 4 + 3 * min(i, 6) - 3 * max(0, i - 6) + (30 if i == 13 else 0)
                draw.rectangle([x, 16, x + SQUARE, 16 + SQUARE], fill=(240, 236, 220))
                img.save(folder / f"f{i:03d}.png")
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--name", "text", "--out", str(out)])
            self.assertEqual(0, code, printed)
            numbers = json.loads((out / "text" / "numbers.json").read_text())
            self.assertEqual({"height": 0.6, "width": 0.8}, numbers["band"])
            self.assertEqual(13, numbers["contact"]["frame"], printed)
            self.assertIn("middle band", printed)


class SegmentTest(unittest.TestCase):
    def two_swings(self, folder: Path) -> None:
        folder.mkdir(parents=True)
        xs = []
        x = 4
        for _ in range(10):
            xs.append(x)
            x += 2
        for _ in range(3):                                # 10..12: a swing back left
            xs.append(x)
            x -= 2
        xs.append(x + 26)                                  # 14: spike
        for _ in range(6):
            x += 2
            xs.append(x)
        xs.append(-100)                                    # 21: cut marker handled below
        for i, px in enumerate(xs[:21]):
            frame(px).save(folder / f"f{i:03d}.png")
        for i in range(21, 33):                            # 21: cut, then a second swing at 27
            img = Image.new("RGB", (W, H), (200, 198, 190))
            px = 4 + 3 * (i - 21) + (24 if i == 27 else 0)
            ImageDraw.Draw(img).rectangle([px, 16, px + SQUARE, 16 + SQUARE], fill=(20, 22, 26))
            img.save(folder / f"f{i:03d}.png")

    def test_a_segment_reports_one_move_and_its_four_numbers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            self.two_swings(folder)
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--fps", "10", "--name", "two",
                                 "--segment", "1.0:2.0", "--out", str(out)])
            self.assertEqual(0, code, printed)
            numbers = json.loads((out / "two" / "numbers.json").read_text())
            seg = numbers["segments"][0]
            self.assertEqual((10, 20), (seg["first_frame"], seg["last_frame"]))
            self.assertEqual(11, seg["frames"])
            self.assertAlmostEqual(1.1, seg["seconds"], places=2)
            self.assertEqual(13, seg["contact"]["frame"], printed)
            self.assertIsNotNone(seg["chamber"])
            self.assertIsNotNone(seg["follow_end"])
            self.assertIn("1.00 to 2.00 s: 11 frames", printed)

    def test_two_segments_report_two_moves(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            self.two_swings(folder)
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--fps", "10", "--name", "two",
                                 "--segment", "1.0:2.0", "--segment", "2.2:3.0", "--out", str(out)])
            self.assertEqual(0, code, printed)
            numbers = json.loads((out / "two" / "numbers.json").read_text())
            self.assertEqual(2, len(numbers["segments"]))
            self.assertEqual(13, numbers["segments"][0]["contact"]["frame"])
            self.assertGreaterEqual(numbers["segments"][1]["first_frame"], 22)
            self.assertIn("2.20 to 3.00 s", printed)

    def test_a_segment_with_no_motion_says_so(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            write_folder(folder, [10] * 12)
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--fps", "10", "--name", "still",
                                 "--segment", "0.4:0.8", "--out", str(out)])
            self.assertEqual(3, code)
            self.assertIn("no motion found", printed)


if __name__ == "__main__":
    unittest.main()
