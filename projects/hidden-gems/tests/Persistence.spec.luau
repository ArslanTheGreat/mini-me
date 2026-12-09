--!strict
-- Headless integration spec for the load/save path with a fake store.
-- This is the rule that protects real player progress, not just the three-branch decision.

local Abyss = require("../src/shared/Abyss")
local Persistence = require("../src/shared/Persistence")

local failures = 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local function failing_store()
	local sets = 0
	local store = {
		get = function(_key: string): any
			error("DataStore read throttled")
		end,
		set = function(_key: string, _value: any)
			sets += 1
		end,
	}
	return store, function(): number
		return sets
	end
end

-- 1. A read that fails twice must disable writes, even after progress is made.
local store, sets = failing_store()
local values = Persistence.load("player_1", store, nil)
check("failed read is not marked loaded", not values.loadSucceeded)
values.gems = 99
values.dirty = true
check("failed read skips the save", Persistence.save("player_1", values, store) == "skipped")
check("failed read wrote nothing", sets() == 0, tostring(sets()))

-- 2. One transient failure recovers on the second read and becomes saveable.
local attempts = 0
local waits = 0
local flaky = {
	get = function(_key: string): any
		attempts += 1
		if attempts == 1 then
			error("once")
		end
		return {
			gems = 7.9,
			pickaxe = 3,
			discovered = { mica = true, sable = true, bogus = true },
			equipped = "sable",
		}
	end,
	set = function(_key: string, _value: any) end,
}
local recovered = Persistence.load("player_2", flaky, function(seconds: number)
	waits += 1
	check("retry waits one second", seconds == 1, tostring(seconds))
end)
check("second read succeeds", recovered.loadSucceeded)
check("gems are floored", recovered.gems == 7, tostring(recovered.gems))
check("pickaxe is loaded", recovered.pickaxe == 3, tostring(recovered.pickaxe))
check("known discoveries load", recovered.discovered.mica and recovered.discovered.sable)
check("unknown discovery ids are dropped", not recovered.discovered.bogus)
check("equipped gem loads", recovered.equipped == "sable")
check("one retry wait", waits == 1, tostring(waits))
recovered.dirty = true
check("recovered state saves", Persistence.save("player_2", recovered, flaky) == "saved")
check("save clears dirty", not recovered.dirty)

-- 3. Clean state is skipped; a write failure is reported, not hidden.
local clean = Persistence.defaults()
clean.loadSucceeded = true
check("clean state skips", Persistence.save("player_3", clean, flaky) == "skipped")

local write_fail = {
	get = function(_key: string): any
		return {}
	end,
	set = function(_key: string, _value: any): ()
		error("write failed")
	end,
}
local dirty = Persistence.load("player_4", write_fail, nil)
dirty.dirty = true
check("failed write is reported", Persistence.save("player_4", dirty, write_fail) == "failed")
check("failed write keeps dirty", dirty.dirty)

-- 4. Bad values are clamped, not trusted.
local bad = Persistence.load("player_5", {
	get = function(_key: string): any
		return { gems = -10, pickaxe = 0, discovered = {}, equipped = "not-a-gem" }
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("negative gems clamp to zero", bad.gems == 0, tostring(bad.gems))
check("pickaxe clamps to one", bad.pickaxe == 1, tostring(bad.pickaxe))
check("unknown equipped clears", bad.equipped == nil)

-- 5. visited territories are a travel log, validated against the Atlas.
check("a new save starts in the quarry", bad.visited.quarry == true)
local travelled = Persistence.load("player_7", {
	get = function(_key: string): any
		return { visited = { quarry = true, hollow = true, bogus = true, meridian = false } }
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("valid visits load", travelled.visited.quarry == true and travelled.visited.hollow == true)
check("unknown visits are dropped", not travelled.visited.bogus)
check("false visits are dropped", not travelled.visited.meridian)
check("first visit marks dirty", Persistence.visit(travelled, "meridian") and travelled.dirty)
check("new visit is recorded", travelled.visited.meridian == true)
check("second visit is not a change", not Persistence.visit(travelled, "meridian"))
check("unknown visit is ignored", not Persistence.visit(travelled, "bogus"))
local saved = Persistence.snapshot(travelled)
check("snapshot carries visits", saved.visited.meridian == true)

local only_mica = Persistence.load("player_6", {
	get = function(_key: string): any
		return { discovered = { mica = true } }
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("load auto-equips the only discovered gem", only_mica.equipped == "mica")

-- An explicit empty deck is the UI's "Party cleared" choice. A pre-deck save still gets
-- the automatic starter party, but a cleared party must not refill on the next load.
local cleared = Persistence.load("player_8", {
	get = function(_key: string): any
		return { discovered = { mica = true }, deck = {} }
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("an explicitly cleared deck stays cleared", #cleared.deck == 0, tostring(#cleared.deck))
local old_save = Persistence.load("player_9", {
	get = function(_key: string): any
		return { discovered = { mica = true } }
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("a pre-deck save gets the starter party", #old_save.deck == 1 and old_save.deck[1] == "mica")

-- v55: the guide is validated against authored ids, and a quest progress number cannot
-- be smuggled in through the save. Progress is always derived from the codex.
local guide = Persistence.load("player_10", {
	get = function(_key: string): any
		return {
			codex = { wayfarers_gate = true, myth_aurora = true, not_a_note = true },
			quests = { orin = "active", nia = "done", vael = "cheated", bogus = "done" },
			echoes = 6.9,
		}
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("known field notes load", guide.codex.wayfarers_gate and guide.codex.myth_aurora)
check("unknown field notes are dropped", not guide.codex.not_a_note)
check("known quest states load", guide.quests.orin == "active" and guide.quests.nia == "done")
check("unknown quest states are dropped", guide.quests.vael == nil and guide.quests.bogus == nil)
check("echo count is floored", guide.echoes == 6, tostring(guide.echoes))
local guideSnapshot = Persistence.snapshot(guide)
check("snapshot carries field notes", guideSnapshot.codex.wayfarers_gate == true)
check("snapshot carries quests", guideSnapshot.quests.orin == "active")
check("snapshot carries echoes", guideSnapshot.echoes == 6)

-- v56: the Muse is a relationship choice, not a loadout. It must be a real discovery,
-- and bond points are filtered against the same discovery map and the authored ceiling.
local museSave = Persistence.load("player_11", {
	get = function(_key: string): any
		return {
			schemaVersion = 4,
			discovered = { mica = true, sable = true },
			muse = "sable",
			museBond = { mica = 5.9, sable = 999, cinder = 8, bogus = 4, lumen = -3 },
		}
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("schema four migrates to five", museSave.schemaVersion == 5, tostring(museSave.schemaVersion))
check("the chosen Muse loads", museSave.muse == "sable", tostring(museSave.muse))
check("bond points are floored", museSave.museBond.mica == 5, tostring(museSave.museBond.mica))
check("bond points are capped", museSave.museBond.sable == 30, tostring(museSave.museBond.sable))
check("undiscovered bonds are dropped", museSave.museBond.cinder == nil)
check("unknown bonds are dropped", museSave.museBond.bogus == nil)
check("negative bonds are dropped", museSave.museBond.lumen == nil)
local museSnapshot = Persistence.snapshot(museSave)
check("snapshot carries the Muse", museSnapshot.muse == "sable")
check("snapshot carries the bond album", museSnapshot.museBond.mica == 5)

local fallbackMuse = Persistence.load("player_12", {
	get = function(_key: string): any
		return { discovered = { mica = true, sable = true }, muse = "cinder" }
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("an unowned Muse falls back to the equipped gem", fallbackMuse.muse == "sable", tostring(fallbackMuse.muse))
check("choosing an owned Muse marks dirty", Persistence.set_muse(fallbackMuse, "mica") and fallbackMuse.dirty)
check("choosing the same Muse is not a change", not Persistence.set_muse(fallbackMuse, "mica"))
check("choosing an unowned Muse is refused", not Persistence.set_muse(fallbackMuse, "cinder"))
check("choosing an unknown Muse is refused", not Persistence.set_muse(fallbackMuse, "bogus"))

-- v58: dive gear is clamped and the marine/Ignis codex is filtered against authored names.
local dive = Persistence.load("player_13", {
	get = function(_key: string): any
		return {
			schemaVersion = 4,
			diveGear = 9.8,
			marine = { ["Sunlit Reef Pearl"] = true, ["Kelp Amber"] = true, bogus = true },
			ignis = { ["Ignis Ruby"] = true, ["Magma Heart Diamond"] = true, bogus = true },
		}
	end,
	set = function(_key: string, _value: any) end,
}, nil)
check("dive gear clamps to the top tier", dive.diveGear == 3, tostring(dive.diveGear))
check("known marine gems load", dive.marine["Sunlit Reef Pearl"] == true and dive.marine["Kelp Amber"] == true)
check("unknown marine gems are dropped", dive.marine.bogus == nil)
check("known Ignis gems load", dive.ignis["Ignis Ruby"] == true and dive.ignis["Magma Heart Diamond"] == true)
check("unknown Ignis gems are dropped", dive.ignis.bogus == nil)
local diveSnapshot = Persistence.snapshot(dive)
check("snapshot carries dive gear", diveSnapshot.diveGear == 3)
check("snapshot carries the marine codex", diveSnapshot.marine["Sunlit Reef Pearl"] == true)
check("snapshot carries the Ignis codex", diveSnapshot.ignis["Ignis Ruby"] == true)
check("marine names are authored", Abyss.is_marine_gem("Vent Opal") == false and Abyss.is_marine_gem("Abyssal Opal") == true)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("persistence spec: %d failed", failures))
end
