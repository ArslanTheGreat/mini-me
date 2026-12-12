--!nocheck
-- scripts/check_zones.luau
-- Exercises the real ReplicatedStorage/Shared/Zones module headless: a point's light comes from the volume it
-- is inside, not from a global height. Run from the repo root:
--   ./.tools/luau scripts/check_zones.luau           (table)
--   ./.tools/luau scripts/check_zones.luau -a --json (for the test gate)

local Zones = require("../projects/hidden-gems-beta/src/shared/Zones")

local wantJson = false
for _, arg in ipairs({ ... }) do
	if arg == "--json" then
		wantJson = true
	end
end

local CASES = {
	{ name = "standing in the village", at = { x = 0, y = 12, z = 0 }, want = "surface", dark = false },
	{ name = "inside the mine shaft", at = { x = 0, y = -20, z = 20 }, want = "mine", dark = true },
	{ name = "on cavern tier 2", at = { x = 12, y = -75, z = 8 }, want = "cavern", dark = true },
	{ name = "deep, far outside the workings", at = { x = 900, y = -140, z = 900 }, want = "surface", dark = false },
	{ name = "just under the mouth, in the pit", at = { x = 0, y = -7, z = 0 }, want = "mine", dark = true },
	{ name = "just above the mouth", at = { x = 0, y = -5, z = 0 }, want = "surface", dark = false },
}

local failures = 0
for _, case in ipairs(CASES) do
	local got = Zones.of(case.at)
	local dark = Zones.isDark(got)
	local ok = got == case.want and dark == case.dark
	if not ok then
		failures += 1
	end
	if not wantJson then
		print(string.format("%-34s y=%4d  zone=%-7s dark=%-5s %s", case.name, case.at.y, got, tostring(dark),
			ok and "ok" or ("WANT " .. case.want)))
	end
	case.got = got
	case.ok = ok
end

if wantJson then
	print("{")
	print('  "cases": [')
	for i, case in ipairs(CASES) do
		print(string.format('    {"name": "%s", "y": %d, "got": "%s", "ok": %s}%s', case.name, case.at.y,
			case.got, tostring(case.ok), i < #CASES and "," or ""))
	end
	print("  ],")
	print(string.format('  "failures": %d', failures))
	print("}")
else
	print(string.rep("-", 66))
	print(string.format("%d case(s), %d failure(s)", #CASES, failures))
end
