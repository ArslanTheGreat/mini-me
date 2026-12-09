--!strict
-- Pure copy and counters for the title screen. Keeping this out of the client module lets
-- the headless gate check that the screen promises the real frontier: 28 authored field
-- notes, 21 gem signatures and six marine bands. Research is the core loop, not a slogan.

local Abyss = require("./Abyss")
local AssetForge = require("./AssetForge")
local Discoveries = require("./Discoveries")

export type Note = {
	kicker: string,
	text: string,
}

export type StartScreenData = {
	kicker: string,
	titleTop: string,
	titleBottom: string,
	subtitle: string,
	play: string,
	playHint: string,
	researchTitle: string,
	researchTag: string,
	statLine: string,
	notes: { Note },
	fieldNotes: number,
	gemSignatures: number,
	marineBands: number,
}

local fieldNotes = Discoveries.count()
local gemSignatures = AssetForge.coverage().gems
local marineBands = #Abyss.zones()

local Data: StartScreenData = {
	kicker = "A FIELD RESEARCH ADVENTURE",
	titleTop = "HIDDEN",
	titleBottom = "GEMS",
	subtitle = "Observe the frontier. Document what you find. Go deeper.",
	play = "PLAY",
	playHint = "Your progress saves automatically",
	researchTitle = "FIELD RESEARCH",
	researchTag = "CORE LOOP",
	statLine = string.format("%d FIELD NOTES   %d GEMS   %d MARINE BANDS", fieldNotes, gemSignatures, marineBands),
	notes = {
		{
			kicker = "RESEARCH PROMPT",
			text = string.format(
				"The Field Guide holds %d authored notes. Watch the frontier closely, then read what the guide remembers.",
				fieldNotes
			),
		},
		{
			kicker = "RESEARCH PROMPT",
			text = string.format(
				"%d marine bands fall below the reef, each with its own pressure, light and gem. The guide follows you down.",
				marineBands
			),
		},
		{
			kicker = "RESEARCH PROMPT",
			text = "A first find opens a card and a Muse bond. The research loop keeps going after the gem is in your satchel.",
		},
		{
			kicker = "RESEARCH PROMPT",
			text = "Mythical sightings are server-tracked meetings, not map markers. You have to be there when the world shows up.",
		},
	},
	fieldNotes = fieldNotes,
	gemSignatures = gemSignatures,
	marineBands = marineBands,
}

return Data
