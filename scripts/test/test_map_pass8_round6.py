"""Pass 8 round 6: the creature kind alias table lives once in Shared/CreatureKinds."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SHARED = SRC / "shared" / "CreatureKinds.luau"
LIFE = SRC / "server" / "CreatureLife.luau"
SHELLS = SRC / "server" / "CreatureShells.luau"
IDLE = SRC / "client" / "CreatureIdle.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.shared = SHARED.read_text(encoding="utf-8")
        self.modules = {
            "CreatureLife": LIFE.read_text(encoding="utf-8"),
            "CreatureShells": SHELLS.read_text(encoding="utf-8"),
            "CreatureIdle": IDLE.read_text(encoding="utf-8"),
        }

    def test_shared_module_holds_every_alias(self) -> None:
        for phrase in (
            'bat = "CaveBat"', 'moth = "LanternMoth"', 'glowmoth = "LanternMoth"',
            'beetle = "GeodeGrub"', 'rockbeetle = "GeodeGrub"', 'grub = "GeodeGrub"',
            'crab = "CaveCrab"', 'crystalcrab = "CaveCrab"', 'skitter = "SandSkitter"',
            'mundanelion = "Mundane_Lion"',
        ):
            self.assertIn(phrase, self.shared, phrase)
        self.assertIn("CreatureKinds.ALIASES = {", self.shared)

    def test_no_module_redeclares_the_alias_table(self) -> None:
        for name, source in self.modules.items():
            self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CreatureKinds"))', source, name)
            self.assertRegex(source, r'local (ALIASES|KIND_ALIASES) = (CreatureKinds\.ALIASES|ALIASES)', name)
            self.assertNotIn('beetle = "GeodeGrub"', source, name)
            self.assertNotIn('rockbeetle = "GeodeGrub"', source, name)
            self.assertNotIn('moth = "LanternMoth"', source, name)
            self.assertNotIn("local KIND_ALIASES = {", source, name)

    def test_shared_module_resolves_names_headless(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        body = self.shared.rstrip().removesuffix("return CreatureKinds")
        spec = body + r"""
local function want(ok, what) if not ok then error("BAD " .. what) end end
local A = CreatureKinds.ALIASES
want(A.rockbeetle == "GeodeGrub", "rockbeetle maps to GeodeGrub")
want(A.grub == "GeodeGrub", "grub maps to GeodeGrub")
want(A.glowmoth == "LanternMoth", "glowmoth maps to LanternMoth")
want(A.moth == "LanternMoth", "moth maps to LanternMoth")
want(A.crystalcrab == "CaveCrab", "crystalcrab maps to CaveCrab")
want(A.sandskitter == "SandSkitter", "sandskitter maps to SandSkitter")
want(A.mundanelion == "Mundane_Lion", "Mundane_Lion stays one kind")
want(CreatureKinds.slug("HG_Creature_W02_02_Moth") == "hgcreaturew0202moth", "slug drops spaces and underscores")
print("PASS8 R6 SHARED OK")
"""
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "shared86.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS8 R6 SHARED OK", run.stdout)


if __name__ == "__main__":
    unittest.main()
