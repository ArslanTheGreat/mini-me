# CONTROLS - one thumb on a phone

Spec only. No game code. Phone-first: every move must work with one thumb at a time.

## 1. Every move

| move | input today | phone input | exists? |
| --- | --- | --- | --- |
| Walk | WASD / left stick | left stick | yes |
| Sprint | Shift; phone stick at edge 0.4 s | hold stick at edge 0.4 s | yes |
| Sprint burst | starts on the sprint edge | holds stick at edge | yes (v666) |
| Jump | Space / jump button | tap jump | yes |
| Double jump | tap jump again in air | tap jump again | yes (v651) |
| Jump tuck | same as double jump | same | yes (v660) |
| Pickaxe swing | click, F, pad X, tap world | tap rock or world | yes |
| Climb | none | hold stick into wall | no (plan #10) |
| Crouch | none | tap stick centre | no (plan #11) |
| Prone | none | tap stick centre again | no (plan #11) |
| Parkour vault | none | run into low wall | no (plan #9) |
| Ultimates | tap UltimateBar / V | tap the bar | 3 of 6; Verdant first (plan #12) |

## 2. The one-thumb rule

- No move may need two touches at once. One move is one hold, one tap or one auto trigger.
- **Conflict to name:** sprint + jump + climb on one thumb. Sprint is stick edge, climb is hold forward against a wall, and jump is the other thumb. Holding forward on a wall must hand the stick from sprint to climb; climb must never ask for a second touch.
- Jump and double jump are taps, never holds. Vault is auto; crouch and prone are taps; the ultimate bar is a tap.

## 3. What the HUD already does

- Bottom row: BAG, GEMS, PARTY, MAP, SHOP, SET (`HudLayout.luau:63`). Live: BAG, GEMS, SHOP and SET; PARTY and MAP say SOON.
- BAG opens TOOLS; FIELD GUIDE is a separate button; UltimateBar is a tap target. Boofy owns all of these.
- New buttons would only be needed for: SPRINT (Master's choice), CROUCH/PRONE (if stick-centre tap fails), CLIMB (if hold-forward fails), SWING (the owner has said no).

## 4. Cheapest phone solutions, in order

1. **Hold-to-sprint:** stick at the edge for 0.4 s, already in `PlayerMoves`. Risk: stick drift starts sprint; sprint and climb pull the same thumb.
2. **Tap the rock to swing:** a tap on the world already swings. Risk: a camera drag or a HUD tap can miss or fire on the wrong touch.
3. **Auto-climb when pressed against a wall:** hold forward, no button. Risk: accidental grabs; the 3.0-stud ray and the 10° wall check must be tight.

## 5. Master's one question

- Does Master want an on-screen SPRINT button, or hold-forward (stick edge 0.4 s) to sprint? That is the only control question that needs his word.

## 6. What we do not change

- No new HUD work by us while Boofy owns it. No change to the locked movement: walk 18, sprint 26, turn, jump and tuck stay as they are.
