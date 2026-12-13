"""The clip tool: a known spike lands on its known frame, a cut is not a contact, and a real fixture passes.

Every synthetic frame here is written as a PGM by plain Python, and the tool reads it with plain
Python. No numpy, no PIL, no ffmpeg: the same conditions as the machine the owner runs it on.
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import clip_poses  # noqa: E402

W, H, SQUARE = 96, 48, 12
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "seraph"
EXPECTED = FIXTURE / "expected.json"


def pgm(path: Path, pixels: bytes, width: int = W, height: int = H) -> None:
    path.write_bytes(b"P5\n%d %d\n255\n" % (width, height) + pixels)


def blank(width: int = W, height: int = H, value: int = 20) -> bytearray:
    return bytearray(bytes([value]) * (width * height))


def square(px: bytearray, x: int, y: int = 16, size: int = SQUARE, value: int = 240,
           width: int = W) -> bytearray:
    for row in range(y, y + size):
        base = row * width
        for col in range(x, x + size):
            px[base + col] = value
    return px


def frame_bytes(x: int, y: int = 16, background: int = 20) -> bytes:
    return bytes(square(blank(value=background), x, y))


def write_folder(folder: Path, xs: list[int]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for i, x in enumerate(xs):
        pgm(folder / f"f{i:03d}.pgm", frame_bytes(x))


def swing_clip(folder: Path) -> int:
    """A move with a known shape: right, left, a hard spike, follow, left, then still."""
    xs, x = [], 4
    for _ in range(7):
        xs.append(x)
        x += 3
    for _ in range(6):
        xs.append(x)
        x -= 3
    x += 30                            # frame 13: the spike, the biggest change in the clip
    xs.append(x)
    for _ in range(7):
        x += 2
        xs.append(x)
    for _ in range(5):
        x -= 2
        xs.append(x)
    for _ in range(4):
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


class ReaderTest(unittest.TestCase):
    """No package: the three file forms are read by the tool itself."""

    def test_pgm_is_read(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "f.pgm"
            pgm(path, frame_bytes(10))
            width, height, grey = clip_poses.read_frame(path)
            self.assertEqual((W, H), (width, height))
            self.assertEqual(240, grey[16 * W + 10])

    def test_ppm_is_read_as_grey(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "f.ppm"
            body = bytearray()
            for _ in range(W * H):
                body += bytes((20, 40, 60))
            path.write_bytes(b"P6\n%d %d\n255\n" % (W, H) + bytes(body))
            width, height, grey = clip_poses.read_frame(path)
            self.assertEqual((W, H), (width, height))
            self.assertEqual((20 * 77 + 40 * 150 + 60 * 29) >> 8, grey[0])

    def test_png_made_by_the_tool_is_read_back(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "f.png"
            rgb = bytearray(b"\x0a" * (64 * 32 * 3))
            rgb[0:3] = bytes((255, 255, 255))
            clip_poses.write_png(path, 64, 32, rgb)
            width, height, grey = clip_poses.read_frame(path)
            self.assertEqual((64, 32), (width, height))
            self.assertEqual(255, grey[0])
            self.assertEqual(10, grey[-1])

    def test_a_frame_it_cannot_read_names_the_file_and_stops(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            folder.mkdir()
            pgm(folder / "f000.pgm", frame_bytes(10))
            (folder / "f001.pgm").write_bytes(b"P5\n96 48\n255\nshort")
            (folder / "f002.png").write_bytes(b"\x89PNG\r\n\x1a\nbroken")
            code, printed = run(["--frames", str(folder), "--name", "bad", "--out", tmp])
            self.assertEqual(2, code, printed)
            self.assertIn("cannot read this frame", printed)
            self.assertIn("f001.pgm", printed)
            self.assertIn("does not guess", printed)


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
            self.assertIsNotNone(numbers["chamber"])
            self.assertIsNotNone(numbers["follow_end"])
            self.assertLess(numbers["chamber"]["frame"], numbers["contact"]["frame"])
            self.assertGreater(numbers["follow_end"]["frame"], numbers["contact"]["frame"])

    def test_the_contact_sheet_holds_one_tile_per_frame(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            swing_clip(folder)
            out = Path(tmp) / "captures"
            run(["--frames", str(folder), "--name", "swing", "--out", str(out)])
            sheet = out / "swing" / "frames.png"
            self.assertTrue(sheet.is_file())
            width, height, _grey = clip_poses.read_frame(sheet)
            frames = len(clip_poses.frames_in(folder))
            cols = min(clip_poses.COLUMNS, frames)
            self.assertEqual(cols * W + (cols + 1) * clip_poses.TILE_GAP, width)
            self.assertGreater(height, (frames // clip_poses.COLUMNS) * clip_poses.LABEL_BAR)


class PhoneClipTest(unittest.TestCase):
    def test_a_cut_is_not_a_contact(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            folder.mkdir()
            for i in range(10):
                pgm(folder / f"f{i:03d}.pgm", frame_bytes(4 + 2 * i))
            for i in range(10, 21):
                px = blank(value=210)
                square(px, 6 + (30 if i >= 13 else 0) + 2 * max(0, i - 13), value=20)
                pgm(folder / f"f{i:03d}.pgm", bytes(px))
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--name", "cut", "--fps", "10", "--out", str(out)])
            self.assertEqual(0, code, printed)
            numbers = json.loads((out / "cut" / "numbers.json").read_text())
            self.assertEqual([10], numbers["cuts"], printed)
            self.assertEqual(13, numbers["contact"]["frame"], printed)
            self.assertIn("cuts, not moves", printed)

    def test_burned_in_text_is_outside_the_measurement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            folder.mkdir()
            for i in range(21):
                px = blank()
                for col in range(W):                      # a subtitle strip, top
                    px[2 * W + col] = 240
                for col in range(W):                      # a progress bar, bottom
                    px[(H - 3) * W + col] = 30
                x = 4 + 3 * min(i, 6) - 3 * max(0, i - 6) + (30 if i == 13 else 0)
                square(px, x)
                pgm(folder / f"f{i:03d}.pgm", bytes(px))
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
        xs, x = [], 4
        for _ in range(10):
            xs.append(x)
            x += 2
        for _ in range(3):
            xs.append(x)
            x -= 2
        xs.append(x + 26)                                  # frame 13: the first swing's spike
        for _ in range(6):
            x += 2
            xs.append(x)
        write_folder(folder, xs[:20])
        for i in range(20, 33):                            # frame 20: a cut, then a second swing
            px = blank(value=200)
            px = square(px, 4 + 3 * (i - 20) + (24 if i == 27 else 0), value=20)
            pgm(folder / f"f{i:03d}.pgm", bytes(px))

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


class StillClipTest(unittest.TestCase):
    def test_a_still_clip_reports_no_motion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            write_folder(folder, [10] * 12)
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--name", "still", "--out", str(out)])
            self.assertEqual(3, code)
            self.assertIn("no motion found", printed)
            numbers = json.loads((out / "still" / "numbers.json").read_text())
            self.assertFalse(numbers["motion_found"])
            self.assertIsNone(numbers["contact"])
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
            self.assertEqual(frames, sorted(set(frames)))
            self.assertEqual(0, frames[0])
            self.assertEqual(numbers["frames"] - 1, frames[-1])
            for row in numbers["table"]:
                self.assertIn(row["label"], clip_poses.LABELS)
                self.assertTrue(row["why"])
            labels = [row["label"] for row in numbers["table"]]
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

    def test_no_package_is_imported(self) -> None:
        source = (ROOT / "scripts" / "clip_poses.py").read_text()
        for banned in ("import numpy", "from numpy", "import PIL", "from PIL"):
            self.assertNotIn(banned, source, "the tool must run on a plain Python 3")

    def test_an_mp4_without_ffmpeg_says_one_line_and_stops(self) -> None:
        if clip_poses.shutil.which("ffmpeg"):
            self.skipTest("ffmpeg is installed here, so the mp4 path runs for real")
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "clip.mp4"
            clip.write_bytes(b"not really a video")
            code, printed = run(["--mp4", str(clip), "--out", tmp])
            self.assertEqual(2, code)
            self.assertIn("frame folder", printed)


class RealFixtureTest(unittest.TestCase):
    """Six real frames of a swing, held in the repo, so the whole path is checked on footage."""

    def test_the_fixture_holds_real_frames(self) -> None:
        frames = clip_poses.frames_in(FIXTURE)
        self.assertEqual(6, len(frames), "the fixture must hold six frames")
        self.assertTrue(EXPECTED.is_file(), "the expected output must sit beside the frames")
        size = sum(p.stat().st_size for p in frames) + EXPECTED.stat().st_size
        self.assertLess(size, 200_000, f"the fixture must stay under 200 KB, it is {size}")

    def test_the_tool_prints_the_expected_numbers_on_the_fixture(self) -> None:
        expected = json.loads(EXPECTED.read_text())
        with tempfile.TemporaryDirectory() as tmp:
            code, printed = run(["--frames", str(FIXTURE), "--fps", str(expected["fps"]),
                                 "--name", "seraph", "--out", tmp])
            self.assertEqual(0, code, printed)
            numbers = json.loads((Path(tmp) / "seraph" / "numbers.json").read_text())
            self.assertEqual(expected["cuts"], numbers["cuts"], printed)
            self.assertEqual(expected["contact"]["frame"], numbers["contact"]["frame"], printed)
            self.assertEqual(expected["chamber"], numbers["chamber"], printed)
            self.assertEqual(expected["follow_end"], numbers["follow_end"], printed)
            self.assertEqual(expected["table"], numbers["table"], printed)
            self.assertEqual(expected["frames"], numbers["frames"])

class TurnaroundBarTest(unittest.TestCase):
    """A slow windup must be found; noise alone must not make a turnaround."""

    def build(self, folder: Path, steps: list[float], width: int = 120, height: int = 60) -> None:
        folder.mkdir(parents=True, exist_ok=True)
        x = 20.0
        xs = []
        for step in steps:
            x += step
            xs.append(round(x))
        for i, px in enumerate(xs):
            buf = bytearray([25] * (width * height))
            for row in range(22, 34):
                for col in range(max(0, px), min(width, px + 12)):
                    buf[row * width + col] = 235
            pgm(folder / f"f{i:03d}.pgm", bytes(buf), width, height)

    def test_a_slow_windup_is_a_turn(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            self.build(folder, [-1, -1, -1, 10, 2, 1, 1])
            out = Path(tmp) / "captures"
            code, printed = run(["--frames", str(folder), "--fps", "30", "--name", "slow", "--out", str(out)])
            self.assertEqual(0, code, printed)
            numbers = json.loads((out / "slow" / "numbers.json").read_text())
            self.assertIsNotNone(numbers["chamber"], printed)
            self.assertLess(numbers["chamber"]["frame"], numbers["contact"]["frame"])

    def test_a_forward_only_move_has_no_turn(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "frames"
            self.build(folder, [6, 6, 6, 6, 6, 1, 1])
            out = Path(tmp) / "captures"
            run(["--frames", str(folder), "--fps", "30", "--name", "oneway", "--out", str(out)])
            numbers = json.loads((out / "oneway" / "numbers.json").read_text())
            self.assertIsNone(numbers["chamber"], "a move that never reverses must not report a chamber")


if __name__ == "__main__":
    unittest.main()
