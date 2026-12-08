--!strict
-- Three wayfarers who turn the frontier's quiet places into a conversation.
--
-- The dialogue tree is pure data. The server owns which node a player is on and validates
-- every choice; the client renders the node it is told to render. Quest progress is
-- derived from the discovery map, so a save can never claim a quest it did not explore.

local Discoveries = require("./Discoveries")

export type Vec = {
	x: number,
	y: number,
	z: number,
}

export type ChoiceAction = "accept" | "complete" | "close" | "none"

export type Choice = {
	label: string,
	-- The node to show after this choice. A nil next with action close ends the talk.
	next: string?,
	action: ChoiceAction,
}

export type Node = {
	text: string,
	choices: { Choice },
}

export type Quest = {
	id: string,
	title: string,
	objective: string,
	targetKind: Discoveries.Kind?,
	targetBiome: string?,
	-- The five places the dialogue actually names. Without this list a quest that says
	-- "five landmarks" silently counts every landmark in the frontier.
	targetIds: { string }?,
	markersOnly: boolean,
	goal: number,
	reward: number,
}

export type NPC = {
	id: string,
	name: string,
	role: string,
	biome: string,
	position: Vec,
	yaw: number,
	accent: { number },
	coat: { number },
	trim: { number },
	discoveryId: string,
	quest: Quest,
	nodes: { [string]: Node },
	root: string,
}

local ORIN: NPC = {
	id = "orin",
	name = "Orin",
	role = "Cartographer of the Cairn",
	biome = "Gateway Meadow",
	position = { x = 31, y = 1.2, z = 199 },
	yaw = math.rad(96),
	accent = { 255, 214, 110 },
	coat = { 64, 82, 74 },
	trim = { 238, 190, 96 },
	discoveryId = "npc_orin",
	quest = {
		id = "chart_the_landmarks",
		title = "Chart the Landmarks",
		objective = "Read five landmark waystones across the frontier.",
		targetKind = "landmark",
		targetIds = { "wayfarers_gate", "whispering_shrine", "sunken_dock", "redstone_arch", "sky_dock" },
		markersOnly = true,
		goal = 5,
		reward = 160,
	},
	root = "intro",
	nodes = {
		intro = {
			text = "You have the look of someone who follows a seam past the point where it pays. Good. The cairn has {progress} of the five landmarks I still need. Read them and come back — I will trade you a chart worth carrying.",
			choices = {
				{ label = "I will chart all five.", next = "active", action = "accept" },
				{ label = "Which five?", next = "more", action = "none" },
				{ label = "Not today.", action = "close" },
			},
		},
		more = {
			text = "The gate you came through, the pine shrine, the lake dock, the canyon arch and the sky dock. Five places with a story taller than their stone. Stand close enough to hear each one and the guide will do the rest.",
			choices = {
				{ label = "Then I will chart them.", next = "active", action = "accept" },
				{ label = "I need to pack first.", action = "close" },
			},
		},
		active = {
			text = "Five landmarks, {progress} of {goal} read. Do not rush the last two. The frontier is not a checklist; it is a conversation with very slow punctuation.",
			choices = {
				{ label = "Where should I look?", next = "advice", action = "none" },
				{ label = "I will return when the map is full.", action = "close" },
			},
		},
		ready = {
			text = "You found all five. I can see it in the way you stand — a person who has been somewhere. Show me the guide and I will sign the chart.",
			choices = {
				{ label = "Show Orin the guide.", next = "reward", action = "complete" },
				{ label = "One more look first.", action = "close" },
			},
		},
		reward = {
			text = "There. A chart with your own footprints on it. The cairn will keep a copy, and I will keep the story of the person who filled it in.",
			choices = {
				{ label = "What is next?", next = "done", action = "none" },
				{ label = "Thank you, Orin.", action = "close" },
			},
		},
		done = {
			text = "The guide is yours now. If you find a place that is not on it, come tell me. That is how the map grows.",
			choices = {
				{ label = "I will.", action = "close" },
				{ label = "Tell me about the mythical ones.", next = "advice", action = "none" },
			},
		},
		advice = {
			text = "Orin taps the cairn. 'The little ones follow the roads. The old ones do not. Aurora walks the frost, the Tidecrown circles the reef, and the Aetherwing crosses the sky like a slow thought. Stand still and let them see you.'",
			choices = {
				{ label = "I will keep my eyes open.", action = "close" },
			},
		},
	},
}

local NIA: NPC = {
	id = "nia",
	name = "Nia",
	role = "Tidekeeper of Glasswater",
	biome = "Glasswater Deeps",
	position = { x = 240, y = 1.95, z = 604 },
	yaw = math.rad(-92),
	accent = { 100, 238, 218 },
	coat = { 28, 66, 76 },
	trim = { 96, 226, 214 },
	discoveryId = "npc_nia",
	quest = {
		id = "read_the_reef",
		title = "Read the Reef",
		objective = "Read the two Glasswater waystones — the dock and the drowned dome.",
		targetBiome = "Glasswater Deeps",
		markersOnly = true,
		goal = 2,
		reward = 200,
	},
	root = "intro",
	nodes = {
		intro = {
			text = "Ssh. The water is thinking. Two notes in the reef are still unread — the dock stone and the drowned dome. {progress} of {goal} are in your guide. Read both and I will show you what the tide keeps for patient people.",
			choices = {
				{ label = "I will read the reef.", next = "active", action = "accept" },
				{ label = "Why does the water matter?", next = "more", action = "none" },
				{ label = "Another time.", action = "close" },
			},
		},
		more = {
			text = "Because every stone down there is older than the boardwalk. The reef does not remember us. It remembers the Tidecrown. When you read the dome, listen for a second heartbeat.",
			choices = {
				{ label = "I will listen.", next = "active", action = "accept" },
				{ label = "I am not ready to dive.", action = "close" },
			},
		},
		active = {
			text = "The dock stone is close. The dome is beneath the boardwalk, past the teal light. {progress} of {goal} read. Bring your breath and your patience.",
			choices = {
				{ label = "How far down is the dome?", next = "advice", action = "none" },
				{ label = "I will come back when both are read.", action = "close" },
			},
		},
		ready = {
			text = "Both notes. You went down, then you came back up. That is the whole trick. Let me see the guide and I will mark the reef's true name beside them.",
			choices = {
				{ label = "Show Nia the guide.", next = "reward", action = "complete" },
				{ label = "Let me watch the water a little longer.", action = "close" },
			},
		},
		reward = {
			text = "There. The reef is speaking to you now. It says: the Tidecrown is not a ghost. It is a neighbour. A very large one, with very old manners.",
			choices = {
				{ label = "What else lives down there?", next = "done", action = "none" },
				{ label = "Thank you, Nia.", action = "close" },
			},
		},
		done = {
			text = "The reef is read. If you see a long shadow wearing a crown of stars, do not swim at it. Float. Let it decide what you are.",
			choices = {
				{ label = "I will float.", action = "close" },
				{ label = "Where is the Tidecrown now?", next = "advice", action = "none" },
			},
		},
		advice = {
			text = "Nia points into the teal dark. 'It circles the dome. It has been circling since before the dome had a name. The little moons in its wake are not fish — they are pieces of the sky that followed it down.'",
			choices = {
				{ label = "I will look for the moons.", action = "close" },
			},
		},
	},
}

local VAEL: NPC = {
	id = "vael",
	name = "Vael",
	role = "Skykeeper of the High Ledger",
	biome = "Skyreach",
	position = { x = 20, y = 82, z = 612 },
	yaw = math.rad(178),
	accent = { 246, 205, 108 },
	coat = { 54, 54, 76 },
	trim = { 230, 180, 96 },
	discoveryId = "npc_vael",
	quest = {
		id = "witness_the_mythical",
		title = "Witness a Mythical",
		objective = "See one of the three mythical creatures with your own eyes.",
		targetKind = "mythical",
		markersOnly = false,
		goal = 1,
		reward = 220,
	},
	root = "intro",
	nodes = {
		intro = {
			text = "My ledger says the sky is mostly ordinary. Three entries disagree. Aurora under the frost, the Tidecrown under the reef, the Aetherwing above us. {progress} of {goal} witnessed. Tell me what you see and I will believe you.",
			choices = {
				{ label = "I will find one.", next = "active", action = "accept" },
				{ label = "How do I spot them?", next = "more", action = "none" },
				{ label = "The sky can keep its secrets.", action = "close" },
			},
		},
		more = {
			text = "Do not chase. Rare things are rare because they choose the distance. Stand still, keep the glow in the corner of your eye, and let the guide notice for you. It is better at believing than I am.",
			choices = {
				{ label = "Then I will stand still.", next = "active", action = "accept" },
				{ label = "I prefer the ground.", action = "close" },
			},
		},
		active = {
			text = "One sighting is all it takes. The Aetherwing crosses the island ring at sky height. The Frost Stag walks the north snow. The Tidecrown never comes up. {progress} of {goal} so far.",
			choices = {
				{ label = "Which is closest?", next = "advice", action = "none" },
				{ label = "I will keep watching.", action = "close" },
			},
		},
		ready = {
			text = "Your face changed. You saw one. Do not tell me which yet — let me read it from the guide. Then I will enter it in the ledger under your name.",
			choices = {
				{ label = "Show Vael the sighting.", next = "reward", action = "complete" },
				{ label = "I want to watch it a little longer.", action = "close" },
			},
		},
		reward = {
			text = "Entered. The ledger is no longer mostly ordinary. Three rare things, and now a witness who came back to tell it. That is the oldest kind of proof.",
			choices = {
				{ label = "What happens now?", next = "done", action = "none" },
				{ label = "Thank you, Vael.", action = "close" },
			},
		},
		done = {
			text = "Now you are in the ledger too. Not as a creature. As the person who looked up. There is a difference, and the sky knows it.",
			choices = {
				{ label = "I will keep looking.", action = "close" },
				{ label = "Tell me the old story.", next = "advice", action = "none" },
			},
		},
		advice = {
			text = "Vael closes the ledger. 'The old story says the three came up from the same deep seam, before the mountain had a name. One chose the snow, one the water, one the air. None of them chose us. That is what makes them worth watching.'",
			choices = {
				{ label = "I will remember that.", action = "close" },
			},
		},
	},
}

local NPCS: { NPC } = { ORIN, NIA, VAEL }
local BY_ID: { [string]: NPC } = {}
for _, npc in NPCS do
	BY_ID[npc.id] = npc
end

local Wayfarers = {}

function Wayfarers.list(): { NPC }
	return NPCS
end

function Wayfarers.by_id(id: string): NPC?
	return BY_ID[id]
end

function Wayfarers.require(id: string): NPC
	return assert(BY_ID[id], string.format("unknown wayfarer %q", id))
end

-- Marker-only quests ignore the NPC meeting itself. Without this flag Nia would count her
-- own introduction as half of "read the reef" and the dive would be optional.
function Wayfarers.progress(npc: NPC, found: { [string]: boolean }): (number, number)
	local done, total = Discoveries.progress(
		found,
		npc.quest.targetKind,
		npc.quest.targetBiome,
		npc.quest.markersOnly,
		npc.quest.targetIds
	)
	-- A quest that asks for one of three mythicals should read 1/1, not 3/1. Clamp both
	-- sides to the authored goal so a pre-read target can never create an impossible bar.
	return math.min(done, npc.quest.goal), math.min(total, npc.quest.goal)
end

function Wayfarers.node_for(npc: NPC, questState: string?, found: { [string]: boolean }): string
	if questState == "done" then
		return "done"
	end
	if questState == "active" then
		local done = Wayfarers.progress(npc, found)
		return if done >= npc.quest.goal then "ready" else "active"
	end
	return npc.root
end

function Wayfarers.node(npc: NPC, id: string): Node?
	return npc.nodes[id]
end

local function finite(value: number): boolean
	return value == value and value ~= math.huge and value ~= -math.huge
end

function Wayfarers.validate(): { string }
	local problems: { string } = {}
	local seen: { [string]: boolean } = {}
	for _, npc in NPCS do
		if seen[npc.id] then
			table.insert(problems, "duplicate wayfarer id " .. npc.id)
		end
		seen[npc.id] = true
		if npc.id == "" or npc.name == "" or npc.role == "" or npc.biome == "" then
			table.insert(problems, "a wayfarer has an empty identity field")
		end
		if not finite(npc.position.x) or not finite(npc.position.y) or not finite(npc.position.z) then
			table.insert(problems, npc.id .. " needs a finite position")
		else
			local entry = Discoveries.by_id(npc.discoveryId)
			if not entry then
				table.insert(problems, npc.id .. " has no field note")
			elseif entry.position.x ~= npc.position.x or entry.position.y ~= npc.position.y
				or entry.position.z ~= npc.position.z then
				table.insert(problems, npc.id .. " and its field note disagree on position")
			end
		end
		if not finite(npc.yaw) then
			table.insert(problems, npc.id .. " needs a finite yaw")
		end
		for _, colour in { npc.accent, npc.coat, npc.trim } do
			if #colour ~= 3 then
				table.insert(problems, npc.id .. " needs three RGB triples")
			else
				for _, channel in colour do
					if not finite(channel) or channel < 0 or channel > 255 then
						table.insert(problems, npc.id .. " has a colour channel outside 0-255")
					end
				end
			end
		end
		if not npc.nodes[npc.root] then
			table.insert(problems, npc.id .. " has no room node")
		end
		if npc.quest.goal < 1 or npc.quest.goal ~= math.floor(npc.quest.goal) then
			table.insert(problems, npc.id .. " needs a positive whole quest goal")
		end
		if npc.quest.reward < 1 or npc.quest.reward ~= math.floor(npc.quest.reward) then
			table.insert(problems, npc.id .. " needs a positive whole quest reward")
		end
		if npc.quest.targetIds then
			local targetSeen: { [string]: boolean } = {}
			for _, id in npc.quest.targetIds do
				if not Discoveries.by_id(id) then
					table.insert(problems, npc.id .. " targets missing discovery " .. id)
				elseif targetSeen[id] then
					table.insert(problems, npc.id .. " repeats target " .. id)
				end
				targetSeen[id] = true
			end
			if #npc.quest.targetIds < npc.quest.goal then
				table.insert(problems, npc.id .. " has fewer targets than its goal")
			end
		end
		for id, node in npc.nodes do
			if node.text == "" then
				table.insert(problems, npc.id .. "." .. id .. " has no text")
			end
			if #node.choices == 0 then
				table.insert(problems, npc.id .. "." .. id .. " has no choices")
			end
			for _, choice in node.choices do
				if choice.label == "" then
					table.insert(problems, npc.id .. "." .. id .. " has an empty choice")
				end
				if choice.action ~= "accept" and choice.action ~= "complete"
					and choice.action ~= "close" and choice.action ~= "none" then
					table.insert(problems, npc.id .. "." .. id .. " has an unknown choice action")
				end
				if choice.next and not npc.nodes[choice.next] then
					table.insert(problems, npc.id .. "." .. id .. " points at missing node " .. choice.next)
				end
				if choice.action == "complete" and not choice.next then
					table.insert(problems, npc.id .. "." .. id .. " completes without a reward node")
				end
			end
		end
	end
	return problems
end

return Wayfarers
