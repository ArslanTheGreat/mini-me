# Roblox Game Design Distillation

Status: **researched 2026-12-08.** This is the design dossier for the Hidden Gems v58
"Abyssal Forge" pass. The sources are inspiration and architecture references only. No
asset, character design, card frame, texture or trade dress is copied. Every finding is
mapped to a decision in `projects/hidden-gems`.

## The loop we are building toward

Mine a surface seam -> find a living gem -> sell or forge -> upgrade the pickaxe and dive
gear -> follow the bathymetric ocean down through reef, kelp, twilight, ruins, trench and
vent zones -> return to an air-dome or the volcano forge before oxygen or pressure wins.

The loop has three nested time scales:

| Scale | Target | What the player does |
| --- | --- | --- |
| Moment | 1–4 s | Swing, crack, hit-stop, spark burst, camera punch, readable HP bar. |
| Session | 8–20 min | Clear a depth band, bank marine gems, buy a dive tier or pickaxe tier. |
| Return | Next day | Daily contract, a new depth record, a card or companion upgrade. |

## Pillar 1 — mining, cave and abyss references

1. **Crystal Abyss — Roblox experience page**  
   https://www.roblox.com/games/16792621160/Crystal-Abyss · page updated 23 Aug 2026.  
   Observed: explicit "1 in X" rarity ladder, craftable tools, atmospheric cave biomes,
   leaderboards, cosmetic premium pickaxe.  
   **Takeaway:** show the rarity odds in the HUD and on the seam; keep paid rewards to
   cosmetic silhouettes and trails. Hidden Gems stores the odds in `Mining` and exposes
   them on the vein label.

2. **Go Mining — Roblox experience page**  
   https://www.roblox.com/games/15331638291/Go-Mining · page updated 2 Oct 2026.  
   Observed: 1.5M+ visits, 7,154 favourites, "1 in 3 to billions" rarities, forge and
   limited-time ores.  
   **Takeaway:** rarity should be content, not a hidden multiplier. Add a visible
   `1 in N` readout to the deep-seam HUD; do not add a second currency.

3. **Mining Factory Tycoon — Roblox experience page**  
   https://www.roblox.com/games/12717051222/Mining-Factory-Tycoon-Mine-Offline · page
   updated 12 Sep 2026.  
   Observed: 40.1M+ visits, dig -> forge -> automate -> rebirth, large cave count.  
   **Takeaway:** automation must arrive after manual mastery. The summoned companion is
   a slow assistant, not a replacement for the player's own swing.

4. **"Stuck on low retention | Players leave before playing the tutorial"** — Roblox
   DevForum, 4 Apr 2026.  
   https://devforum.roblox.com/t/stuck-on-low-retention-players-leave-before-playing-the-tutorial/4557364  
   Observed: a mining game's largest funnel drop happens before the first tutorial step;
   a minute-plus loading screen is criticised.  
   **Takeaway:** spawn already holding a pickaxe beside a live seam. The first action is
   the tutorial. No new modal blocks spawn.

5. **"Dev.Log | Abyssal Descent"** — Roblox DevForum, 30 May 2026.  
   https://devforum.roblox.com/t/devlog-abyssal-descent/4659613  
   Observed: dig -> extract -> sell -> upgrade -> deeper; depth lighting, biome changes,
   a pouch limit, and a playtester who was confused by "no hints, no UI".  
   **Takeaway:** pair every depth band with an always-readable oxygen/pressure gauge and a
   one-line objective. The HUD must explain the new survival verb immediately.

## Pillar 2 — YouTube devlogs and gameplay

6. **"I Made a Roblox Game About Cave Crawling Accidents"** — ByteBlox, 16 Feb 2025.  
   https://www.youtube.com/watch?v=T_H3_BweJrs · ~1.47M views.  
   Chapters observed: 0:00 concept, 0:28 crawling, 2:29 panic, 5:56 audio, 9:25 rising
   water, 14:10 collapse.  
   **Takeaway:** traversal and environmental timers create tension without combat. The
   abyss uses oxygen and pressure, not a new enemy on every ledge.

7. **"Make your own infinite mining game (Roblox Dev Tutorial)"** — berezaa, 19 Apr 2020.  
   https://www.youtube.com/watch?v=_wBfwupqmt8 · ~154K views.  
   **Takeaway:** build content from data tables. Every depth band, gem and gear tier is a
   pure `Abyss.luau` record that tests can reproduce.

8. **"I Earned $100,000 MINING ORES in Refinery Caves 2"** — Superdansho, 28 Mar 2026.  
   https://www.youtube.com/watch?v=8o6eSkSlyZU · ~150K views.  
   Chapters observed: 0:00 mining, 1:08 refinery, 3:10 returns, 5:32 valuable ores,
   13:28 dangerous cave, 21:48 refining.  
   **Takeaway:** a second processing step adds depth without another ore type. The
   volcano forge is the visual and economic second step; it is not a separate currency.

9. **"Roblox Mine a Mountain is BROKEN"** — effsin, 22 Aug 2026.  
   https://www.youtube.com/watch?v=nI0TFLLOeJw · ~10.7K views.  
   **Takeaway:** endgame needs sinks and economy integrity. Server owns every grant;
   companion and marine rewards share the same one-claim path as a player swing.

## Pillar 3 — visual reference breakdowns

10. **LACMA, "Pickaxe, circa 2350–2100 B.C."**  
    https://collections.lacma.org/object/5038  
    Observed: cast bronze, sculpted hand grip, animal head, asymmetric curved blade.  
    **Takeaway:** a pickaxe is a ceremonial object. The five tiers get five distinct
    silhouettes, a wrapped grip and a crystal core, not one recoloured head.

11. **Smithsonian Magazine, "Crystal Moonbeams"** (Naica), April 2002.  
    https://www.smithsonianmag.com/science-nature/crystal-moonbeams-61506257  
    **Takeaway:** scale contrast is the spectacle. The vent zone includes a cathedral
    crystal cluster; ordinary seams stay small so the landmark reads.

12. **NOAA Fisheries, "Mariana Trench Marine National Monument", 28 Sep 2026.**  
    https://www.fisheries.noaa.gov/pacific-islands/habitat-conservation/mariana-trench-marine-national-monument  
    **Takeaway:** depth is a sequence of pressure zones with different silhouettes and
    particulate density: reef, kelp, twilight cliff, ruins, vent field. The new ocean
    uses six zones, not one blue fog.

13. **USGS, "Kahoʻolawe" (public domain).**  
    https://www.usgs.gov/media/images/kahoolawe  
    **Takeaway:** a volcano must read as one horizon landmark: broad shield, notched
    caldera, visible lava. `Abyss.VOLCANO` places one 600-stud island in open water with
    a caldera, black-sand shore and lava tubes.

14. **Mori Arts Center, "Cardcaptor Sakura Exhibition", 2018–2019.**  
    https://macg.roppongihills.com/en/exhibitions/1584/index.html  
    Rights: copyrighted exhibition; reference for composition only.  
    **Takeaway:** treat a card as a framed stage: portrait, signature artifact, elemental
    motif, rarity border. Existing `CardDeck` already orbits a 3D avatar; v58 adds a
    summonable world rig, not copied character designs.

## Pillar 4 — open-source architecture

15. **Knit — Sleitnick (MIT, archived 2020).**  
    https://github.com/Sleitnick/Knit  
    **Decision:** use the service/controller boundary, not the archived dependency.
    `AbyssWorld`, `CompanionMiners` and `RegionNPCs` are server modules; `AbyssHUD` is a
    client controller. The existing single `HiddenGemsAction` gateway remains the only
    client mutation surface.

16. **ProfileService — MadStudioRoblox (Apache-2.0).**  
    https://github.com/MadStudioRoblox/ProfileService  
    **Decision:** keep the existing session-safe save policy (`Persistence`) and never
    write a save that failed to read. New fields are cleaned and schema-versioned.

17. **Janitor — howmanysmall (MIT).**  
    https://github.com/howmanysmall/Janitor  
    **Decision:** every new temporary connection is destroyed with its prompt or player
    teardown; no global mock janitor. The new modules keep explicit cleanup tables.

18. **PartCache — Xan the Dragon / Eti the Spirit, DevForum, 1 Mar 2019.**  
    https://devforum.roblox.com/t/partcache-for-all-your-quick-part-creation-needs/246641  
    **Decision:** cap companion VFX and NPC speech bubbles; reuse one bubble per NPC. No
    per-frame Instance churn.

19. **ByteNet — ffrostfall (MIT).**  
    https://github.com/ffrostfall/ByteNet  
    **Decision:** use attributes for low-frequency HUD state and one validated remote for
    actions. Do not add a second remote for cosmetic toggles.

20. **IKControl — Roblox Creator Hub.**  
    https://create.roblox.com/docs/reference/engine/classes/IKControl  
    **Decision:** extend the existing `CharacterIK` to NPCs and the summoned companion;
    keep targets distance-clamped so a cave target cannot spin the torso.

21. **Raycast Suspension Wheel Module — LeehamsonThe3rd, DevForum, 1 Feb 2023.**  
    https://devforum.roblox.com/t/raycast-suspension-wheel-module-an-alternative-to-standard-physics-based-wheels/2170837  
    **Decision:** the existing server spring/hinge vehicles stay; the new submersible
    uses a ballast depth spring, not a second wheel controller.

## Pillar 5 — monetisation and UX

22. **Roblox Creator Hub, "Monetization foundations".**  
    https://create.roblox.com/docs/production/game-design/monetization-foundations  
    **Decision:** cosmetics only. No purchased stat multiplier. Deep gear is earned with
    gems, not Robux.

23. **Roblox Creator Hub, "Creator Rewards".**  
    https://create.roblox.com/docs/creator-rewards  
    **Decision:** design an 8–12 minute "deep dive" session with a clean stopping point at
    an air-dome. The first rare should appear inside 90 seconds of the first seam.

24. **Roblox Creator Hub, "UI and UX design".**  
    https://create.roblox.com/docs/production/game-design/ui-ux-design  
    **Decision:** one HUD spine: gems, bag/capacity, depth, pressure, oxygen. Contextual
    prompts only. Test on a 360 px-wide phone; the radial selector moves to the lower
    right and the minimap can collapse.

## Product decisions locked by this dossier

- One continuous ocean with six depth zones and a single pressure/oxygen rule set.
- One volcano island with an active caldera, lava tubes, forge and Ignis seams.
- Five pickaxe tiers with five original meshes and one shared grip contract.
- Companion mining is slow, server-validated, and capped below the player's own output.
- NPC speech is a randomized line pool with a voice-styled cue and a subtitle bubble;
  no claim of synthesised human speech is made.
- Build, test and journal locally. Publishing and upstream pushes remain operator-gated.

## What the research does not prove

- Public Roblox pages show visits/favourites, not cohort retention. Source 4 is one
  developer's self-report for a different game.
- YouTube view counts and timestamps are point-in-time and approximate.
- Reference images have different rights; they were studied, not copied.
- No claim here is a substitute for a live playtest.

## Pass 1 addendum (2026-12-10): reveal, HUD and world read

Sources read in full this pass: the Snipe For Animals AllThingsHow luck-roll guide and the
CaveCasualties wiki (both cited in `research/visual-inspiration-log.md` as R-022 and R-023).
Both describe the same two presentation rules:

1. **The climb is the content.** Three dice spin, a `Luck x1` counter climbs, and only then
   does a result card show `[1 in 60]`. The number that moves is the hook.
2. **A public ladder makes one pull a step.** Eleven rarities plus a 162-entry index mean a
   player always knows what the next rung is, and a silhouette stands in for an unhatched
   mystery.

Applied to Hidden Gems in pass 1: a five-rung ladder in the reveal, a climbing multiplier
and odds readout, a silhouette beat before the resolve, and four tiles in the HUD that name
exactly what the loop adds (multiplier, luck, gems with rate, collection).

Not copied: no Snipe art, layout, numbers, names, dice skin, banner or badge is reused. The
dice were already in Hidden Gems' own reveal from an earlier pass.
