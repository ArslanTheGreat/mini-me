--!nonstrict
-- ReplicatedStorage/Shared/Seams
-- PASS 295: ONE FINDER FOR EVERY SEAM IN THE PLACE.
--
-- A seam is any Model in Workspace with a `SeamTier` attribute, wherever it lives: the mine's outcrops under
-- `VillageCavern/Tier_*`, a `BETA_Nodes` folder, `HG_Ores`, or a map's own folder in W02 and W03. The old
-- readers each walked a fixed list of folders (`BETA_Nodes` and `HG_Ore_*`), so a seam that stood anywhere else
-- was invisible to the swing. This file is the one place that decides what a seam is.
--
-- NOTHING HERE BUILDS, MOVES OR MARKS A SEAM. It only reads. `Spent` is reported, never written.

local Seams = {}

-- The point on a box closest to `at`, clamped to the box. The engine's `CFrame * Vector3` raises in this
-- Studio build, so the point is taken in the box's own space and brought back with `PointToWorldSpace`.
function Seams.closestOnBox(box: CFrame, size: Vector3, at: Vector3): Vector3
	-- Pass 47 round 20: non-CFrame box or non-Vector3 size/point must not be used.
	if typeof(box) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(at) ~= "Vector3" then
		return if typeof(at) == "Vector3" then at else Vector3.zero
	end
	-- Pass 50 round 16: a non-finite point must not poison the closest box point.
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z
		or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return Vector3.zero
	end
	-- Pass 51 round 12: a non-finite box size must not poison the closest point.
	if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z
		or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return Vector3.zero
	end
	local localPoint = box:PointToObjectSpace(at)
	local half = size * 0.5
	local clamped = Vector3.new(
		math.clamp(localPoint.X, -half.X, half.X),
		math.clamp(localPoint.Y, -half.Y, half.Y),
		math.clamp(localPoint.Z, -half.Z, half.Z)
	)
	return box:PointToWorldSpace(clamped)
end

-- Pass 5 round 8: the box is measured from the seam's own parts, never from the `Cracks` folder that
-- grows on every hit. The model box call included the crack marks, so the box, top point and nearest
-- face point drifted after each hit. Same rule as PhysicalMining.seamBox.
local function seamBox(item): (CFrame?, Vector3?)
	local min, max = nil, nil
	for _, d in ipairs(item:GetDescendants()) do
		if d:IsA("BasePart") and not (d.Parent and d.Parent.Name == "Cracks") then
			local function grow(p)
				if not min then
					min, max = p, p
				else
					min = Vector3.new(math.min(min.X, p.X), math.min(min.Y, p.Y), math.min(min.Z, p.Z))
					max = Vector3.new(math.max(max.X, p.X), math.max(max.Y, p.Y), math.max(max.Z, p.Z))
				end
			end
			-- Pass 6 round 3: take all eight rotated corners in world space, so a rotated part is measured
			-- by where its corners really are, not by an unrotated Position +/- Size box.
			local cf = d.CFrame
			local half = d.Size * 0.5
			if cf and type(cf.PointToWorldSpace) == "function" then
				for sx = -1, 1, 2 do
					for sy = -1, 1, 2 do
						for sz = -1, 1, 2 do
							grow(cf:PointToWorldSpace(Vector3.new(half.X * sx, half.Y * sy, half.Z * sz)))
						end
					end
				end
			else
				grow(d.Position - half)
				grow(d.Position + half)
			end
		end
	end
	if not min or not max then
		return nil, nil
	end
	return CFrame.new((min + max) * 0.5), max - min
end

-- Every seam in the place, with its tier, its box, and a hit point on the model's top surface.
-- PASS 296: the hit point a blow uses is the point on the box closest to the blade, not the top centre. The top
-- centre stays here as `point` for a caller that wants a fixed spot; `face` is filled by `Seams.nearest`.
function Seams.all(): { { model: Model, tier: string, point: Vector3, box: CFrame?, size: Vector3?, spent: boolean } }
	local out = {}
	for _, item in ipairs(workspace:GetDescendants()) do
		if item:IsA("Model") and item:GetAttribute("SeamTier") ~= nil then
			local point = item:GetPivot().Position
			local boxCF, boxSize = nil, nil
			local ok, gotCF, gotSize = pcall(seamBox, item)
			if ok and gotCF and gotSize then
				boxCF, boxSize = gotCF, gotSize
				point = boxCF.Position + Vector3.new(0, gotSize.Y * 0.5, 0)
			end
			table.insert(out, {
				model = item,
				tier = tostring(item:GetAttribute("SeamTier")),
				point = point,
				box = boxCF,
				size = boxSize,
				spent = item:GetAttribute("Spent") == true,
			})
		end
	end
	return out
end

-- The nearest point on a seam's surface to `at`.
function Seams.faceOf(entry, at: Vector3): Vector3
	-- Pass 43 round 19: a non-table entry must not be indexed for its box or point.
	if type(entry) ~= "table" then
		return if typeof(at) == "Vector3" then at else Vector3.zero
	end
	-- Pass 44 round 10: a box or size of the wrong type must not reach closestOnBox.
	if typeof(entry.box) == "CFrame" and typeof(entry.size) == "Vector3" then
		return Seams.closestOnBox(entry.box, entry.size, at)
	end
	-- Pass 44 round 10: a non-Vector3 point must not be returned as a hit point.
	if typeof(entry.point) == "Vector3" then
		return entry.point
	end
	return if typeof(at) == "Vector3" then at else Vector3.zero
end

-- The same list as bare models, for a caller that only needs the instances.
function Seams.models(): { Model }
	local out = {}
	for _, entry in ipairs(Seams.all()) do
		-- Pass 44 round 8: a non-table or non-Instance entry must not be inserted as a model.
		if type(entry) == "table" and typeof(entry.model) == "Instance" then
			table.insert(out, entry.model)
		end
	end
	return out
end

-- The parents that hold seams, each once. A reader that already loops over folders can keep its loop and only
-- change where the folder list comes from.
function Seams.folders(): { Instance }
	local seen, out = {}, {}
	for _, entry in ipairs(Seams.all()) do
		-- Pass 44 round 9: a non-table or non-Instance entry must not be read for a parent.
		if type(entry) == "table" and typeof(entry.model) == "Instance" then
			local parent = entry.model.Parent
			if parent and not seen[parent] then
				seen[parent] = true
				table.insert(out, parent)
			end
		end
	end
	return out
end

-- The nearest seam to a point, with its distance. `maxDistance` limits the search; nil means no limit.
-- The nearest seam to a point, measured to the nearest point on its surface. Returns the model, that distance,
-- the tier and the face point itself.
function Seams.nearest(at: Vector3, maxDistance: number?): (Model?, number, string?, Vector3?)
	-- Pass 43 round 18: a non-Vector3 point or non-number maxDistance must not feed the distance scan.
	if typeof(at) ~= "Vector3" then
		return nil, math.huge, "", nil
	end
	if maxDistance ~= nil then
		if type(maxDistance) ~= "number" or maxDistance ~= maxDistance or maxDistance <= 0 or math.abs(maxDistance) == math.huge then
			maxDistance = nil
		end
	end
	local best, bestDistance, bestTier, bestFace = nil, maxDistance or math.huge, "", nil
	for _, entry in ipairs(Seams.all()) do
		-- Pass 51 round 13: a non-table seam entry must not be read for spent.
		if type(entry) ~= "table" then
			continue
		end
		if not entry.spent then
			local face = Seams.faceOf(entry, at)
			local distance = (face - at).Magnitude
			if distance < bestDistance then
				best, bestDistance, bestTier, bestFace = entry.model, distance, entry.tier, face
			end
		end
	end
	return best, bestDistance, bestTier, bestFace
end

-- The hit point of one seam, on its top surface.
function Seams.pointOf(model: Model): Vector3?
	for _, entry in ipairs(Seams.all()) do
		if entry.model == model then
			return entry.point
		end
	end
	return nil
end

return Seams
