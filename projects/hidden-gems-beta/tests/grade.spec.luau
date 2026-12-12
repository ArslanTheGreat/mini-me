-- Unit tests for the grade rule Claim and Shop both call. Run: ../../.tools/luau tests/grade.spec.luau
-- GradeLabel is pure, so this runs outside Studio with no stubs.

local GradeLabel = require("../src/shared/GradeLabel")

local passed, failed = 0, 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		passed += 1
		print(string.format("ok   %s", name))
	else
		failed += 1
		print(string.format("FAIL %s %s", name, detail or ""))
	end
end

-- 1. the real shape: gradeName wins over the number
local full = { tier = 2, grade = 3, gradeName = "III", fromKind = "tier1", label = "Tier 2 core (III)" }
check("gradeName is used when it is there", GradeLabel.of(full) == "III", "got " .. tostring(GradeLabel.of(full)))
check("the number is not used against a name", GradeLabel.of(full) ~= "3")

-- 2. a core that has only the number still gives a string, no crash
local bare = { tier = 1, grade = 3 }
check("a bare number falls back to the number", GradeLabel.of(bare) == "3", "got " .. tostring(GradeLabel.of(bare)))
check("a bare number never errors", type(GradeLabel.of(bare)) == "string")

-- 3. a gradeName string that is empty is treated as missing
check("empty gradeName falls back", GradeLabel.of({ grade = 2, gradeName = "" }) == "2")

-- 4. nothing usable gives "I", the lowest name
check("an empty core gives I", GradeLabel.of({}) == "I")
check("nil gives I", GradeLabel.of(nil) == "I")
check("a string gives I", GradeLabel.of("III") == "I")

print(string.format("grade spec: %d passed, %d failed", passed, failed))
if failed > 0 then
	error("grade spec failed")
end
