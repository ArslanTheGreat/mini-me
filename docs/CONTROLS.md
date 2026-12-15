# CONTROLS - one thumb on a phone

Spec only. No game code. Phone-first: every move works with one thumb at a time.
## 1. Every move
| move | input today | phone input | exists? |
| --- | --- | --- | --- |
| Walk | WASD / left stick | left stick | yes |
| Sprint | Shift; phone stick at edge 0.4 s | hold-forward 0.4 s (decided) | yes |
| Sprint burst | starts on the sprint edge | holds stick at edge | yes (v666) |
| Jump | Space / jump button | tap jump | yes |
| Double jump | tap jump again in air | tap jump again | yes (v651) |
| Jump tuck | same as double jump | same | yes (v660) |
| Pickaxe swing | click, F, pad X, tap world | tap rock or world (decided) | yes |
| Climb | none | hold stick into wall; takes over from sprint | no (plan #10) |
| Crouch | none | small hold; none exists, Boofy HUD list | no (plan #11) |
| Prone | none | same small hold; waits on crouch | no (plan #11) |
| Parkour vault | none | run into low wall | no (plan #9) |
| Ultimates | tap UltimateBar / V | tap the bar | 3 of 6; Verdant first (plan #12) |
## 2. The one-thumb rule
- No move may need two touches at once. One move is one hold, one tap or one auto trigger.
- **Conflict:** sprint + jump + climb on one thumb. Sprint is hold-forward, climb is hold-forward into a wall, and jump is the other thumb; climb takes over the stick, never asks for a second touch.
- Jump and double jump are taps, never holds. Vault is auto; ultimates are a tap on the bar.
## 3. Buttons today (read only; Boofy owns them)
| button | where | mark |
| --- | --- | --- |
| BAG | SnipeHud bottom row | keep; board stays in bag |
| GEMS | SnipeHud row, bound in HudButtons | keep |
| PARTY | SnipeHud row | SOON; disabled in HudButtons |
| MAP | SnipeHud row | SOON; disabled in HudButtons |
| SHOP | SnipeHud row, bound in HudButtons | keep |
| SET | SnipeHud row | keep; settings |
| CLOSE | HudButtons panels | keep |
| TOOLS | HudButtons / BAG panel | keep |
| GEMS, SHOP, TOOLS rows | HudButtons panels | keep (dynamic labels) |
- No button says SWING or SPRINT. SWING, SPRINT and BOARD are already gone.
## 4. Cheapest phone solutions, in order
1. **Hold-to-sprint:** stick edge 0.4 s, already in PlayerMoves. Risk: stick drift starts sprint.
2. **Tap the rock to swing:** tap world already swings. Risk: a camera drag or HUD tap can miss.
3. **Auto-climb when pressed against a wall:** hold forward, no button. Risk: accidental grabs; keep the 3.0-stud ray and 10° check tight.
## 5. Decided by Master
- No new buttons. No on-screen SWING, SPRINT or BOARD. Pickaxe swings on any tap; hold-forward 0.4 s sprints; board stays in BAG.
- Climb takes over the stick when pressed into a wall.
- Crouch has no control today. A small CROUCH hold is on Boofy's HUD list, not ours; prone waits on it too.
## 6. What we do not change
- No new HUD work by us. No change to locked movement: walk 18, sprint 26, turn, jump and tuck stay.
