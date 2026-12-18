# BETA map audit round 16 of 20 (place 102583151469622)

## Saved version
- BETA place `102583151469622` saved through `save_place` with notes `"Round 16 map audit"` as **v828** (ACK: `{"message":"Saved to Roblox.","notesSaved":true,"location":"TeamCreate","version":828,"status":"Saved"}`).
- Published stays **v681**; nothing published. Hollow Lanterns and Lost Meridian were not edited or saved. `SAVE-LOCK.md` was not edited (Lost Meridian round 12 lock untouched).

## 320 px fixes (real Play, camera 319x547, Gui safe height 489)
- **HG_Ultimate.HG_UltBar overlap fixed (Edit + saved):** `UltimateBar.luau` now sets `gui.IgnoreGuiInset = false` and `panel.Position = UDim2.new(0, 12, 0, 96)` with a Round 16 comment. Play layout: wallet `Bar=12,8 108x52`, `UltBar=12,96 296x44`, `TopBar=126,8 81x28`, `PickChip=263,8 44x44`, `GUIDE=12,141 128x44`, chip `12,60 196x34`. Bar ends at y60, chip 60..94, UltBar 96..140, GUIDE starts 141: no overlap.
- **Reveal CardChip coverage fixed (Edit + saved):** narrow-phone chip moved to `y=60 - gui.AbsolutePosition.Y` and resized to `196x34` in `placeRevealChip`; wide layout restores `196x42`. Play: chip rect `12,60 196x34`, centre `110,77`, top hit at centre is `GirlCards.CardChip`.

## Play checks (320 px)
- **Mica chip -> cinema PASS:** tier 1 core shown (`Tier 1 core`), announce mica hid core and showed chip; real mouse click on chip centre opened reveal cinema (`cinema=true`, `attr=true`, `DisplayOrder=60`, rect `0,0 319x489`); real click to dismiss closed it (`cinema=false`, `attr=false`, `DisplayOrder=0`).
- **Collection open/close PASS (modal state script-opened):** open state `vis=true edge=CARDS do=60`, Close `213,6 100x26`; real click at (263,39) closed it (`vis=false edge=nil do=0`).
- **Outfitters buy + toast PASS:** with test wallet seeded in the Play session only, `Market.request(pl,"pick_up","buy")` returned `bought Copper Pickaxe` (`shards 650 -> 0`, `glimmer 70 -> 25`, `pick 2 -> 3`), toast attribute `Bought Copper Pickaxe`; HudNotices self-displays the toast: label `"Bought"` at `253,264 54x24 fits=true`; screenshot `shots/play_320_toast_ok.jpg`.
- **FieldBag Gear PASS:** panel `12,71 295x406`; both card rows fit (`Contents 24,197 271x224`); Stone Pickaxe price `"250 Shards + 20 Glimmer"` one line, box `82.3x24`, bounds `78x8`, `fits=true`, `singleLine=true`.
- **HUD layout:** see `hud-320-final.txt`; no overlaps among wallet bar, TopBar, PickChip, UltBar, card chip, GUIDE, Quest panel, party edge, Guide button, health bar, two-row bottom bar, Jump/thumb.
- **Environment note:** fresh Play boot hit the known Studio script timeout at `ServerScriptService.BetaServer.Boot:74` (VillageCavern start); test checks used the existing workaround: start `GirlCards/Shop/Guide/Ride/Party` modules manually and restart `GirlCardsClient`. This is a Studio test machine artifact, not a place code change.

## Open items
- FPS in town, Tavern and deep cavern was not measured this round (Play restarts and server boot timeouts consumed the time).
- Bank back-wall and Tavern porch lighting were not tuned or re-shot this round; they remain open from round 15.
- Mica core card did not re-show immediately after the cinema was dismissed in the last quick run (cinema open/close passed; earlier round 16 test showed core return; re-check next round).
- Collection open was script-assisted for the modal state; real click close passed.
- Server Boot timeout in Studio Play remains a test-environment open item.
- `HudNotices` is place-only (not in repo src); its saved change is recorded here only.

## Files changed in BETA (10 scripts)
- `ReplicatedStorage.Shared.HudLayout`
- `StarterPlayer.StarterPlayerScripts.BetaClient`: `VillageSnipeHud`, `GuidanceHud`, `GuidePanel`, `GemkinPanel`, `MineLifeClient`, `GirlCardsClient`, `UltimateBar`, `HudNotices`
- `StarterPlayer.StarterPlayerScripts.FieldBag`
