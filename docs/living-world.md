# Living World (v55)

This page is the operator summary for build **55**, the Living World pass. The pure data
lives in `src/shared/Discoveries.luau`, `src/shared/Wayfarers.luau` and
`src/shared/Mythicals.luau`; the authored three-view sheet is
[`projects/hidden-gems/assets/specs/living-world.md`](../projects/hidden-gems/assets/specs/living-world.md).
The server runtime is `src/server/LivingWorld.luau`. The client reads the Field Guide from
`src/client/FieldGuide.luau`.

## What is new

The v54 world was large but mostly silent between veins. v55 gives the player three
reasons to leave the shortest mining route:

1. **28 authored discoveries.** 22 are built waystones, three are wayfarer meetings and
   three are mythical sightings. Every launch biome and all three Cinder tiers have at
   least one. The guide remembers what each player has read.
2. **Three wayfarer quests.** Orin asks for five named landmark stones, Nia asks for both
   Glasswater markers, and Vael asks for one mythical sighting. Progress is derived from
   the discovery set; the return trip is the reward moment. Rewards are **160, 200 and
   220 gems**.
3. **Three mythical creatures.** Aurora the Frost Stag walks the Frost Ridge, the
   Tidecrown circles beneath Glasswater, and the Aetherwing crosses above Skyreach. Each
   is a hand-built primitive model with an orbit, pulse, trail and sight radius.
4. **Repeatable echo wisps.** Eighteen echo sites around the world respawn for each player
   on a **240-second** timer. Each gives 9–18 gems and increments a saved `echoes` counter.
   The authored guide can be completed; the echo loop simply has no completion state.
5. **Mining resonance.** A steady swing chain from 1 to 9 adds **+1.5% per step** to the
   break payout, capped at **+12%**. Waiting longer than 1.6 seconds resets the chain. The
   server owns the chain and the reward; the client only draws the nine pips.

## Hero view

The first ten seconds are the pitch. From the Gateway Meadow spawn the player can see the
Wayfarer's Gate waystone to the north and Orin's warm staff light to the east. The gate rune
is the saturated focal point; the NPC is the only human silhouette against the tree line.
Nothing in the shot requires the Field Guide to understand: stone means discovery, a person
means conversation, a cyan wisp means a repeatable reward.

## Turnaround view

Walk around a waystone and it stays legible from all four sides: three glass shards catch the
neon rune from different angles, and the black obelisk gives a stable silhouette against
snow, sand, water and basalt. Walk around a wayfarer and the staff orb, satchel and hood
separate the front from the back. The mythical orbit is designed to pass through the player's
view rather than circle behind the same ridge forever.

## Exploded structural view

The Quiet Ring adds seven low standing stones around its waystone, so the hint describes
real geometry. Every other landmark is one rooted model: base, structural stone, glowing
focal part and optional nameplate. Every wayfarer is base, robe, torso, hood, head, hands, staff, light and prompt.
Every echo is a core, four shards, a light and a label. Decorations are anchored and
non-collidable; the server owns the prompt, the discovery trigger and the reward. The authored
part counts, palettes and attachment values are in
[`assets/specs/living-world.md`](../projects/hidden-gems/assets/specs/living-world.md).

## Route and placement

The waystones are deliberately on existing routes, never inside a mesa or behind a gate
that has not been introduced yet.

| Area | Waystones | Wayfarer / mythical |
| --- | --- | --- |
| Gateway Meadow | Wayfarer's Gate, Sunrise Camp | Orin at the Cairn |
| Whispering Pines | Whispering Shrine, Heart of the Pines | — |
| Sunken Lake | Sunken Dock, Glimmer Isle | — |
| Redstone Canyon | Redstone Arch, Answering Wall | — |
| Frost Ridge | Frost Obelisk, Frozen Heart | Aurora |
| Ashen Reach | Ashen Gate, Cinder Spine | — |
| Mossback Highlands | Mossback Arch, Quiet Ring | — |
| Glasswater Deeps | Glasswater Dock, Reef Dome | Nia; the Tidecrown |
| Skyreach | Skyreach Dock, Long Step, High Island | Vael; the Aetherwing |
| Cinder Descent | Ember Crane, Grotto Heart, Abyssal Geode | — |

The three wayfarer models are built at:

- **Orin, the Cartographer** — `(31, 1.2, 199)`, beside the Wayfarer's Cairn.
- **Nia, the Tidekeeper** — `(240, 1.95, 604)`, standing on the Glasswater boardwalk.
- **Vael, the Skykeeper** — `(20, 82, 612)`, on the Skyreach dock clear of the vehicle apron.

Each has a server-owned primitive body, glowing eyes, a staff with a light and mote
emitter, an idle bob and sway, a world-space nameplate and a `ProximityPrompt` with a
16-stud activation range. The prompt only opens conversation; the server checks distance
again, owns the current node and validates every choice.

## Dialogue model

The dialogue tree is static data in `Wayfarers.luau`, with nodes for `intro`, `more`,
`active`, `ready`, `reward`, `done` and `advice`. A quest has only two saved states,
`active` and `done`; progress is always computed from the codex. The flow is:

1. The prompt calls `LivingWorld.talk`, which awards the NPC's field note on first
   meeting and resolves the root node for the player's quest state.
2. The server sends `DialogueEvent = serial|npcId|nodeId`.
3. The client renders the node from the shared tree and sends
   `HiddenGemsAction:FireServer("DialogueChoice", { npc, node, choice })`.
4. The server rejects a stale node, an unknown choice, a distant player or a completion
   whose derived progress is below the goal. Only the server adds the reward and sets
   `quests[npcId] = "done"`.

This follows the server-authoritative pattern used by
[`Reuvi/Dialogue-Quest-NPC`](https://github.com/Reuvi/Dialogue-Quest-NPC),
[`tralfa42real/roblox-quest-dialogue-system`](https://github.com/tralfa42real/roblox-quest-dialogue-system)
and [`arakoDev/MrDialogue`](https://github.com/arakoDev/MrDialogue), while keeping the
scene's existing single validated RemoteEvent. The UI is original and primitive-built,
so no imported UI asset or third-party package is part of the runtime.

## Discovery and persistence

The save schema moves to **3**:

```lua
schemaVersion = 4
codex = { wayfarers_gate = true, ... }
-- v56 adds the chosen Muse and the per-Muse bond album; old schema-3 saves
-- load with their strongest owned gem selected.
muse = "mica"
museBond = { mica = 7 }
quests = { orin = "active", nia = "done" }
echoes = 12
```

`Persistence.clean` filters codex ids against `Discoveries.by_id`, filters quest ids and
states against `Wayfarers.by_id`, clamps the echo count and ignores any client-supplied
progress number. A malformed or older save keeps every gem, card and territory visit.

Discovery events are per-player attributes, not shared world state:

- `CodexIds`, `CodexFound`, `CodexAll`, `EchoCount` — the personal guide and landed count.
- `DiscoveryEvent = serial|id|reward` — the reveal card.
- `EchoEvent = echoes|reward|cooldown` — the echo callout.
- `QuestData = npc|state|done|goal;...` — quest cards and tracker.
- `QuestEvent = npc|accepted/complete|reward` — the quest banner.
- `DialogueEvent = serial|npc|node` — the conversation panel.

The server publishes these only after it has changed the authoritative state. The
client never writes a reward, a found id or a quest state.

## GUI

The Field Guide is a full-screen, code-built modal (default 800 × 540, scaled down to
0.42 on small screens) with:

- a bottom-right `FIELD GUIDE n/28` button above the Cards button, plus `G` and `Esc`;
- an entry list grouped into Landmarks, Lore, Secrets, Wayfarers and Mythicals, showing
  the hint while locked and the lore once read;
- a right rail with all three quest cards, their derived progress bars, the three
  mythical sightings and the saved echo count;
- a persistent bottom-centre quest tracker while a quest is active, clear of the gem
  discovery card and the bottom-right action buttons; quest toasts and echo callouts are
  suppressed while a wayfarer conversation is open;
- a slide-in discovery reveal with the biome, lore and gem reward;
- a full-screen wayfarer conversation with a primitive portrait, the shared dialogue text
  and numbered choice buttons;
- a compact `RESONANCE` meter with nine pips, a live percentage and a perfect-rhythm
  state, driven by the server's `MineChain` attribute.

The design follows Roblox's own guidance: feedback should be immediate and legible
([UI/UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design)),
short- and long-term goals should be visible ([onboarding](https://create.roblox.com/docs/production/game-design/onboarding)),
and quests should surface features and pay out frequently enough to create a reliable
loop ([quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design),
[retention](https://create.roblox.com/docs/production/analytics/retention)). The
GitHub level-design reference also used the "spawn-to-fun under 30 seconds" and "always
show the next goal" rules
([roblox-gamesmith](https://github.com/ishsharm0/roblox-gamesmith/blob/main/references/level-design.md)).

## Research boundary

The available environment can search public pages and GitHub, but it has no authenticated
YouTube Shorts, Instagram Reels or TikTok trend feed. This pass did **not** scrape,
download or claim to watch those feeds. The design research used the public Roblox
creator documentation above, the public GitHub dialogue/quest references and the
existing plan's rule that trend APIs are unavailable. No view count, engagement number or
"trending" claim is invented.

## Verification

- `tests/LivingWorld.spec.luau` covers the 28-entry catalogue, 22 waystones, 18 echo
  sites, every biome, all three wayfarers, quest progress derivation, every dialogue
  link, mythical orbit determinism and the 1–9 resonance chain.
- `tests/Persistence.spec.luau` covers schema-3 loading, id filtering, quest-state
  filtering, echo clamping and snapshots.
- Strict Luau analysis covers `src/shared` and `tests`. Rojo builds the full place;
  Selene has no errors or parse errors. The full Python suite is run separately.
- There is still no Roblox viewport, live server or published v55 place here. Waystone
  placement, primitive silhouettes, prompt reach, dialogue layout, echo respawns and
  mythical motion are checked from source and deterministic numbers, not visually
  played.
