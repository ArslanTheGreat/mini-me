"""Guard: the place-file reader pin and its snapshot proof stay recorded.

`plans/QUEUE-REPO.md` NEXT 1 asked for `rhr` 1.0.0rc1 beside `luau-lsp` 1.70.1 in
`scripts/setup_tools.sh` and a real `rhr layout` run on a snapshot export, not only the built
place. These tests read the files and run `.tools/rhr --version` when it is installed; they
never download anything.
"""
from __future__ import annotations

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SETUP = ROOT / "scripts" / "setup_tools.sh"
HUNT = ROOT / "docs" / "SKILLS-HUNT.md"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
RHR = ROOT / ".tools" / "rhr"


class PlaceReaderPin(unittest.TestCase):
    def test_setup_tools_pins_rhr_1_0_0rc1_beside_luau_lsp_1_70_1(self) -> None:
        text = SETUP.read_text(encoding="utf-8")
        self.assertIn('RHR_VERSION="${RHR_VERSION:-1.0.0rc1}"', text)
        self.assertIn('LUAU_LSP_VERSION="${LUAU_LSP_VERSION:-1.70.1}"', text)
        self.assertIn("roblox-headless-renderer==$RHR_VERSION", text)
        self.assertIn("expect_version rhr", text)
        self.assertRegex(text, r"(?m)^\s+rhr\)\s*$")
        wanted = re.search(r"wanted=\((rojo[^)]*)\)", text)
        self.assertIsNotNone(wanted, "scripts/setup_tools.sh has no default wanted list")
        self.assertIn("rhr", wanted.group(1).split())

    def test_skills_hunt_records_the_snapshot_run(self) -> None:
        text = HUNT.read_text(encoding="utf-8")
        self.assertIn("captures/snapshots/beta-v394.rbxl", text)
        self.assertIn("26836 instances", text)
        self.assertIn("unreadable: 0 nodes", text)
        self.assertIn("beta-v393.rbxl", text)

    def test_queue_repo_has_the_reader_in_done_not_next(self) -> None:
        text = QUEUE.read_text(encoding="utf-8")
        next_part = text.split("## NEXT", 1)[1]
        self.assertNotIn("Pin the place-file reader", next_part)
        done = text.split("## DONE", 1)[1].split("## NOW", 1)[0]
        self.assertIn("rhr", done)
        self.assertIn("26,836", done)

    def test_real_rhr_reports_the_pinned_version_if_installed(self) -> None:
        if not RHR.exists():
            self.skipTest("rhr not installed; run bash scripts/setup_tools.sh rhr")
        run = subprocess.run([str(RHR), "--version"], capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stderr)
        self.assertIn("rhr 1.0.0rc1", run.stdout)


if __name__ == "__main__":
    unittest.main()
