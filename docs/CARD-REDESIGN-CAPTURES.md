# Card redesign push and real Play captures

Date: 2026-12-18 (Central time evening). Place: BETA `102583151469622` in Studio on TahaLaptop (TEST ONLY). No save, no publish. BETA saved stays **v828**, published stays **v681**. Main BETA map mine, seams, mine lighting, mine mouth and seam colours were not touched or probed. `SAVE-LOCK.md`, Boofy's 13 read-only files, movement source and protected `Pickaxe.luau` were not edited.

## 1. Edit push (verified byte for byte)

Origin was pulled first (`fb01138ae`, card redesign pass 39), then origin moved while this job ran (pickaxe feel pass 68, then pass 40 full-size lead card at a new offset). Merged keeping both sides each time. Final Edit copies read back byte for byte equal to main:

| File | Edit path | Bytes pushed | sha256 (pushed text) | Readback sha256 | Result |
| --- | --- | --- | --- | --- | --- |
| CardArt | `ReplicatedStorage.Shared.CardArt` | 128655 | `3492e7081c83a390` | `a7c73556aa5f8509` | MATCH |
| GirlCardsClient | `StarterPlayer.StarterPlayerScripts.BetaClient.GirlCardsClient` | 125518 | `e29e2ce04637e75f` | `0ea6a6522176c3dc` | MATCH |
| GirlCompanions | `StarterPlayer.StarterPlayerScripts.BetaClient.GirlCompanions` | 32103 | `e1df7b02c66370b0` | `c460a59d9560b39f` | MATCH |
| PickaxeJuice | `ReplicatedStorage.Shared.PickaxeJuice` | 38416 | `cbac77084963190f` | `4105853afccab3cc` | MATCH |
| PickaxeJuiceClient | `StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeJuiceClient` | 162263 | `e8c42b69069c182d` | `c03676ba5a572f56` | MATCH |
| DeepWell | `ServerScriptService.BetaServer.DeepWell` | 47466 | `6c959cf2791e9bed` | `79779cc7260b4c0b` | MATCH |

- First push: CardArt 128655, GirlCardsClient 125518, GirlCompanions 31766 (`c52dbc776bfa55be`). Origin then moved: GirlCompanions refreshed to 32298 (`LEAD_SCALE = 0.65`), PickaxeJuice 37547, PickaxeJuiceClient 155520, DeepWell 47466. Origin then moved again (pass 40): GirlCompanions refreshed to 32103 (full 4.0 card, lead offset `(8.8, 0.4, 5.4)`), PickaxeJuice 37990, PickaxeJuiceClient 158953. Origin then moved once more (pickaxe feel pass 70): PickaxeJuice refreshed to 38416 and PickaxeJuiceClient to 162263; card files unchanged. The frames below are from the final 32103 / 38416 / 162263 state.
- Already matched main, not changed: PickaxeCarry 131702, NpcTalk 39631, People 50938, TownFolk 30604, TalkBox 27313, Guidance 39340.
- Protected `Pickaxe.luau` stays Edit 18367 B (not pushed). ToolMeshes still 5 (`starter, steel, titanium, obsidian, void`).

## 2. Fresh Play

Old Play was stopped and a fresh Play was started so the final Edit copies loaded. Viewport 2449 x 1101. Player `Mundane_Lion`, 1 player. Lead card billboard size 4.05 x 4.66 studs (full `CARD_W_SCALE = 4.0`), lead offset `(8.8, 0.4, 5.4)`. Play was left running with the card visible, collection closed and talk box closed. No save, no publish.

## 3. Captures (real Studio Play)

Folder: `captures/card-redesign-play/`

| Frame | What it shows | Verdict | Weird / note |
| --- | --- | --- | --- |
| `shoulder-card-spawn-1.jpg` | Spawn view, default camera, shoulder card on the right | PASS | Full-size card, bigger and wider and closer. Girl clearly visible in top half (face and upper body); top of her head/hair is cropped by the top edge. Bottom half readable: `Mica Vale`, `ROUGH`, `C` badge, square token, `Steady Hand`, `LV 1 - 0%`. Card fully on screen, nothing cut off. Clears the FOLLOW THE BEAMS board, the Lost Meridian sign/portal and HUD elements; sits over the white rock/portal glow right of the character. |
| `card-closer-1.jpg` | Closer camera on the shoulder card | PASS with weird look | Card face clear and readable, same portrait/data. Backing layers show around the face as a dark rounded square with white corner marks and white outline boxes around the card and data area when viewed close. Top of head still cropped. |
| `b-toggle-off-1.jpg` | Real B key press, cards off | PASS | Card hidden; board, portal and HUD clear. |
| `b-toggle-on-1.jpg` | Real B key press again, cards on | PASS | Card visible again, same as spawn. |
| `collection-open-1.jpg` | Real clicks BAG then CARDS, collection page open | PASS | Collection page opens; cards show portrait top half and name/data bottom half. Unmet cards show NOT MET veil with zone name; met Mica card shows portrait. Names and data readable; no text overflow seen. At 2449 wide the fixed 132 x 152 cards look small with empty space. Top of head cropped on Mica portrait. |
| `talkbox-open-1.jpg` | Real `HG_Talk` remote with TARN ASH lines | PASS | TARN ASH box bottom centre with 2 lines, CLOSE and `…` button; readable. No overlap with the card; card still clears board and portal. |

Not captured: **320 x 400-ish viewport**. The bridge exposes no viewport or device-size setter (tools list has no viewport tool; Player Emulator is a Studio UI feature, not a bridge viewport setter). Master should check this in Studio device emulator.

## 4. Play fault found (outside this push list)

Tapping the met Mica card in the collection fires the real click, but `ServerScriptService.BetaServer.GirlCards` line 205 errors: `attempt to call a nil value` in `setParty` (`persist(player)` is nil; no `persist` function exists in that file). The card detail view does not open. `server/GirlCards.luau` was not in this push list and was left untouched; it matches main in Edit. This needs a separate fix lane.

## 5. Weird looks for Master

1. Portrait top of head/hair is cropped at the top edge of the 128 x 74 hero window in the floating card and collection card.
2. Closer look at the floating card shows the backing layers (dark rounded square, white corner marks, white outline boxes around card/data) around the card face.
3. Collection cards are small at wide viewport (fixed 132 x 152) with lots of empty space; 320 x 400 not checked because the bridge cannot set the viewport.
4. Tapping a card in the collection does not open detail because of the server `GirlCards` line 205 `persist` nil error.
5. No blurred portrait, stretched art or text overflow seen in the captured frames.

## 6. What Master should check in fresh Play

1. Spawn and look right: shoulder card size, portrait top half, name/data bottom half, and that it clears the FOLLOW THE BEAMS board, Lost Meridian portal and HUD.
2. Press B: card hides; press B again: card shows.
3. Open bag, tap CARDS: collection page; check card size and text at 320 x 400 in Studio device emulator.
4. Tap the met Mica card: currently blocked by the server `GirlCards` line 205 `persist` nil error; check after that fix.
5. Open a talk box: TARN ASH box readable and clear of the card.
