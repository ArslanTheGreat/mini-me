# The Forge and Roblox pickaxe research

Research notes for Hidden Gems, 16 Dec 2026. Sources are public web pages read that day.

## 1. The Forge (Roblox, game id 76558904092080)

- RPG and simulation: mine ore, forge gear, fight enemies. Pickaxe is the mining tool; it cannot parry or count as a weapon kill.
- Controls: LMB swings pickaxe or weapon (tap = one swing), E interact, Shift sprint, F block, T inventory, number keys hotbar, Q dash, Z/X skills, R or right-click heavy attack (weapon only).
- "Hold to Mine" setting: when on, holding LMB keeps the pickaxe swinging. A known quirk: hold LMB with the pickaxe then open the exit screen and the swing loops forever.
- Mining has three stats:
  - Mining Speed: swing rate. Lightite +30% (fastest), Stonewake's -30%, Demonic -10%, Dev's Bane +300%.
  - Mining Damage (Mining Power): damage per hit. The wiki says it varies with each hit, so hits are a roll in a range, not a fixed number. Stone 3, Iron 10, Gold 16, Cobalt 40, Titanium 55, Lightite 100, Magma 135, Demonic 200 (wiki also lists 180 in one place), late-game 550 to 1500.
  - Luck: chance of rarer ore drops. Rises with pickaxe tier and quality, runes, races, potions, totems, achievements.
- Rocks are HP boxes with a minimum Mining Power gate:
  - Pebble 15 HP, needs 3+
  - Rock 45 HP, needs 7+
  - Boulder 100 HP, needs 13+
  - Basalt Rock 250 HP, needs 16+
  - Basalt Vein 2,750 HP, needs 78+
  - Volcanic Rock 4,500 HP, needs 100+
  - Lucky Block 10,000 HP, needs 1
  - Rocks with a white sparkle have increased luck.
- Pickaxes are bought from Miner Fred (Stonewake's Cross, Forgotten Kingdom) or found in quests/depths. 32 pickaxes, each with Mining Power, Luck Boost, Rune Slots, and some with speed buffs or debuffs. Upgrading is buying a better tier, plus runes.
- What this means: the hit is stat-driven. Damage lands per swing, gated by tool power against rock required power, with an HP bar and RNG ore roll. The exact animation frames and hitbox are not published.

## 2. How Roblox games usually do a pickaxe swing

- Input: a `Tool` with `Tool.Activated` (fires on click while equipped); `Tool.Equipped` to start the swing setup. Server checks cooldown with `os.clock()` so the client cannot spam.
- Swing animation: `Animator:LoadAnimation(Animation).Play()` on the character. For a single-swing tool, play once and block the next click with a debounce until the track ends or a cooldown passes.
- Hit timing: an animation event marker on the contact frame in the Animation Editor, read with `track:GetMarkerReachedSignal("Hit")`. Markers are client-side, so the client fires a RemoteEvent and the server does the damage. Do not poll `TimePosition` or rely on the server seeing markers directly.
- Hit shape: a raycast from the pick head or handle, or an overlap query (`GetPartsInPart`, `GetPartBoundsInBox` on a temporary region part) with the attacker filtered out, and a per-swing hit list so one swing hits each rock once. Client-side hit detection with server verification feels tighter than pure server rays.
- R6 rig facts: stock R6 has 6 Motor6D joints (Neck, Waist, Left/Right Shoulder, Left/Right Hip). There is no elbow or wrist joint. An R6 arm swing is shoulder rotation only; an elbow or wrist bend needs extra joints or a custom rig. R15 has elbow and wrist joints.
- "One swing, one hit" and cooldown: every source uses a debounce or animation-stopped gate. Hold-to-mine can be a loop that re-triggers while the button is down, with the same per-swing gate.

## 3. What this means for our pickaxe work

- Our locked rules already match the common Roblox pattern: one hit per click, 20 frames at 30 fps, contact frame 7 (about 0.233 s), grip 0 out / 45 forward.
- The Forge separates the visual swing from the damage gate: damage comes from tool power vs rock requirement, not from the pick head physically touching the rock. Our R6 reach limit (study says the head cannot reach +2.87 forward with the locked pose) matters for how it looks against the clip. It does not block a stat-based hit.
- Stock R6 cannot bend elbow or wrist, same as our reach study found. A clip-true arm needs a rig change.

## Sources

- The Forge wiki, Mining: https://forge-roblox.fandom.com/wiki/Mining
- The Forge wiki, Pickaxes: https://forge-roblox.fandom.com/wiki/Pickaxes
- The Forge on Roblox: https://www.roblox.com/games/76558904092080/The-Forge
- Gamepur beginner guide: https://www.gamepur.com/roblox/the-forge-beginners-guide
- Droid Gamers guide: https://www.droidgamers.com/guides/how-to-play-the-forge
- Roblox Creator Hub, Tool: https://create.roblox.com/docs/reference/engine/classes/Tool
- Roblox Creator Hub, Animation events: https://create.roblox.com/docs/animation/events
- Devforum, tools and animation tutorial: https://devforum.roblox.com/t/how-to-create-tools-and-animate-them-tutorial/1381513
- Devforum, animation marker to server: https://devforum.roblox.com/t/help-with-animation-markers/3165325
- Devforum, hitboxes: https://devforum.roblox.com/t/the-basics-of-combat-games-hitboxes/3002930
