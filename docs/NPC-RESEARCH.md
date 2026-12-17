# NPC research - pass 1 (2026-12-17, BUCK)

Sources read for NPC pass 1. The goal is to make Wellmouth's NPCs feel like the people in
The Forge and similar Roblox games: clear roles, a short approach-and-press-E talk, no
floating name tags, natural poses, and space to walk around each person.

Master's words:
> "npc they kinda ugly non functiong and bunched up" and "npc definitely need like 20 passes I
> mean loo into games on roblox like ours like the forge for example see what type of npcs they
> have and how they look feel and what's the interaction and take from that".

## What The Forge does

| Source | What it shows |
| --- | --- |
| [The Forge Wiki - NPCs](https://forgewiki.org/wiki/NPCs) | The NPC list is split by role: **Merchants**, **Quest Givers**, and **Specialists**. Each entry names the NPC, where they stand, and what they offer (shop stock, quest, or a service/lore). The wiki also has individual pages such as [Sensei Moro](https://forgewiki.org/wiki/Sensei_Moro). |
| [TechWiser - The Forge all NPCs and locations](https://techwiser.com/the-forge-all-npcs-locations) | Groups the cast as **Quest Givers**, **Shop NPCs**, **Time-Limited NPCs**, and **Miscellaneous** across the islands, with locations and what each one does. The interaction is to walk up to the NPC and press **E**. |
| [Game8 - The Forge NPC list](https://game8.co/games/The-Forge/archives/572939) | Another location/role index of the Forge cast (merchants, quests, specialists) with links to individual NPC pages. |
| [Roonby - The Forge NPC guide](https://roonby.com/2026/01/05/all-the-forge-npc-guide-locations-quests-and-what-they-do) | Summarises locations, quests, and what each NPC does; confirms the cast mixes shop, quest, and service roles rather than one generic "villager" role. |

What to take from The Forge:

1. **Roles are legible.** A person is a merchant, a quest giver, a specialist, or a casual
   local. In our town that means Marlow (merchant), Sedge (well), Bram (forge), the queue
   pair, the sweeper, the walkers, and the sitter should read as different people through
   clothing silhouette and colour, not through a name floating over their head.
2. **Interaction is one press.** Approach, press E, get the service or a short line. No
   long lore wall. Our TalkBox already caps at three short lines (46 letters each).
3. **Placement is tied to place.** NPCs stand near the landmark they belong to, with a
   clear approach lane. We de-bunched the plaza/Kiln portal cluster in pass 1.
4. **No name plate needed before the talk.** The Forge NPCs are known by where they stand
   and what they sell/do; our rule is Elder Ring / Blox Fruits style: generic prompt before
   talking, reveal the name in the dialog box after talking.

## What Blox Fruits does

| Source | What it shows |
| --- | --- |
| [Blox Fruits Wiki - NPCs](https://bloxfruitswiki.org/wiki/npcs) | NPC pages divide the cast into shop, quest, ability/service, and misc roles, with location and what each NPC does. |
| [Blox-Fruits-Wiki - NPCs](https://blox-fruits-wiki.com/wiki/npcs) | NPC index by island and role, including quest and shop functions. |
| [BFFR Wiki - NPCs](https://bffr.fr/wiki/en/quetes/npcs) | Quest NPC listing with location and quest purpose. |

What to take from Blox Fruits:

1. **Proximity interaction, not click-on-body.** You walk near the NPC, a prompt appears,
   and you interact. The NPC turns toward the player when spoken to.
2. **One NPC, one clear job.** Shop, quest, or a short hint. If a hook is not ready, the
   NPC still gives a clean short line and never errors.
3. **Appearance stays readable at distance.** Flat blocky Roblox characters with strong
   shirt/pants contrast. No painted texture, no aura, no trail.

## Roblox platform guidance

| Source | What it shows |
| --- | --- |
| [ProximityPrompt](https://create.roblox.com/docs/ui/proximity-prompts) | Built-in prompt with `KeyboardKeyCode = E` and touch tap; `ActionText`, `ObjectText`, `HoldDuration`, `MaxActivationDistance`, `RequiresLineOfSight`. Good for the E/tap interaction. |
| [Character appearance](https://create.roblox.com/docs/characters/appearance) | `HumanoidDescription` carries `Shirt`, `Pants`, body colours, and scale values; `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)` builds a stock R6 model with real R6 joints and Humanoid. Catalog clothing is applied by asset ID, so the game does not weld fake clothes, hair, hats, or props. |
| [Dialog class reference](https://create.roblox.com/docs/reference/engine/classes/Dialog.md) | Roblox's legacy `Dialog`/`DialogChoice` class; it is old and not the layout we want for a clean responsive talk box. We keep our own `TalkBox` client UI and `HG_Talk` remote. |
| [How to build a simple dialog system on Roblox](https://create.roblox.com/docs/videos/how-to-build-a-simple-dialog-system-on-roblox) | Server prompt/remote -> client dialog pattern, with a close path. |
| [DevForum - NPC dialogue system like Grow a Garden](https://devforum.roblox.com/t/npc-dialogue-system-like-grow-a-garden/4144102) | Community pattern for a proximity prompt opening a single dialog box that closes cleanly and can be reopened. |

What to take from the platform docs:

1. Use a stock R6 Humanoid model from `CreateHumanoidModelFromDescription`; never weld
   fake body parts, clothes, hair, hats, or held props. That matches the R6 rule: stock
   parts, joint `C0` only, never `Right Shoulder.Transform`.
2. Use `Shirt` / `Pants` asset IDs from the public catalog (asset type 11 Shirt, 12 Pants)
   for flat classic clothing.
3. Use one `ProximityPrompt` per person with a generic `ObjectText` ("Villager") and
   `ActionText = "Talk"`, `HoldDuration = 0`, `MaxActivationDistance = 10`,
   `RequiresLineOfSight = false`, `KeyboardKeyCode = E`.
4. Keep one talk box. Closing it by hand must tell the server so the next E press opens
   lines again, and the box title shows the real name only after the talk.

## Chosen classic catalog clothing (verified 2026-12-17)

Each asset was checked on 2026-12-17 through the Roblox catalog details/search endpoints
and by looking at its thumbnail. Shirt IDs are asset type 11; pants IDs are asset type 12;
all were public and free/cheap classic items (5-10 Robux), with no off-sale or limited
items. ClassicPants search was used to confirm some pants IDs because the details endpoint
returned an error for them.

| Asset ID | Type | Name | Used by |
| --- | --- | --- | --- |
| 6728405745 | Shirt (11) | Merchant + | Marlow |
| 80479989846578 | Shirt (11) | Villager + | Ida |
| 15731673609 | Shirt (11) | Tunic + | Nell |
| 12814588593 | Shirt (11) | Tunic (+) | Sedge |
| 987696890 | Shirt (11) | Blacksmith + | Bram |
| 23784268 | Shirt (11) | Miner | Toby, Mica Vale |
| 6714776044 | Shirt (11) | Tunic | Rowe, Pippa Posy |
| 121992352935793 | Shirt (11) | Blacksmith's Green Apron | Pip |
| 112878033548602 | Shirt (11) | Blacksmith's Yellow Apron | Ottilie |
| 11199196921 | Pants (12) | Medieval Pants | Marlow, Nell |
| 6185594263 | Pants (12) | Rustic Pants | Ida, Bram, Mica Vale |
| 4128128295 | Pants (12) | Black Pants | Sedge, Rowe, Pippa Posy |
| 5346881935 | Pants (12) | Brown Pants | Toby, Pip, Ottilie |

Catalog detail endpoint pattern used for the check:
`https://economy.roblox.com/v2/assets/<assetId>/details` (assetType 11 Shirt / 12 Pants).
Catalog search pattern for ClassicPants:
`https://catalog.roblox.com/v1/search/items?category=Clothing&subcategory=ClassicPants&keyword=<name>`.

## Pass 1 design rules taken from this research

- **Look:** stock blocky R6 with flat classic clothing IDs and stock scale (HeightScale
  1, WidthScale 1, DepthScale 1, HeadScale 1, BodyTypeScale 0, ProportionScale 0). No R15,
  no welded fake parts, no painterly textures, no trail or aura, no hair/hat/prop/stool/gem
  parts. Face is a simple SurfaceGui drawn on the stock Head.
- **Name:** no `NameBoard`, no `BubbleBoard`, no `BillboardGui`, no humanoid name or
  health display. `PersonName` attribute stores the name; `NpcTalk` sends the real name to
  `TalkBox` only after the player presses Talk.
- **Interaction:** one ProximityPrompt per townsperson and only for real townsfolk, never
  for the card-only `Girl_` models in `DeepWellGirls`. Generic "Villager" prompt before
  talking. Manual close sends `"closed"` on `HG_Talk` so the next press reopens lines.
- **Placement:** one standing spot per NPC on solid ground, at least 10 studs apart, facing
  the path or landmark, with `findSpot`/`clearAt` obstruction avoidance.
- **Idle:** R6 joint `C0` only: light shoulder sway, subtle head yaw toward a nearby player,
  smooth body turn to the player when close, walkers swing hips and shoulders through `C0`.
