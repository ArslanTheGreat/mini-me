# HUD CORNER

Spec only. No game code. Bottom-left is for health only.

## 1. What is there now
- Health bar (`MineLifeClient.luau:26-31`): `Position = UDim2.new(0, 16, 1, -92)`, `Size = UDim2.fromOffset(250, 42)`. At 720 x 1280: x 16-266, y 1146-1188.
- Ultimate bar (`UltimateBar.luau:26-29`): `Position = UDim2.new(0, 12, 1, -96)`, `Size = UDim2.fromOffset(296, 44)`. At 720 x 1280: x 12-308, y 1184-1228.
- Overlap: x 16-266 (250 px wide) and y 1184-1188 (4 px tall), so 250 x 4 px = 1,000 px². The ultimate bar covers the lower 4 px of the health bar.

## 2. Where it should go
- Top-left, under the top strip and clear of the middle: `Position = UDim2.new(0, 12, 0, 110)`, same size `296 x 44`.
- At 720 x 1280: x 12-308, y 110-154. Banner ends at y 104 (6 px clear); currency strip starts at y 174 (20 px clear); health bar starts at y 1146; bottom row starts at y 1173.6. No thumb area, no bottom row, no health bar.

## 3. The smallest change
- `UltimateBar.luau:29` only: `panel.Position = UDim2.new(0, 12, 1, -96)` becomes `panel.Position = UDim2.new(0, 12, 0, 110)`. Change nothing else in that file.

## 4. What must not change
- Health bar in `MineLifeClient.luau`; Boofy's bottom row (`HudLayout.bottomBar` / `VillageSnipeHud`); cards (`GirlCardsClient.luau`); bag (`BagClient.luau`).
- Ultimate numbers (`Ultimate.luau`): `Ultimate.CHARGE.cap = 100`, `Ultimate.COOLDOWN = 45`; no camera write.

## 5. Proof
- One 720 x 1280 frame with both bars visible and at least 6 px apart; print both offsets: `health Position (0,16,1,-92), Size (250,42)` and `ultimate Position (0,12,0,110), Size (296,44)`. Read `HG_UltCharge` and `Mine_Health` to show both bars drawn.
