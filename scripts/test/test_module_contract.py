"""The restored modules and the grade rule, checked against `docs/MODULE-CONTRACT.md`.

`Mining` is the recovered file byte for byte plus the documented PASS 301 fragment rule (`Mining.FRAGMENTS`
and `Mining.fragments`), and it loads its Config with `script.Parent.Config`.
The Luau CLI has no `script` and sandboxes every module, so the module cannot be required headless.
This test therefore builds a harness directory: a stub `Config.luau`, a copy of the shipped
`Mining.luau` whose single require path is rewritten to `./Config`, and a spec. Nothing else differs,
and a separate test pins the shipped file to the recovered file byte for byte plus that one documented block.

`Nodes` and `GradeLabel` are required directly: `Nodes.build(root)` takes the root, and `GradeLabel`
is pure.

The specs need the `luau` binary from `.tools/` (`bash scripts/setup_tools.sh luau`); when it is
missing they skip, the same way the picture tests skip without Pillow.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
RECOVERED_MINING = BETA / "extracted" / "village" / "scripts" / "34_ReplicatedStorage__Shared__Mining.luau"

CONFIG_STUB = """return {
	tierWeights = { 50, 27, 14, 7, 2 },
	gradeWeights = { 40, 30, 18, 9, 3 },
	gradeNames = { "I", "II", "III", "IV", "V" },
	coreChance = 1 / 3,
	nodes = { tier1 = { hits = 3 } },
}
"""

MINING_SPEC = """local Mining = require("./Mining")
local names = { "I", "II", "III", "IV", "V" }
local passed, failed = 0, 0
local function check(name, ok, detail)
	if ok then
		passed += 1
		print("ok   " .. name)
	else
		failed += 1
		print("FAIL " .. name .. " " .. tostring(detail))
	end
end

check("makeCore is a function", type(Mining.makeCore) == "function")
check("oddsOneIn is a function", type(Mining.oddsOneIn) == "function")

for i = 1, 200 do
	local core = Mining.makeCore("tier1", 0.5, (i - 0.5) / 200)
	check("core " .. i .. ": grade is a number 1..5",
		type(core.grade) == "number" and core.grade >= 1 and core.grade <= 5 and core.grade == math.floor(core.grade),
		tostring(core.grade))
	check("core " .. i .. ": gradeName matches grade", core.gradeName == names[core.grade],
		tostring(core.grade) .. "/" .. tostring(core.gradeName))
end

local named = Mining.makeCore("seam", 0.9, 0.5)
check("explicit core has a name", type(named.gradeName) == "string" and named.gradeName ~= "")
check("explicit core label names tier and grade",
	named.label == string.format("Tier %d core (%s)", named.tier, named.gradeName), tostring(named.label))
check("explicit core keeps its kind", named.fromKind == "seam")
check("a roll of 1.5 is refused", pcall(function() Mining.makeCore("tier1", 1.5, 0.5) end) == false)
check("oddsOneIn(1) is total/weight", math.abs(Mining.oddsOneIn(1) - 100 / 50) < 0.0001, tostring(Mining.oddsOneIn(1)))
check("oddsOneIn(5) is total/weight", math.abs(Mining.oddsOneIn(5) - 100 / 2) < 0.0001, tostring(Mining.oddsOneIn(5)))

print(string.format("mining spec: %d passed, %d failed", passed, failed))
if failed > 0 then error("mining spec failed") end
"""


def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau")


class ModuleContract(unittest.TestCase):
    def setUp(self) -> None:
        self.binary = _luau()
        if not self.binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")

    def _run(self, cwd: Path, spec: Path) -> str:
        result = subprocess.run(
            [self.binary, str(spec)], cwd=cwd, capture_output=True, text=True, timeout=120
        )
        self.assertEqual(result.returncode, 0, f"{spec.name} failed:\n{result.stdout}\n{result.stderr}")
        self.assertIn("0 failed", result.stdout, f"{spec.name} reported failures:\n{result.stdout}")
        return result.stdout

    def test_mining_is_the_recovered_file(self) -> None:
        shipped = (BETA / "src" / "shared" / "Mining.luau").read_bytes()
        recovered = RECOVERED_MINING.read_bytes()
        fragment_rule = (
            b"-- PASS 301: WHAT A CORE PAYS IN FRAGMENTS, BY GRADE. Grade I pays 1 and grade II pays 2; a grade never pays\n"
            b"-- less than the grade below it, so III, IV and V hold at 2 until the board sets them. One row per grade name.\n"
            b"Mining.FRAGMENTS = { I = 1, II = 2, III = 2, IV = 2, V = 2 }\n"
            b"\n"
            b"function Mining.fragments(gradeName: string): number\n"
            b"\treturn Mining.FRAGMENTS[gradeName] or 1\n"
            b"end\n"
            b"\n"
        )
        self.assertIn(fragment_rule, shipped, "src/shared/Mining.luau must keep the PASS 301 fragment rule")
        self.assertEqual(
            recovered,
            shipped.replace(fragment_rule, b"", 1),
            "src/shared/Mining.luau must be the recovered file byte for byte apart from the PASS 301 fragment rule",
        )

    def test_make_core_grade_is_a_number_and_the_name_matches(self) -> None:
        source = (BETA / "src" / "shared" / "Mining.luau").read_text(encoding="utf-8")
        self.assertIn("require(script.Parent.Config)", source)
        harness = source.replace("require(script.Parent.Config)", 'require("./Config")')
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "Config.luau").write_text(CONFIG_STUB, encoding="utf-8")
            (folder / "Mining.luau").write_text(harness, encoding="utf-8")
            (folder / "spec.luau").write_text(MINING_SPEC, encoding="utf-8")
            out = self._run(folder, folder / "spec.luau")
        self.assertIn("gradeName matches grade", out)

    def test_nodes_adopts_and_never_destroys(self) -> None:
        out = self._run(BETA, BETA / "tests" / "nodes.spec.luau")
        self.assertIn("build returns 3 children", out)
        self.assertIn("nothing was destroyed", out)

    def test_the_grade_rule_reads_the_name_and_falls_back(self) -> None:
        out = self._run(BETA, BETA / "tests" / "grade.spec.luau")
        self.assertIn("gradeName is used when it is there", out)
        self.assertIn("a bare number falls back to the number", out)

    def test_claim_and_shop_read_grade_name(self) -> None:
        claim = (BETA / "src" / "server" / "Claim.luau").read_text(encoding="utf-8")
        shop = (BETA / "src" / "server" / "Shop.luau").read_text(encoding="utf-8")
        for name, text in (("Claim", claim), ("Shop", shop)):
            self.assertIn("GradeLabel.of(core)", text, f"{name} must read the grade through GradeLabel")
            self.assertNotIn("tostring(core.grade or", text, f"{name} still compares the number against a name")

    def test_nodes_has_no_destroy_and_creates_nothing(self) -> None:
        source = (BETA / "src" / "server" / "Nodes.luau").read_text(encoding="utf-8")
        self.assertNotIn(":Destroy(", source)
        self.assertNotIn("Instance.new", source)


if __name__ == "__main__":
    unittest.main()
