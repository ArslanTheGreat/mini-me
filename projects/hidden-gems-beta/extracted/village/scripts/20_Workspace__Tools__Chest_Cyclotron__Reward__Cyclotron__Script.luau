-- Workspace/Tools/Chest_Cyclotron/Reward/Cyclotron/Script  [Script]  enabled=True
local event = script.Parent.ChangeTime

event.OnServerEvent:Connect(function(player, newTime)
	game.Lighting:SetMinutesAfterMidnight(newTime)
end)