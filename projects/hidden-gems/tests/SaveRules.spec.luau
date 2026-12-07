--!strict
-- Headless spec for the save policy: an unreadable save is never overwritten.

local SaveRules = require("../src/shared/SaveRules")

local failures = 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("dirty and readable saves", SaveRules.decide(true, true) == "save")
check("clean and readable skips", SaveRules.decide(false, true) == "skip_clean")
check("dirty but unreadable does not save", SaveRules.decide(true, false) == "skip_unreadable")
check("clean and unreadable does not save", SaveRules.decide(false, false) == "skip_unreadable")
check("unreadable is checked before clean", SaveRules.decide(false, false) ~= "skip_clean")

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("save rules spec: %d failed", failures))
end
