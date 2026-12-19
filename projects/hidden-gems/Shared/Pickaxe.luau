--!nonstrict
-- ReplicatedStorage/Shared/Pickaxe
-- Pass 142: the pickaxe is an imported CC0 mesh, gripped by a Motor6D. It is not modelled here any more.
--
-- THE ASSET
--   grab3d.com `pickaxe` (https://grab3d.com/models/tools/pickaxe), CC0 1.0, part of their Cozy Adventure
--   Kit: a stylised low-poly pickaxe, curved steel head, honey-wood handle, leather grip, thin gold ring.
--   5,640 triangles, 2K PBR textures. The file and its hash are in `projects/hidden-gems/assets/cc0/grab3d/`
--   and the row is in `projects/hidden-gems/assets/ASSET-IDS.md`.
--
-- HOW IT GETS INTO THE PLACE
--   A script in this place cannot write `MeshPart.MeshId` (the engine answers "lacking capability
--   NotAccessible"), so the mesh is placed once, by hand, in `ReplicatedStorage.ToolMeshes`:
--     ToolMeshes.starter  a MeshPart, MeshId rbxassetid://135832411190704, size 0.857 x 0.074 x 0.578 studs,
--                         with the SurfaceAppearance the import brought (colour, normal, metal, roughness)
--   `Pickaxe.build` clones that part as the tool's `Handle`, because a clone keeps its MeshId.
--   Pass 154: the mesh being absent no longer leaves the player with no pickaxe. If the template is not
--   there, `Pickaxe.build` makes the same tool from two Parts - a 3.30-stud shaft and a 2.20-stud head -
--   and prints one line that names the path it took. The tool is usable either way; only the look differs.
--
-- THE GRIP, MEASURED
--   A Tool is held by a weld. This one is held by a `Motor6D` instead, Part0 the right hand and Part1 the
--   Handle, installed by `Pickaxe.grip` when the tool reaches the hand: the engine's `RightGrip` weld is
--   destroyed first, so nothing fights the joint.
--     C1 - the point on the handle the fist closes on, read from the mesh: the fist sits 0.10 m up from the
--          butt on a 0.857 m tool, which is 11.67% of the length, so C1 = Vector3(+0.3833 * Size.X, 0, 0).
--          Pass 156: the sign is +, not -, because the placed MeshPart carries the head at -X. Measured in
--          Play with a red ball welded at +Size.X/2 and a blue one at -Size.X/2: the blue ball sits against the
--          wide steel head and the red ball at the narrow butt (`captures/p155/grip-zoom.png`). The GLB itself
--          has the head at +X, so the import turned the mesh about the vertical axis; the size cannot show it.
--     C0 - the turn from the hand's frame to the handle's. The head is at the handle's -X and the two tips run
--          along +/-Z. The head must stand along the hand's long axis, away from the wrist: the handle's -X to the
--          hand's +Y, so its +X (the butt) to the hand's -Y, and its +/-Z (the head's tips) to the hand's +/-Z.
--   Pass 156, measured in Play at the rest pose with four candidate frames, each read as the head end's offset
--   from the fist: the old frame gave 2.91 studs AHEAD and 0 up, so the pick lay forward and level - which is
--   what the owner was holding; the same frame with Y flipped gave 2.91 DOWN; the frame below gives 2.91 UP and
--   0 ahead, so the head stands out of the fist. The head is always 2.91 studs from the fist, 0.10 m in from
--   the butt, and both offsets are printed when the tool is gripped.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ContentProvider = game:GetService("ContentProvider")

local PickaxeTiers = require(script.Parent:WaitForChild("PickaxeTiers"))

local Pickaxe = {}

-- The mesh, measured on 13 Dec 2026 from the GLB and again from the MeshPart in the place.
Pickaxe.MESH_LENGTH_M = 0.857 -- handle butt to the far side of the head, in metres
Pickaxe.GRIP_FROM_BUTT_M = 0.10 -- the fist closes 10 cm up from the butt end
Pickaxe.GRIP_FROM_CENTRE = 0.5 - (Pickaxe.GRIP_FROM_BUTT_M / Pickaxe.MESH_LENGTH_M) -- 0.3833 of the length

-- R6 RIGHT ARM FRAME
--   The stock R6 `Right Arm` is a 1 x 2 x 1 block. Its own axes at rest are:
--     +X out to the character's right, +Y up the arm toward the shoulder,
--     +Z back (character forward is -Z).
--   The handle runs along the arm's Y axis: the butt (+X on the handle) points down the arm
--   from the fist, and the head (-X on the handle) points up above the fist. The head tips run
--   along the arm's Z axis. The tool leans a little out (+X) and forward (-Z), so the head
--   sits up and slightly ahead of the hand, and the butt sits just below it.
local R6_ARM_SIZE = Vector3.new(1, 2, 1)
Pickaxe.R6_ARM_SIZE = R6_ARM_SIZE
Pickaxe.R6_HAND_INSET = 0.18 -- fingers close 0.18 studs above the bottom face of the 2-stud arm
Pickaxe.R6_HAND_OFFSET = Vector3.new(0, -R6_ARM_SIZE.Y / 2 + Pickaxe.R6_HAND_INSET, 0)
Pickaxe.GRIP_LEAN_OUT_DEG = 0
Pickaxe.GRIP_LEAN_FORWARD_DEG = 45

function Pickaxe.gripOffset(hand)
	-- Pass 25 round 7: a non-Instance hand must not be indexed for .Name.
	if typeof(hand) ~= "Instance" then
		return Pickaxe.R6_HAND_OFFSET
	end
	if hand and hand.Name == "Right Arm" then
		return Pickaxe.R6_HAND_OFFSET
	end
	if not hand then
		-- R6 is the only supported rig: build and fit publish attributes before an arm exists.
		return Pickaxe.R6_HAND_OFFSET
	end
	return Vector3.zero
end

-- Columns are the handle's +X (butt), +Y and +Z (head tips) in the R6 arm's frame.
local function r6GripBasis(): CFrame
	local out = math.rad(Pickaxe.GRIP_LEAN_OUT_DEG)
	local forward = math.rad(Pickaxe.GRIP_LEAN_FORWARD_DEG)
	local headAxis = Vector3.new(math.sin(out), math.cos(out) * math.cos(forward), -math.sin(forward)).Unit
	local buttAxis = -headAxis
	local tipsAxis = (Vector3.new(0, 0, 1) - headAxis * headAxis.Z).Unit
	local acrossAxis = tipsAxis:Cross(buttAxis)
	return CFrame.fromMatrix(Vector3.zero, buttAxis, acrossAxis, tipsAxis)
end

function Pickaxe.gripFrames(handle, hand)
	-- Pass 26 round 1: a non-Instance Handle must not be indexed for :IsA.
	if typeof(handle) ~= "Instance" then
		return CFrame.identity, CFrame.identity
	end
	-- Pass 24 round 5: a non-BasePart Handle or non-finite Size must not write NaN grip frames.
	if not handle or not handle:IsA("BasePart") then
		return CFrame.new(), CFrame.new()
	end
	local size = handle.Size
	if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z
		or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return CFrame.new(), CFrame.new()
	end
	-- +X is the butt in the placed mesh, so the fist closes there and the head (-X) stands up out of it
	local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)
	local c0 = CFrame.new(Pickaxe.gripOffset(hand)) * r6GripBasis()
	return c0, c1
end

local function meshTemplate(record)
	local folder = ReplicatedStorage:FindFirstChild("ToolMeshes")
	local name = record.template or "starter"
	local template = folder and folder:FindFirstChild(name)
	if template and template:IsA("MeshPart") then
		return template
	end
	return nil
end

-- Pass 154: the fallback. The same handle axis, the same length as the fitted mesh (3.30 studs), and a head
-- that spans 2.20 studs across the swing plane, so the grip frames and the swing read the same as the mesh.
local function fallbackHandle()
	local handle = Instance.new("Part")
	handle.Name = "Handle"
	-- a Cylinder part lies along X, which is the axis the mesh's handle runs on
	handle.Shape = Enum.PartType.Cylinder
	handle.Size = Vector3.new(PickaxeTiers.TARGET_STUDS, 0.18, 0.18)
	handle.Color = Color3.fromRGB(112, 84, 54)
	handle.Material = Enum.Material.Wood
	return handle
end

-- the head that goes with the fallback shaft: welded to the handle at the far -X end, away from the
-- fist at +X (C1 is positive), matching the placed mesh where the head sits at -X
local function fallbackHead(tool, handle)
	local head = Instance.new("Part")
	head.Name = "Head"
	head.Size = Vector3.new(0.24, 0.30, 2.20)
	head.CFrame = handle.CFrame * CFrame.new(-handle.Size.X / 2 + 0.22, 0, 0)
	head.Color = Color3.fromRGB(146, 148, 152)
	head.Material = Enum.Material.Metal
	head.Anchored = false
	head.CanCollide = false
	head.CanQuery = false
	head.CanTouch = false
	head.Massless = true
	head.CastShadow = true
	head.Parent = tool
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = handle
	weld.Part1 = head
	weld.Parent = head
	return head
end

-- One Tool per call, named for its tier. Identity is the ToolId attribute, the name is what a player reads.
function Pickaxe.build(tier)
	local record = PickaxeTiers.byKey(tier) or PickaxeTiers.tiers[1]
	local template = meshTemplate(record)
	local templateName = tostring(record.template or "starter")

	local tool = Instance.new("Tool")
	tool.Name = record.name
	tool:SetAttribute("ToolId", "pickaxe")
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.ToolTip = record.name
	tool:SetAttribute("Tier", record.key)
	tool:SetAttribute("Reach", 13)
	tool:SetAttribute("Cooldown", record.gap or PickaxeTiers.HIT_INTERVAL)
	tool:SetAttribute("Triangles", record.tris)
	tool:SetAttribute("MeshId", record.meshPart)
	tool:SetAttribute("MeshAsset", record.mesh)
	tool:SetAttribute("MeshTemplate", templateName)
	tool:SetAttribute("HandleKind", template and "mesh" or "parts")

	local handle = template and template:Clone() or fallbackHandle()
	handle.Name = "Handle"
	handle.Anchored = false
	handle.CanCollide = false
	handle.CanQuery = false
	handle.CanTouch = false
	handle.Massless = true
	handle.CastShadow = true
	handle.Parent = tool
	handle:SetAttribute("IsHandle", true)
	if not template then
		fallbackHead(tool, handle)
	end

	-- one line, so the console says which path built this tool
	print(string.format("[Pick] %s: %s", record.name, if template
		then "mesh template ReplicatedStorage.ToolMeshes." .. templateName
		else "no mesh in ReplicatedStorage.ToolMeshes." .. templateName .. ", part fallback stands in (shaft 3.30 x 0.18 x 0.18, head 2.20)"))

	-- Pass 23 round 2: a non-finite template Handle Size must not write NaN grip frames.
	local builtSize = handle.Size
	local builtLongest = math.max(builtSize.X, builtSize.Y, builtSize.Z)
	if builtLongest ~= builtLongest or math.abs(builtLongest) == math.huge or builtLongest <= 0 then
		return nil
	end
	local c0, c1 = Pickaxe.gripFrames(handle)
	tool:SetAttribute("GripC0", c0)
	tool:SetAttribute("GripC1", c1)
	return tool
end

-- The tool's own grip: a Motor6D from the hand to the Handle, in place of the engine's weld.
function Pickaxe.grip(tool, character)
	if not tool or not character then
		return nil
	end
	-- Pass 26 round 4: a non-Instance tool or character must not be read for its parent.
	if typeof(tool) ~= "Instance" or typeof(character) ~= "Instance" then
		return nil
	end
	if tool.Parent ~= character then
		return nil
	end
	-- Pass 24 round 4: only a Tool child of the character may carry the grip joint.
	if not tool:IsA("Tool") then
		return nil
	end
	local hand = character:FindFirstChild("Right Arm")
	local handle = tool:FindFirstChild("Handle")
	if not hand or not handle or not handle:IsA("BasePart") then
		return nil
	end
	-- Pass 23 round 1: a non-BasePart Right Arm must not become the joint Part0.
	if not hand:IsA("BasePart") then
		return nil
	end
	-- Pass 22 round 1: a non-finite Handle Size must not write a NaN C0/C1 or joint.
	local size = handle.Size
	local longest = math.max(size.X, size.Y, size.Z)
	if longest ~= longest or math.abs(longest) == math.huge or longest <= 0 then
		return nil
	end
	-- the engine makes a `RightGrip` weld on equip, and it can arrive a frame after Tool.Equipped fires. So every
	-- weld called RightGrip on the hand, the handle or the tool goes, and the caller grips again a moment later.
	local dropped = 0
	for _, holder in ipairs({ hand, handle, tool }) do
		for _, child in ipairs(holder:GetChildren()) do
			if child.Name == "RightGrip" and (child:IsA("Weld") or child:IsA("Motor6D")) then
				child:Destroy()
				dropped += 1
			end
		end
	end
	local c0, c1 = Pickaxe.gripFrames(handle, hand)
	tool:SetAttribute("GripC0", c0)
	tool:SetAttribute("GripC1", c1)
	local existing = hand:FindFirstChild("HGGrip")
	if existing and existing:IsA("Motor6D") and existing.Part1 == handle then
		-- PASS 317: always write the current rest frames. An existing joint from an older grip kept its old
		-- C0/C1, so a re-equip or a script reload could leave the pickaxe on the previous (shoulder) offset.
		existing.Part0 = hand
		existing.C0 = c0
		existing.C1 = c1
		tool:SetAttribute("GripKind", "Motor6D")
		return existing
	end
	if existing then
		existing:Destroy()
	end
	local joint = Instance.new("Motor6D")
	joint.Name = "HGGrip"
	joint.Part0 = hand
	joint.Part1 = handle
	joint.C0 = c0
	joint.C1 = c1
	joint.Parent = hand
	tool:SetAttribute("GripKind", "Motor6D")
	print(string.format("[Pick] gripped %s: Motor6D %s -> %s, C0 %s, C1 %.3f,%.3f,%.3f, handle %.2f x %.2f x %.2f studs, %d RightGrip weld(s) removed",
		tool.Name, hand.Name, handle.Name, tostring(c0), c1.Position.X, c1.Position.Y, c1.Position.Z,
		handle.Size.X, handle.Size.Y, handle.Size.Z, dropped))
	return joint
end

-- Take the R6 right-arm grip off when the tool leaves the hand. A leftover HGGrip on Right Arm would keep
-- pulling the old Handle toward the hand while the tool sits in the Backpack.
function Pickaxe.ungrip(tool, character)
	if not tool or not character then
		return false
	end
	-- Pass 26 round 3: a non-Instance tool or character must not be indexed for its children.
	if typeof(tool) ~= "Instance" or typeof(character) ~= "Instance" then
		return false
	end
	local hand = character:FindFirstChild("Right Arm")
	local handle = tool:FindFirstChild("Handle")
	local joint = hand and hand:FindFirstChild("HGGrip")
	if joint and joint:IsA("Motor6D") and handle and joint.Part1 == handle then
		joint:Destroy()
		tool:SetAttribute("GripKind", nil)
		return true
	end
	return false
end

-- Size by measurement: the GLB is authored in metres, so a 1 unit = 1 stud import of a 0.857 m tool reads as
-- a needle. Read the loaded Handle and scale it so the longest axis is PickaxeTiers.TARGET_STUDS (3.3).
function Pickaxe.fit(tool)
	-- Pass 26 round 2: a non-Instance tool must not be indexed for its Handle.
	if typeof(tool) ~= "Instance" then
		return nil
	end
	local handle = tool and tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	pcall(function()
		ContentProvider:PreloadAsync({ handle })
	end)
	local before = handle.Size
	local longest = math.max(before.X, before.Y, before.Z)
	-- Pass 21 round 8: a NaN or infinite Handle Size must not become a NaN or zero Handle.
	if longest ~= longest or math.abs(longest) == math.huge then
		return nil
	end
	-- Pass 4 round 7: a zero-size Handle cannot be fitted; leave it alone so the client retries.
	if longest <= 0 then
		return nil
	end
	local factor = 1
	if longest > 0 and math.abs(longest - PickaxeTiers.TARGET_STUDS) > 0.05 then
		factor = PickaxeTiers.TARGET_STUDS / longest
		-- MeshPart is not a Model here: it has no ScaleTo in this engine version. Size scales the mesh too,
		-- and every axis takes the same factor, so the shape is not stretched.
		handle.Size = before * factor
	end
	local after = handle.Size
	local owner = tool.Parent
	local hand = if owner and owner:IsA("Model") then owner:FindFirstChild("Right Arm") else nil
	local c0, c1 = Pickaxe.gripFrames(handle, hand)
	tool:SetAttribute("GripC0", c0)
	tool:SetAttribute("GripC1", c1)
	local joint = hand and hand:FindFirstChild("HGGrip")
	if joint and joint:IsA("Motor6D") and joint.Part1 == handle then
		joint.C0 = c0
		joint.C1 = c1
	end
	tool:SetAttribute("StudsSize", after)
	tool:SetAttribute("StudsLongest", math.max(after.X, after.Y, after.Z))
	-- Pass 5 round 20: a fallback pickaxe carries its head in a separate Head part, so read that span.
	local head = tool:FindFirstChild("Head")
	local headSpan = after.Z
	if head and head:IsA("BasePart") then
		local headLongest = math.max(head.Size.X, head.Size.Y, head.Size.Z)
		-- Pass 22 round 2: a non-finite fallback Head Size must not become a NaN HeadSpanStuds.
		if headLongest == headLongest and math.abs(headLongest) ~= math.huge and headLongest > 0 then
			headSpan = headLongest
		end
	end
	tool:SetAttribute("HeadSpanStuds", headSpan)
	print(string.format("[Pick] fit %s: handle %.2f x %.2f x %.2f studs, longest %.2f, scale x%.2f, head span %.2f, grip at x %.2f",
		tool.Name, after.X, after.Y, after.Z, math.max(after.X, after.Y, after.Z), factor, after.Z, c1.Position.X))
	return after
end

-- a number from the game (BETA_Pick) reads as a tier key from the eight-tier ladder
function Pickaxe.tierFor(pick)
	-- Pass 29 round 19: a non-number, non-string pick must not be passed to tonumber.
	if type(pick) ~= "number" and type(pick) ~= "string" then
		pick = nil
	end
	local n = tonumber(pick)
	-- Pass 7 round 2: NaN is a number but not a pick level; it must read as no tier, not wood.
	if not n or not (n >= 1) then
		return nil
	end
	-- Pass 23 round 3: an infinite pick level is not a tier either.
	if n == math.huge then
		return nil
	end
	-- Pass 47 round 17: a missing tier record must not be indexed for its key.
	if type(PickaxeTiers.forPick(n)) ~= "table" then
		return nil
	end
	return PickaxeTiers.forPick(n).key
end

-- the tier shortens the gap between swings; the clip itself stays the same 20 frames
function Pickaxe.cooldown(tier)
	local record = PickaxeTiers.byKey(tier)
	if not record and type(tier) == "number" then
		record = PickaxeTiers.forPick(tier)
	end
	-- Pass 47 round 18: a non-table tiers list or missing tier record must not be read for its gap.
	if type(PickaxeTiers.tiers) ~= "table" then
		return PickaxeTiers.HIT_INTERVAL
	end
	record = record or PickaxeTiers.tiers[1]
	if type(record) ~= "table" then
		return PickaxeTiers.HIT_INTERVAL
	end
	return record.gap or PickaxeTiers.HIT_INTERVAL
end

function Pickaxe.triangles(tier)
	-- Pass 47 round 19: a non-table tiers list or missing tier record must not be read for triangles.
	if type(PickaxeTiers.tiers) ~= "table" then
		return 0
	end
	local record = PickaxeTiers.byKey(tier) or PickaxeTiers.tiers[1]
	if type(record) ~= "table" then
		return 0
	end
	return record.tris
end

function Pickaxe.describe(tier)
	local record = PickaxeTiers.byKey(tier) or PickaxeTiers.tiers[1]
	return string.format("%s: mesh template ReplicatedStorage.ToolMeshes.%s (asset %d), %d triangles, gripped by a Motor6D",
		record.name, tostring(record.template or "starter"), record.mesh, record.tris)
end

return Pickaxe

