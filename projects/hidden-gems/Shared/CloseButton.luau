--!nonstrict
-- ReplicatedStorage/Shared/CloseButton
-- Pass 144, the owner's word of 13 Dec 2026: every close button is 100 x 26 in the same place, the top right
-- corner, 6 px inside the panel edge. A player learns the close once and it works on every panel.
--
-- One builder, so a panel cannot drift: the bag (top and bottom), the five HUD panels, the guide, the gear
-- page, the settings page, the quality panel and the Deep Well all call this function.

local CloseButton = {}

CloseButton.W = 100
CloseButton.H = 26
CloseButton.INSET = 6

-- y is the distance from the top edge; the bag's second close passes its bottom inset, everything else
-- leaves it out and gets the top right corner.
function CloseButton.make(parent: Instance, name: string?, y: number?): TextButton
	if typeof(parent) ~= "Instance" then
		return nil
	end
	local b = Instance.new("TextButton")
	if type(name) ~= "string" or name == "" then
		name = "Close"
	end
	b.Name = name
	b.AnchorPoint = Vector2.new(0, 0)
	if type(y) ~= "number" or y ~= y or math.abs(y) == math.huge then
		y = CloseButton.INSET
	end
	b.Position = UDim2.new(1, -(CloseButton.INSET + CloseButton.W), 0, y or CloseButton.INSET)
	b.Size = UDim2.fromOffset(CloseButton.W, CloseButton.H)
	b.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	b.Font = Enum.Font.BuilderSansBold
	b.TextSize = 12
	b.TextScaled = false
	b.TextColor3 = Color3.fromRGB(245, 241, 230)
	b.Text = "CLOSE"
	b.BorderSizePixel = 0
	b.Parent = parent
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 8)
	corner.Parent = b
	return b
end

return CloseButton
