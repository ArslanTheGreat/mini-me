--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/TalkBox
-- Pass 146: the NPC talk box. One box, one voice, short lines.
--
-- Rules this file keeps:
--   * ONE box on screen. A new line replaces the old one; lines never stack.
--   * Short lines only: a line is cut at 92 letters and the box holds three short lines at most.
--   * It never covers the bag or the HUD. The rectangle comes from `HudLayout.talkBox`, which is measured
--     against the bag panel and the bottom bar at 320, 800 and 2554 px wide in
--     `scripts/test/test_talk_box.py`.
--   * It closes itself after 5 s, and a tap on it closes it at once.
--
-- The lines come from the server: `NpcTalk` puts a prompt on every person and fires `HG_Talk` with the name
-- of the person and one short line. Nothing here reads the place.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local Shared = ReplicatedStorage:WaitForChild("Shared")
local HudLayout = require(Shared:WaitForChild("HudLayout"))

local TalkBox = {}

local SHOW_SECONDS = 5
local MAX_LINE = 92
local MAX_LINES = 3

local screen = nil
local box = nil
local who = nil
local lineLabel = nil
local lines = {}
local hideAt = 0

local function viewport()
	local camera = workspace.CurrentCamera
	local size = camera and camera.ViewportSize or Vector2.new(1280, 720)
	return HudLayout.viewport(size.X, size.Y)
end

local function build()
	screen = Instance.new("ScreenGui")
	screen.Name = "HG_TalkScreen"
	screen.ResetOnSpawn = false
	screen.IgnoreGuiInset = true
	screen.DisplayOrder = 40
	screen.Parent = playerGui

	box = Instance.new("Frame")
	box.Name = "HG_TalkBox"
	box.Visible = false
	box.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
	box.BackgroundTransparency = 0.08
	box.BorderSizePixel = 0
	box.Parent = screen
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 10)
	corner.Parent = box
	local stroke = Instance.new("UIStroke")
	stroke.Color = Color3.fromRGB(186, 146, 84)
	stroke.Parent = box

	who = Instance.new("TextLabel")
	who.Name = "Who"
	who.BackgroundTransparency = 1
	who.Position = UDim2.fromOffset(14, 6)
	who.Size = UDim2.new(1, -28, 0, 20)
	who.Font = Enum.Font.BuilderSansBold
	who.TextSize = 15
	who.TextXAlignment = Enum.TextXAlignment.Left
	who.TextColor3 = Color3.fromRGB(255, 196, 96)
	who.Text = ""
	who.Parent = box

	lineLabel = Instance.new("TextLabel")
	lineLabel.Name = "Line"
	lineLabel.BackgroundTransparency = 1
	lineLabel.Position = UDim2.fromOffset(14, 28)
	lineLabel.Size = UDim2.new(1, -28, 1, -34)
	lineLabel.Font = Enum.Font.BuilderSans
	lineLabel.TextSize = 16
	lineLabel.TextWrapped = true
	lineLabel.TextXAlignment = Enum.TextXAlignment.Left
	lineLabel.TextYAlignment = Enum.TextYAlignment.Top
	lineLabel.TextColor3 = Color3.fromRGB(245, 241, 230)
	lineLabel.Text = ""
	lineLabel.Parent = box
	local limit = Instance.new("UITextSizeConstraint")
	limit.MaxTextSize = 16
	limit.Parent = lineLabel

	local button = Instance.new("TextButton")
	button.Name = "Close"
	button.BackgroundTransparency = 1
	button.Text = ""
	button.Size = UDim2.fromScale(1, 1)
	button.ZIndex = 2
	button.Parent = box
	button.Activated:Connect(function()
		box.Visible = false
		hideAt = 0
	end)
end

local function place()
	if not box then
		return
	end
	local vp = viewport()
	local r = HudLayout.talkBox(vp)
	box.Position = UDim2.fromOffset(r.x, r.y)
	box.Size = UDim2.fromOffset(r.w, r.h)
	box:SetAttribute("TalkRect", string.format("%d,%d,%d,%d", r.x, r.y, r.w, r.h))
end

-- One short line: cut at MAX_LINE and wrapped onto at most MAX_LINES lines.
local function tidy(text)
	local one = string.gsub(tostring(text or ""), "%s+", " ")
	one = string.gsub(one, "^%s+", "")
	one = string.gsub(one, "%s+$", "")
	if #one > MAX_LINE then
		one = string.sub(one, 1, MAX_LINE - 1) .. "."
	end
	return one
end

-- Show one line from one person. The old line is replaced, never joined.
function TalkBox.say(name, text)
	if not box then
		return
	end
	local line = tidy(text)
	if line == "" then
		return
	end
	lines = { line }
	who.Text = string.upper(HudLayout.displayName(name))
	lineLabel.Text = line
	place()
	box.Visible = true
	hideAt = os.clock() + SHOW_SECONDS
	box:SetAttribute("TalkLines", #lines)
	box:SetAttribute("TalkWho", who.Text)
end

function TalkBox.hide()
	if box then
		box.Visible = false
	end
	hideAt = 0
end

-- The bag is 340 x 260 and stands in the middle of the screen. On a tall screen the box has a band of its
-- own; on a 360 px tall screen the bag leaves no band at all, so the box gives way: while a full panel is
-- open the box is hidden, and it comes back when the panel closes.
local panels = {}
panels[#panels + 1] = "HG_Bag"
panels[#panels + 1] = "HG_Gems"
panels[#panels + 1] = "HG_Shop"

local function bagOpen(): boolean
	for _, name in ipairs(panels) do
		local gui = playerGui:FindFirstChild(name)
		if gui and gui:IsA("ScreenGui") then
			for _, child in ipairs(gui:GetDescendants()) do
				if child:IsA("GuiObject") and child.Visible and child.AbsoluteSize.Y > 200 then
					return true
				end
			end
		end
	end
	return false
end

-- Every frame the box is up, its rectangle is checked against the two things it must not cover. A hit is
-- printed once with the numbers, so a screen that breaks the rule says so instead of hiding it.
local warned = false
local function watch()
	if not box then
		return
	end
	-- the line lives for 5 s; the box shows whenever it can and hides while a panel is open
	if hideAt <= 0 or os.clock() > hideAt then
		hideAt = 0
		if box.Visible then
			box.Visible = false
		end
		return
	end
	if bagOpen() then
		if box.Visible then
			box.Visible = false
		end
		box:SetAttribute("TalkClear", true)
		return
	end
	if not box.Visible then
		box.Visible = true
	end
	local vp = viewport()
	local mine = HudLayout.talkBox(vp)
	local bag = HudLayout.bagRect(vp, 260)
	local bar = HudLayout.bottomBar(vp).row
	if (HudLayout.crosses(mine, bag) or HudLayout.crosses(mine, bar)) and not warned then
		warned = true
		print(string.format("[TalkBox] OVERLAP at %dx%d: box %d,%d %dx%d bag %d,%d %dx%d",
			vp.w, vp.h, mine.x, mine.y, mine.w, mine.h, bag.x, bag.y, bag.w, bag.h))
	end
	box:SetAttribute("TalkClear", not (HudLayout.crosses(mine, bag) or HudLayout.crosses(mine, bar)))
end

build()
place()

local remote = ReplicatedStorage:WaitForChild("HG_Talk", 30)
if remote and remote:IsA("RemoteEvent") then
	remote.OnClientEvent:Connect(TalkBox.say)
end

game:GetService("RunService").Heartbeat:Connect(watch)

player:SetAttribute("HG_TalkAt", os.clock())
print("[TalkBox] ready: one box, lines of 92 letters or less, closes itself after 5 s")
return TalkBox
