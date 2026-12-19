--!nonstrict
-- ServerScriptService/BetaServer/RusticFinish
-- Pass 63, part A: the last shape stragglers and the plain joins.
-- Domes become ridged caps with a shingle band and a finial. Small balls outside the five pass 62
-- groups become plates, petals or boxes, group by group. The climb gets braces, corner rails,
-- staggered plank ends, deck roofs, rope wraps and stone feet.

local Finish = {}

local M = Enum.Material
local P = {
	slate = Color3.fromRGB(78, 80, 86),
	slateDark = Color3.fromRGB(58, 60, 68),
	timber = Color3.fromRGB(104, 78, 54),
	timberDark = Color3.fromRGB(84, 62, 44),
	stone = Color3.fromRGB(126, 120, 110),
	brass = Color3.fromRGB(160, 126, 68),
	moss = Color3.fromRGB(96, 124, 78),
	mossDeep = Color3.fromRGB(72, 94, 60),
	leaf = Color3.fromRGB(88, 96, 58),
	petal = Color3.fromRGB(178, 146, 116),
	petal2 = Color3.fromRGB(150, 130, 138),
	cloth = Color3.fromRGB(150, 128, 96),
	rope = Color3.fromRGB(120, 104, 78),
}

local folder = nil
local added = 0
local started = false

local function part(name, cf, size, colour, material, collide)
	if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(folder) ~= "Instance" then
		return nil
	end
	if cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = collide and true or false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = true
	p.CFrame = cf
	p.Size = size
	p.Color = colour
	p.Material = material or M.SmoothPlastic
	p.Parent = folder
	added += 1
	return p
end

local function seed(pos)
	if typeof(pos) ~= "Vector3" then
		return 0
	end
	if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z
		or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return 0
	end
	return math.abs(math.floor(pos.X * 2.3 + pos.Z * 7.1 + pos.Y * 3.9))
end

-- ---------------------------------------------------------------- domes
local DOME_NAMES = { MapDome = true, MuseumDome = true, ArchiveDome = true, VaultDome = true, TowerCap1 = true, TowerCap2 = true, TowerCap3 = true }

local function cap(pos, radius, s)
	if typeof(pos) ~= "Vector3" or type(radius) ~= "number" or type(s) ~= "number"
		or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z
		or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge
		or radius ~= radius or s ~= s or math.abs(radius) == math.huge or math.abs(s) == math.huge then
		return
	end
	-- a ridged cap: shrinking eight sided bands, alternating a quarter turn, so the roof reads ringed
	local bands = 5
	for i = 1, bands do
		local r = radius * (1 - (i - 1) / bands)
		local y = pos.Y + (i - 1) * (radius * 0.3)
		local cf = CFrame.new(pos.X, y, pos.Z) * CFrame.Angles(0, math.rad((i % 2 == 0) and 22.5 or 0), 0)
		part("Roof band", cf, Vector3.new(r * 2, radius * 0.3, r * 2), P.slate, M.Slate, false)
	end
	-- a shingle band at the foot and a finial
	part("Shingle band", CFrame.new(pos.X, pos.Y - 0.3, pos.Z), Vector3.new(radius * 2.1, 0.7, radius * 2.1), P.slateDark, M.Slate, false)
	part("Finial post", CFrame.new(pos.X, pos.Y + bands * radius * 0.3, pos.Z), Vector3.new(0.4, 2.6, 0.4), P.brass, M.Metal, false)
	part("Finial cap", CFrame.new(pos.X, pos.Y + bands * radius * 0.3 + 1.45, pos.Z), Vector3.new(0.9, 0.3, 0.9), P.brass, M.Metal, false)
	for i = 1, 3 do
		local a = math.rad(i * 120 + (s % 40))
		part("Roof rib", CFrame.new(pos.X + math.cos(a) * radius * 0.6, pos.Y + radius * 0.5, pos.Z + math.sin(a) * radius * 0.6)
			* CFrame.Angles(math.rad(18), -a, 0), Vector3.new(0.35, radius * 0.9, 0.35), P.timberDark, M.Wood, false)
	end
end

function Finish.domes()
	if not folder then
		return 0
	end
	if not folder.Parent then
		return 0
	end
	local hidden, built, done = 0, 0, 0
	local found = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Part") and d.Shape == Enum.PartType.Ball and DOME_NAMES[d.Name] then
			local before = added
			cap(d.Position, math.max(d.Size.X, d.Size.Z) / 2, seed(d.Position))
			built += added - before
			d.Transparency = 1
			d.CastShadow = false
			hidden += 1
			done += 1
			table.insert(found, string.format("%s (%.0f,%.0f,%.0f)", d.Name, d.Position.X, d.Position.Y, d.Position.Z))
		end
	end
	print(string.format("[Finish] domes: %d capped (%s), %d new parts", hidden, table.concat(found, ", "), built))
	return done
end

-- ---------------------------------------------------------------- the small balls, by group
local function plant(pos, size, s)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	local w = math.max(size.X, 0.8)
	part("Plant plate", CFrame.new(pos.X, pos.Y, pos.Z) * CFrame.Angles(math.rad(((s % 30) - 15)), math.rad(s % 360), math.rad(((s + 9) % 24) - 12)),
		Vector3.new(w * 1.6, 0.28, w * 1.2), (s % 2 == 0) and P.mossDeep or P.leaf, M.LeafyGrass)
	part("Plant plate", CFrame.new(pos.X + w * 0.3, pos.Y + w * 0.4, pos.Z - w * 0.2) * CFrame.Angles(math.rad(28), math.rad((s + 70) % 360), 0),
		Vector3.new(w * 1.1, 0.24, w * 0.9), P.moss, M.LeafyGrass)
end

local function petals(pos, size, s)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	local w = math.max(size.X, 0.6)
	part("Stem", CFrame.new(pos.X, pos.Y - w * 0.2, pos.Z), Vector3.new(0.1, w * 1.4, 0.1), P.mossDeep, M.LeafyGrass)
	for i = 1, 5 do
		local a = math.rad(i * 72 + (s % 30))
		part("Petal", CFrame.new(pos.X + math.cos(a) * w * 0.7, pos.Y + w * 0.5, pos.Z + math.sin(a) * w * 0.7) * CFrame.Angles(math.rad(20), -a, 0),
			Vector3.new(w * 0.9, 0.08, w * 0.6), (i % 2 == 0) and P.petal2 or P.petal, M.SmoothPlastic)
	end
end

local function goods(pos, size, s)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	part("Goods box", CFrame.new(pos.X, pos.Y, pos.Z) * CFrame.Angles(0, math.rad(s % 40), 0),
		Vector3.new(size.X * 1.6, size.Y * 1.6, size.Z * 1.6), P.cloth, M.Fabric)
	part("Goods band", CFrame.new(pos.X, pos.Y + size.Y * 0.4, pos.Z), Vector3.new(size.X * 1.7, 0.14, size.Z * 1.7), P.brass, M.CorrodedMetal)
end

local function housing(pos, size, s)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	local w = math.max(size.X, 0.8)
	part("Lamp housing", CFrame.new(pos.X, pos.Y, pos.Z), Vector3.new(w * 1.5, w * 1.8, w * 1.5), P.slateDark, M.Metal)
	part("Lamp band", CFrame.new(pos.X, pos.Y + w * 0.8, pos.Z), Vector3.new(w * 1.7, 0.18, w * 1.7), P.brass, M.Metal)
end

local SWEEP = {
	{ name = "plants", names = { "Terrace shrub", "PlanterShrub", "Sage", "Ledge sage", "Herb", "Leaf", "Wall moss", "Tower ivy", "GardenTree0", "GardenTree1", "GardenTree2" }, build = plant },
	{ name = "flowers", names = { "PlanterFlower", "FlowerHead", "White flower", "Gold flower", "Bouquet", "Arch rose" }, build = petals },
	{ name = "goods", names = { "StallGoods", "Pot", "Sack", "OrePile", "OreChunk" }, build = goods },
	{ name = "lamp housings", names = { "Lantern", "RimLamp", "Finial gem", "Banner finial", "Crown gem" }, build = housing },
}

function Finish.sweep()
	if not folder then
		return
	end
	if not folder.Parent then
		return
	end
	local town = Vector3.new(4050, 30, 820)
	for _, g in ipairs(SWEEP) do
		local hidden, built, skipped = 0, 0, 0
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("Part") and d.Shape == Enum.PartType.Ball and d.Transparency < 0.9 then
				local hit = false
				for _, n in ipairs(g.names) do
					if d.Name == n then
						hit = true
						break
					end
				end
				if hit then
					if (d.Position - town).Magnitude > 420 then
						skipped += 1
					else
						local before = added
						g.build(d.Position, d.Size, seed(d.Position))
						built += added - before
						d.Transparency = 1
						d.CastShadow = false
						hidden += 1
					end
				end
			end
		end
		print(string.format("[Finish] sweep %s: %d balls hidden, %d new parts, %d left far out", g.name, hidden, built, skipped))
	end
end

-- ---------------------------------------------------------------- the climb joins
function Finish.climb()
	if not folder then
		return 0
	end
	if not folder.Parent then
		return 0
	end
	local route = workspace:FindFirstChild("HG_TreeRoute")
	if not route then
		print("[Finish] climb: no route found")
		return 0
	end
	local braces, corners, plankEnds, roofs, wraps, feet = 0, 0, 0, 0, 0, 0
	local decks = {}
	for _, d in ipairs(route:GetChildren()) do
		if d:IsA("BasePart") then
			if d.Name == "Route support" then
				-- a brace from each post up to the deck it holds
				part("Post brace", d.CFrame * CFrame.new(0, d.Size.Y * 0.25, 0) * CFrame.Angles(0, 0, math.rad(38)),
					Vector3.new(0.3, d.Size.Y * 0.32, 0.3), P.timber, M.Wood, false)
				braces += 1
				-- a stone foot
				part("Stone foot", CFrame.new(d.Position.X, math.max(0.4, d.Position.Y - d.Size.Y / 2 + 0.4), d.Position.Z),
					Vector3.new(2.2, 1.0, 2.2), P.stone, M.Slate, false)
				feet += 1
			elseif d.Name == "Route deck" then
				table.insert(decks, d)
				-- a corner return, so the rail turns instead of stopping
				for _, sx in ipairs({ -1, 1 }) do
					for _, sz in ipairs({ -1, 1 }) do
						local x = d.Position.X + sx * (d.Size.X / 2)
						local z = d.Position.Z + sz * (d.Size.Z / 2)
						-- Pass 46: centred 0.45 in, so the 0.9 rail ends flush on the deck edge and does not
						-- overhang 0.15 studs into open air at every corner.
						part("Rail return", CFrame.new(x - sx * 0.45, d.Position.Y + 3.6, z - sz * 0.45),
							Vector3.new(0.9, 0.22, 0.22), P.timberDark, M.Wood, true)
						part("Rail return", CFrame.new(x - sx * 0.45, d.Position.Y + 3.6, z - sz * 0.45),
							Vector3.new(0.22, 0.22, 0.9), P.timberDark, M.Wood, true)
						corners += 2
					end
				end
			elseif d.Name == "Bridge plank" then
				-- a staggered overlap at one end of every second plank
				if wraps % 2 == 0 then
					-- Pass 46: this overlap sat proud of the bridge deck as a collidable lip on the walking
					-- lane. Same look on the plank, no collision, so a crossing is smooth.
					part("Plank end", d.CFrame * CFrame.new(0, -0.06, d.Size.Z * 0.55) * CFrame.new(d.Size.X * 0.2, 0, 0),
						Vector3.new(d.Size.X * 0.55, 0.18, 0.7), P.timberDark, M.Wood, false)
					plankEnds += 1
				end
				wraps += 1
			elseif d.Name == "Rail post" then
				-- a rope wrap near the top of each post
				part("Rope wrap", CFrame.new(d.Position.X, d.Position.Y + d.Size.Y / 2 - 0.5, d.Position.Z),
					Vector3.new(d.Size.X + 0.12, 0.16, d.Size.Z + 0.12), P.rope, M.Fabric, false)
			end
		end
	end
	-- a small roof over the three main decks, so a deck reads as a shelter
	for i, d in ipairs(decks) do
		if i <= 3 then
			local y = d.Position.Y + 6.4
			local w = d.Size.X + 1.4
			local dp = d.Size.Z + 1.4
			for _, sx in ipairs({ -1, 1 }) do
				-- Pass 47: the eave sat 4.8 to 5.0 studs above the deck, at or below the player's head, so the
				-- collidable roof slab bumped a walking player. Same look, no collision.
				part("Deck roof", CFrame.new(d.Position.X + sx * w * 0.26, y - 0.5, d.Position.Z) * CFrame.Angles(0, 0, math.rad(-sx * 16)),
					Vector3.new(w * 0.56, 0.26, dp), P.timberDark, M.Wood, false)
			end
			local ridgeY = d.Position.Y + 5.9
			for _, c in ipairs({ { -1, -1 }, { -1, 1 }, { 1, -1 }, { 1, 1 } }) do
				-- Pass 46: posts used the roof width, which is 0.7 wider than the deck, so every post
				-- stood 0.3 studs outside the deck edge in open air. They now stand on the deck corners.
				local px = d.Position.X + c[1] * (d.Size.X / 2 - 0.4)
				local roofX = d.Position.X + c[1] * w * 0.26
				local roofAngle = math.rad(-16 * c[1])
				local roofY = ridgeY + (px - roofX) * math.sin(roofAngle) - 0.13 * math.cos(math.rad(16))
				local postBottom = d.Position.Y + 0.1
				local postHeight = math.max(0.4, roofY - postBottom)
				part("Roof post", CFrame.new(px, postBottom + postHeight / 2, d.Position.Z + c[2] * (d.Size.Z / 2 - 0.4)),
					Vector3.new(0.28, postHeight, 0.28), P.timber, M.Wood, true)
			end
			roofs += 1
		end
	end
	print(string.format("[Finish] climb joins: %d braces, %d stone feet, %d corner rails, %d plank ends, %d deck roofs, rope wraps on every post", braces, feet, corners, plankEnds, roofs))
	return
end

function Finish.start()
	if started then
		return
	end
	added = 0
	local old = workspace:FindFirstChild("HG_RusticFinish")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_RusticFinish"
	folder.Parent = workspace
	Finish.domes()
	Finish.sweep()
	Finish.climb()
	started = true
	print(string.format("[Finish] done: %d new parts this pass", added))
end

return Finish
