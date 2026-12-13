"""The pass-160 shot command, run offline against a fake bridge.

Three cases the owner asked for: a bridge that is down exits 3 and changes nothing; a good run prints the six
paths in order and puts the values back; a run with one failed picture names it and still puts the values back.
"""
from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import juice_shots  # noqa: E402

ORDER = ["aura", "trail", "flash", "number", "crit", "banner"]


class FakeBridge:
    def __init__(self, down: bool = False, capture_fails: str | None = None) -> None:
        self.down = down
        self.capture_fails = capture_fails
        self.calls: list[tuple[str, str]] = []
        self.captures: list[str] = []
        self.sleeps: list[float] = []

    # -- the tunnel
    def probe(self) -> str:
        self.calls.append(("probe", ""))
        if self.down:
            raise juice_shots.BridgeDown("timed out after 20 s")
        return "Edit"

    def edit(self, code: str) -> str:
        self.calls.append(("edit", code))
        if "return string.format(\"stage ok" in code:
            return "stage ok face 4420.00,14.20,699.20"
        if "teardown ok" in code:
            return "teardown ok"
        if "string true true" in code or "tostring(mod ~= nil)" in code:
            return "true true"
        return "ok"

    def server(self, code: str) -> str:
        self.calls.append(("server", code))
        return "ok"

    def client(self, code: str) -> str:
        self.calls.append(("client", code))
        if "values restored" in code:
            return "values restored"
        if "shot values on" in code:
            return "shot values on: trail 3.0 s, flash 2.4 s at 3.2, number 3.5 s, banner 4.0 s, aura 2.4"
        if "client reloaded" in code:
            return "client reloaded"
        return "camera"

    def start_play(self) -> str:
        self.calls.append(("play", "start"))
        return "Game Started"

    def stop_play(self) -> str:
        self.calls.append(("play", "stop"))
        return "Game Stopped"

    def capture(self, name: str, camera, look) -> bytes:
        self.calls.append(("capture", name))
        if name == self.capture_fails:
            raise RuntimeError("no image in the answer")
        self.captures.append(name)
        return b"png:" + name.encode()

    def push(self, place_path: str, source: str, datamodel: str = "Edit") -> str:
        self.calls.append(("push", place_path))
        return "pushed"

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(seconds)


def quiet() -> io.StringIO:
    return io.StringIO()


class BridgeDownTest(unittest.TestCase):
    def test_a_down_bridge_exits_three_and_writes_nothing(self) -> None:
        bridge = FakeBridge(down=True)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "shots"
            with contextlib.redirect_stdout(quiet()) as printed:
                code = juice_shots.main([], bridge_factory=lambda: bridge, out_dir=out)
            self.assertEqual(code, 3)
            self.assertIn("bridge down", printed.getvalue())
            self.assertFalse(out.exists() or any(out.rglob("*")) if out.exists() else False)
            self.assertEqual([name for name, _ in bridge.calls], ["probe"], "nothing may run after a failed probe")

    def test_check_reports_the_mode_and_exits_zero(self) -> None:
        bridge = FakeBridge()
        with contextlib.redirect_stdout(quiet()) as printed:
            code = juice_shots.main(["--check"], bridge_factory=lambda: bridge, out_dir=Path(tempfile.mkdtemp()))
        self.assertEqual(code, 0)
        self.assertIn("bridge up (Edit)", printed.getvalue())
        self.assertEqual([name for name, _ in bridge.calls], ["probe"], "--check must not touch the place")


class GoodRunTest(unittest.TestCase):
    def test_six_paths_in_order_and_the_values_go_back(self) -> None:
        bridge = FakeBridge()
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "shots"
            with contextlib.redirect_stdout(quiet()) as printed:
                code = juice_shots.main([], bridge_factory=lambda: bridge, out_dir=out)
            self.assertEqual(code, 0)
            self.assertEqual(bridge.captures, ORDER)
            text = printed.getvalue()
            for name in ORDER:
                self.assertIn(name + ".png", text, name)
            self.assertIn("shot-only:", text)
            self.assertIn("real values put back:", text)
            self.assertIn("nothing saved", text)
            self.assertEqual(len(list(out.glob("*.png"))), 6)
            kinds = [name for name, _ in bridge.calls]
            self.assertIn("play", kinds)
            restored = [code_text for kind, code_text in bridge.calls if kind == "client" and "values restored" in code_text]
            self.assertEqual(len(restored), 1, "the shot values must be put back exactly once")
            self.assertEqual(bridge.calls[-1][0], "edit", "the stage comes down last")

    def test_the_shot_values_carry_no_placeholder(self) -> None:
        # a placeholder inside a placeholder (FLASH_S inside FLASH_SIZE) once shipped as "2.4IZE" and read as a
        # Luau error, so every name is spelled out and every substitution is checked
        bridge = FakeBridge()
        with tempfile.TemporaryDirectory() as tmp:
            with contextlib.redirect_stdout(quiet()):
                juice_shots.main([], bridge_factory=lambda: bridge, out_dir=Path(tmp) / "shots")
        sent = [c for kind, c in bridge.calls if kind == "client" and "shot values on" in c]
        self.assertEqual(len(sent), 1)
        code = sent[0]
        for value in ("3.0", "2.4", "3.2", "3.5", "4.0"):
            self.assertIn(value, code)
        for wrong in ("FLASH", "NUMBER_", "BANNER_", "TRAIL_L", "AURA_B"):
            self.assertNotIn(wrong, code, wrong + " was left in the shot values")

    def test_the_waits_are_read_from_the_clip(self) -> None:
        times = juice_shots.clip_times()
        self.assertEqual(times["fps"], 30)
        self.assertAlmostEqual(times["contact"], 0.2333, places=3)
        self.assertAlmostEqual(times["length"], 0.6667, places=3)
        wait = juice_shots.waits(times)
        self.assertEqual(set(wait), {"trail", "flash", "number", "crit", "banner"})
        self.assertGreater(wait["trail"], times["contact"])
        self.assertGreater(wait["number"], wait["flash"])


class FailedPictureTest(unittest.TestCase):
    def test_a_failed_picture_is_named_and_the_values_still_go_back(self) -> None:
        bridge = FakeBridge(capture_fails="flash")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "shots"
            with contextlib.redirect_stdout(quiet()) as printed:
                code = juice_shots.main([], bridge_factory=lambda: bridge, out_dir=out)
            self.assertEqual(code, 1)
            text = printed.getvalue()
            self.assertIn("FAILED flash", text)
            for name in ORDER:
                if name != "flash":
                    self.assertIn(name + ".png", text, name)
            self.assertNotIn("flash.png", text)
            self.assertIn("real values put back:", text)
            restored = [c for kind, c in bridge.calls if kind == "client" and "values restored" in c]
            self.assertEqual(len(restored), 1)
            self.assertEqual(bridge.calls[-1][0], "edit")
            self.assertEqual(len(list(out.glob("*.png"))), 5)


if __name__ == "__main__":
    unittest.main()
