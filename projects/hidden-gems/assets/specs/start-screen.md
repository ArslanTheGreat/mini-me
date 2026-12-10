# Hidden Gems — start page spec (v59.2)

Status: **seen in a Studio desktop viewport on 2026-12-09: the loading page, the ready PLAY
and the Play handoff. The open Studio place is saved with the 10,171-part Edit preview
(10,174 at the preview save). The
earlier hero-camera stills are superseded. It has **not** been seen on a physical phone.** Runtime owner: `src/client/StartScreen.luau`.
Geometry: `src/shared/StartScreenLayout.luau`. Copy and counters:
`src/shared/StartScreenData.luau`. Research:
[`docs/start-screen-research.md`](../../../../docs/start-screen-research.md).

This is a UI Hero / Turnaround / Exploded sheet, not a mesh sheet. It keeps the same
seven-point contract as the world assets: the Hero view is absolute ground truth, and every
other view or number must agree with it.

## Hero view

One frame at 1920 × 1080. The page is an **opaque, authored poster**, not a live-world
backdrop: a bright indigo-to-cyan sky over a gold horizon, a cyan sea, eight starburst rays,
a large faceted teal-and-gold gem with a white/cyan core, a warm halo and floating shards.
**HIDDEN** is white, **GEMS** is gold, both in ten individually popped letters. The frontier
copy sits on a dark glass ribbon so it stays white over the gem. A dark research card carries
the live field-note count and one rotating research prompt.

At 74% height, where the button will appear, a loading row shows a gold kicker, a 10 px
readiness bar and a status line. The gold **PLAY** button is hidden and inactive while the
page waits. It appears only when `game:IsLoaded()`, the server's `workspace.WorldReady`
flag and the player's character are all present. Then the loader hides, **HARBOR READY** holds briefly, and PLAY pops in with a Back-Out scale, a warm
glow and the pulse. The live
world is **never** visible behind the page. The top shade is a short 18% band; the middle of
the poster stays bright.

The Hero view is the first tap: a player can read the promise and enter the world without a
tutorial, a second screen or a menu. The loading gate is part of this frame: no action is
offered until the world can receive the player. If a smaller layout, a tween, a timeout or a
copy variant disagrees with this framing, the Hero view wins.

## Turnaround view

| View | What must read |
| --- | --- |
| Phone portrait, 390 × 844 | Title at 25% height; research card at 57%; loader then PLAY at 80%; hint below the button; all inside the safe area and away from the bottom thumbstick / jump corners. |
| Phone landscape, 844 × 390 | Compact layout: title 18%, card 55% with 150 px height, loader/PLAY at 82%, hint 92%, footer 98%; no overlap, proved by `StartScreenLayout.spec.luau`. |
| Tablet / desktop, 1920 × 1080 | Centred card up to 900 px on a 1920+ wide desktop (760 px from 1280–1799), button slot up to 540 × 72 px (440 px below 1800), title scale capped at 1.15 on a tall desktop and 1.0 on a 720 px-high frame. Bands cascade so they cannot collide. |
| Gamepad / keyboard | PLAY is not selectable until ready. At reveal it becomes selectable, `GuiService.SelectedObject` is set on gamepad, and Return/Space also activate it. `Activated` handles touch and mouse. |
| Reduced motion | No shimmer, no title cycle tween, no burst, no floating shards, no button pulse and no positional tween. The bar snaps, the loader disappears, PLAY appears at scale 1 and the title rests at its final state. |

## Exploded structural view

| Layer | Instances | Rule |
| --- | --- | --- |
| Backdrop | `HeroBackdrop` + vertical `UIGradient` | Opaque full-screen frame; covers the topbar inset with `IgnoreGuiInset = true`; indigo `#1E2A78` → blue `#248CBE` → cyan `#46E1E1` → gold `#FFCE70`; the frame base is white so the gradient is not darkened; no texture and no live camera. |
| Camera | Client `Camera` set to `Scriptable` | Parks at `(0, 11, 208)` looking at `(0, 3, 430)` behind the opaque page and re-asserts that shot each frame so the default camera cannot take it back. Play or destroy sets `Custom`, which re-binds to the player; a respawn re-parks; a cutscene keeps its own camera. |
| Shade | `TopShade` + `BottomShade` + transparency gradients | The top shade is a short 18% band and the bottom is 30%; the middle of the authored poster stays vibrant. |
| Atmosphere | `Atmosphere` Frame: horizon, sea, halo, 8 rays, gem, core, 6 facets, 7 shards | Decoration only; `ZIndex` 1–2, never intercepts input. The gem and rays are the only strong light. |
| Content | `HeroContent` Frame | Sharp from the first frame; no CanvasGroup rasterisation. The title letters pop individually. |
| Masthead | Kicker, two title rows, 10 letter labels, subtitle | Each letter has its own `UIScale`, rotation and delayed Back-Out pop. |
| Research card | 280–900 × 150 px panel (620 compact), 6 labels, progress bar | Shows the real 28 notes / 21 gems / 6 bands counters and the live `CodexFound` / `CodexAll` progress. Type is 14 px title, 13 px stats and 16 px note. |
| Loading row | `Loading` Frame, title, 10 px track, fill, shimmer, status | Occupies the exact PLAY slot so the page does not jump. The fill is a readiness meter, not a fake asset percentage; it stops at 90% until the world is ready. Title 14 px, status 12 px. |
| Call to action | Glow frame + hidden `TextButton` + stroke | Minimum hit box 238 × 64 px; up to 540 × 72 px on a 1920+ desktop, 440 px below, 360 px compact. Hidden and inactive until ready; one visible action only. |
| Input shield | 1 transparent `TextButton` named `ClickShield` | Sinks clicks aimed at the world behind the page; no label, no action. |
| Footer | Loading hint + field-division line | No links, no technical version, no second action. |

## Seven-point numerical contract

1. **Overview** — one `ScreenGui` named `HiddenGemsStart`, `ResetOnSpawn = false`,
   `IgnoreGuiInset = true`, `DisplayOrder = 50`. Root fills the screen, including the strip
   behind the Roblox top bar. The content column is centred: title 25% from the top in the
   normal layout (18% compact), research card 56% (55% compact), loader/PLAY 74% (82%
   compact), hint 86% (92% compact), footer 95% (98% compact). The page is opaque for the
   whole load.
2. **Proportions** — title type 88 px / 66 px, kicker 13 px, subtitle 22 px (16 px on
   narrow or compact frames), research title 14 px, stats 13 px, note 16 px, progress 10 px,
   hint 12 px, button 28 px, loader title 14 px, loader status 12 px, footer 10 px. Card width
   is 86% of the viewport, clamped to 280–900 px on a 1920+ desktop, 280–760 px below that and
   280–620 px compact, and always 150 px high. Button width is 72% of the viewport, clamped to
   238–540 px on a 1920+ desktop, 238–440 px below that and 238–360 px compact, and 72 px high
   in the normal layout or 56 px in compact. The loader owns that same slot. No reading text is
   smaller than 10 px at design size; the note is 16 px.
3. **Parts** — 1 ScreenGui, 3 Frames (`Atmosphere`, `HeroContent`, `Loading`), 1
   backdrop, 2 shade bands, 1 horizon, 1 halo, 1 gem + 1 core + 6 facets, 8 rays, 1 sea,
   7 ambient shards, 1 kicker, 10 title letters, 1 subtitle, 1 card, 1 accent, 6 card labels
   (title, tag, stats, note kicker, note, progress), 1 progress bar + fill, 1 loader title,
   1 loader track, 1 loader fill, 1 loader shimmer, 1 loader status, 1 button glow, 1 hidden
   `TextButton`, 1 stroke, 1 transparent click shield, 1 hint, 1 footer. Burst shards are
   temporary and destroyed after 1 second.
4. **Palette and material** — sky indigo `#1E2A78`, blue `#248CBE`, cyan `#46E1E1`,
   horizon gold `#FFCE70`, sea cyan `#46E1E1`, deep panel `#0C1822`, ink `#050A10`, gold
   `#FFD46A`, amber `#FF9E3A`, cyan `#57E2EC`, white `#F0F6F8`, muted `#9AB1BC`. Flat UI only; no material, texture or
   image asset is required.
5. **Glow and particles** — the gem core and eight rays are the only large light; the halo
   sits at low contrast behind them, ambient shards at 0.38–0.48, and the button glow pulses
   between 0.80 and 0.46 after reveal. The loading bar uses the game's cyan-to-gold signal.
   All glow is local UI; no light, particle emitter or reward-bearing instance is created.
6. **Articulation** — the loading fill eases over 0.2 s per step; the loading kicker changes
   every 0.8 s; the shimmer crosses the track over 1.15 s linear; the loader hides at reveal;
   PLAY pops for 0.42 s Back-Out and then pulses for 1.8 s. Letter scales 0.35 → 1, rotation
   ±9° → 0° over 0.46 s with a 0.12 s + 0.035 s/letter stagger. The burst runs 0.85 s
   Quart-Out; ambient shards drift for 3.2–5 s and reverse. Research copy swaps every 5 s.
   Reduced motion snaps the fill, hides the shimmer, hides the loader, puts PLAY at its
   end state and sets the letters to their settled state.
7. **Conflict resolution** — the Hero view is absolute ground truth. A layout, tween or copy
   change that hides the loading gate, reveals PLAY before readiness, shows the live world
   through the page, overlaps the research card, puts the only action in a reserved mobile
   corner, gives the client gameplay authority, or promises a different frontier loses. The
   page waits for `game:IsLoaded()`, `workspace.WorldReady` and the character; it times out
   after 40 s with a warning rather than trapping the player. The server sets the flag after
   the world build, before the vehicle and wildlife loops start. It reads `CodexFound` /
   `CodexAll`; it never writes an attribute, fires a remote or creates a reward.

## Research contract

The research card is part of the core loop promise, not a slogan:

- It shows the **real** counts from `Discoveries.count()`, `AssetForge.coverage().gems` and
  `#Abyss.zones()`, so the numbers cannot drift from the game.
- It shows live `CodexFound / CodexAll`, so a returning player sees progress before PLAY.
- Its four prompts name the Field Guide, the six marine bands, the card/Muse bond and the
  server-tracked mythical meetings. It never replaces the guide, grants a reward or marks a
  location.
- Copy rules: sentence case for body, short lines, no coordinates, no fake urgency, no
  unverified claim about drop rates or playtime.

## Acceptance checks

- `StartScreenLayout.spec.luau` proves six viewports, including **844 × 390** and **600 × 600**,
  have no overlapping bands and keep the button/loader slot at 44 px or more.
- `StartScreen.spec.luau` proves the counters and prompts resolve.
- `test_hidden_gems_start_screen.py` proves the client wiring, the single Play action, the
  reduced-motion branch, the no-authority rule, the hero camera park/restore, the loading
  gate and the server `WorldReady` flag.
- `python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test` passes.
- The page and the handoff were seen in one Studio desktop viewport on 2026-12-09. The
  loading page, the ready PLAY and the after-Play HUD are in
  `captures/splash/01-loading-1.jpg`, `03-ready-1.jpg` and `04-after-play-1.jpg`; the Play
  button was clicked at `x=1277 y=803`; the client read `WorldReady=true` at the reveal. The
  Edit preview is in `captures/preview-fixed/03-saved-place-1.jpg` and
  `02-hub-1.jpg`; the open place has a 10,171-part `StaticMap` (10,174 at the preview save),
  saved as Studio version 153. The first 1:1 crop showed the CanvasGroups softening the
  title and card; the content, gem and loader are now plain frames and the ready frame at
  `captures/splash/03-ready-1.jpg` is sharp. The card type is 14/13/16, the subtitle 22 and
  the loader 14/12. The earlier hero-camera stills are superseded.
- The live place is still version 125; the new page and preview are in the source and the open
  Studio place. The zip ships no stale `.rbxlx`; a fresh Rojo build still needs
  `start_capture.py --preview` once.
- It has **not** been seen on a physical phone, a tablet or a console; the reduced-motion
  branch is still unrendered.
