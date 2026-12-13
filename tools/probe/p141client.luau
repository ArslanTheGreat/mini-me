local Lighting = game:GetService("Lighting")
return string.format("client clock=%.2f brightness=%.2f ambient=%s", Lighting.ClockTime, Lighting.Brightness,
	tostring(Lighting.OutdoorAmbient))
