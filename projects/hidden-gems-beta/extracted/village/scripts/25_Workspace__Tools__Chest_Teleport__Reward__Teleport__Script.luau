-- Workspace/Tools/Chest_Teleport/Reward/Teleport/Script  [Script]  enabled=True
script.Parent.TeleportEvent.OnServerEvent:Connect(function(player, cframe)
	player.character.HumanoidRootPart.CFrame = player.character.HumanoidRootPart.CFrame + cframe
end)