local H = require(game.ReplicatedStorage.Shared.HudLayout)
local Notices = require(script.Parent.HudNotices)
local player=game.Players.LocalPlayer
local warnings = {
	retry = "Save pending. Stay connected while we retry.",
	conflict = "Newer save found. Rejoin before continuing.",
	unavailable = "Progress won't save this session. Rejoin to retry.",
}
local function status()
	Notices.push(warnings[player:GetAttribute("HG_SaveState")])
end
local function toast() Notices.push(player:GetAttribute("BETA_Toast")) end
player:GetAttributeChangedSignal("HG_SaveState"):Connect(status)
player:GetAttributeChangedSignal("BETA_ToastAt"):Connect(toast)
status()
toast()
