--!strict
-- Headless start-screen copy contract. The visual screen needs a Roblox viewport, but its
-- promise can be pinned here: the numbers must be the real frontier and every research prompt
-- must be present and specific. No Roblox globals.

local Abyss = require("../src/shared/Abyss")
local AssetForge = require("../src/shared/AssetForge")
local Data = require("../src/shared/StartScreenData")
local Discoveries = require("../src/shared/Discoveries")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("the title has two words", Data.titleTop == "HIDDEN" and Data.titleBottom == "GEMS")
check("the only action is PLAY", Data.play == "PLAY")
check("the kicker names research", string.find(Data.kicker, "RESEARCH") ~= nil)
check("the research card is framed as the core loop", Data.researchTag == "CORE LOOP")
check("the subtitle is one short promise", #Data.subtitle > 20 and #Data.subtitle < 90, Data.subtitle)
check("the hint does not promise unsaved progress", string.find(string.lower(Data.playHint), "saves") ~= nil)

check("field notes are the real authored count", Data.fieldNotes == Discoveries.count(), tostring(Data.fieldNotes))
check("gem signatures are the real forge count", Data.gemSignatures == AssetForge.coverage().gems, tostring(Data.gemSignatures))
check("marine bands are the real abyss count", Data.marineBands == #Abyss.zones(), tostring(Data.marineBands))
check("the stat line carries all three counts", string.find(Data.statLine, tostring(Data.fieldNotes)) ~= nil and string.find(Data.statLine, tostring(Data.gemSignatures)) ~= nil and string.find(Data.statLine, tostring(Data.marineBands)) ~= nil, Data.statLine)
check("the frontier has at least three research prompts", #Data.notes >= 3, tostring(#Data.notes))

for index, note in Data.notes do
	check("note " .. index .. " has a research kicker", note.kicker == "RESEARCH PROMPT", note.kicker)
	check("note " .. index .. " is specific enough", #note.text >= 55, tostring(#note.text))
	check("note " .. index .. " is short enough for a card", #note.text <= 180, tostring(#note.text))
	check("note " .. index .. " does not reveal coordinates", string.find(note.text, "x =") == nil and string.find(note.text, "z =") == nil)
end

local joined = table.concat({
	Data.notes[1].text,
	Data.notes[2].text,
	Data.notes[3].text,
	Data.notes[4].text,
}, " ")
check("the prompts mention the Field Guide", string.find(joined, "Field Guide") ~= nil)
check("the prompts mention the marine bands", string.find(joined, "marine bands") ~= nil)
check("the prompts mention the card and Muse loop", string.find(joined, "card") ~= nil and string.find(joined, "Muse") ~= nil)
check("the prompts mention mythical meetings", string.find(joined, "Mythical") ~= nil)

print(string.format("%d checks failed across %d research prompts", failures, #Data.notes))
if failures > 0 then
	error(string.format("start screen spec: %d failed", failures))
end
