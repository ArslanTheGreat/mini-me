# Start screen research — Hidden Gems (December 2026)

Status: **design research, not a playtest.** Retrieved 2026-12-09; one Studio desktop check
follows the findings. **Second pass, 2026-12-09:** the start page is now an opaque poster
with a loading gate; sources 14–20 cover that pattern. The new page, the ready PLAY and the
Play handoff were seen in one Studio desktop viewport; the Edit preview was rebuilt and
saved, and the page was sharpened after the first 1:1 crop showed CanvasGroup softening. The
TikTok frame review and the YouTube thumbnail limits are in the video index. This dossier is the
evidence behind [`assets/specs/start-screen.md`](../projects/hidden-gems/assets/specs/start-screen.md)
and the first screen in [`StartScreen.luau`](../projects/hidden-gems/src/client/StartScreen.luau).

The question was narrow: what should the first ten seconds do for a Roblox player who may
leave in one tap? The answer is not a longer intro. It is a fast, legible promise of the
loop, one obvious action, and proof that the world remembers the player.

## Sources

| # | Source | What it says | How it is used |
| --- | --- | --- | --- |
| 1 | [Roblox — Onboarding](https://create.roblox.com/docs/production/game-design/onboarding) | Successful onboarding teaches the essentials, gets to the fun quickly and leaves players wanting more. New players decide within minutes. | One sentence of fantasy, one research promise, one PLAY action. No tutorial wall. |
| 2 | [Roblox — Engagement](https://create.roblox.com/docs/production/analytics/engagement) | Ensure players have fun in the first five minutes; avoid long tutorials; make learning contextual and action-based. | The screen hands control to the world immediately; the first vein hint is contextual and appears after PLAY. |
| 3 | [Roblox — Retention](https://create.roblox.com/docs/production/analytics/retention) | A complex or time-consuming FTUE hurts retention; aim for fun in five minutes or less, and preview progress. | The research card previews the 28-note guide, 21 gems and six bands, plus the player's own live counter. |
| 4 | [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) | Use hierarchy, larger/bolder titles, contrast and feedback for hover, pressed and released states. Motion draws attention but must be used in moderation. | HIDDEN GEMS dominates; PLAY has hover, press, release, glow and sound; shards are low-contrast decoration. |
| 5 | [Roblox — Adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design) | Support multiple inputs, responsive layouts, dynamic sizing and legibility on the smallest expected screen. | Scale-capped title, clamped card and button, compact layout under 600 px height, keyboard, gamepad and touch. |
| 6 | [Roblox — Position and size](https://create.roblox.com/docs/ui/position-and-size) | Mobile controls reserve the bottom-left and bottom-right corners; frequent buttons must stay in comfortable thumb zones. | PLAY is centred at 74–80% height, never in a bottom corner. The HUD waits behind the screen. |
| 7 | [Roblox — Accessibility](https://create.roblox.com/docs/production/publishing/accessibility) | `GuiService.ReducedMotionEnabled` maps the Reduce Motion setting; tweens should snap or fade instead of moving. Text needs size and contrast. | Reduced motion removes the burst, ambient drift, pulse and positional tweens; content fades and the title rests at its final state. |
| 8 | [Roblox — Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails) | Personalised thumbnails produced an average +8.5% qualified play-through rate in testing. Theme and colour help players decide. A dark theme is explicitly shown as a valid expression. | The screen uses the game's existing dark-glass/gold identity rather than a generic bright template. The numbers are discovery evidence, not a prediction for this screen. |
| 9 | [Roblox — Home update, 29 July 2026](https://devforum.roblox.com/t/how-we-are-improving-home-this-year/4502571) | Games with gameplay video saw up to +39% playtime from Recommended For You in May–July 2026 tests. | Confirms that a truthful preview of the real loop matters more than a cinematic promise. The start screen must show the actual Field Guide promise. |
| 10 | [Simplified — Roblox UI design](https://simplified.media/guides/roblox-ui-design) | Recommends a 44 × 44 px minimum touch target, visible hover/pressed states and `Activated` for touch. | PLAY is 238–440 px wide and 56–72 px high. The screen uses `Activated`, not a mouse-only click. |
| 11 | [RoCode — Roblox main menu](https://www.rocode.app/guides/roblox-main-menu) | A finished main menu is a ScreenGui over a camera shot with a Play button; the backdrop should cover the top bar strip. | Earlier pass only: the live spawn camera was the backdrop. This loading page retires it; the world loads behind an opaque page (sources 14–20). |
| 12 | [Gamesmith — UI/UX style reference](https://raw.githubusercontent.com/ishsharm0/roblox-gamesmith/main/references/ui-ux-style.md) | The 2026-11-16 title recipe: the live world is the background, shaded only at the top and bottom; a logo lockup, one line of promise, one big primary button, a small secondary and a settings icon. Nothing else. | The loading page keeps the one-button/shade discipline but not the live backdrop. It is a loading gate, not a menu; it has no settings icon because it has no settings. |
| 13 | [Picoo — Roblox main menu](https://picoo.io/how-to-make/roblox-menu-ui) | A full-screen backdrop, a large title and centered Play; `IgnoreGuiInset = true` fills the strip behind Roblox's top bar. | The full-bleed poster covers the top bar strip. |
| 14 | [Roblox — Loading screens](https://create.roblox.com/docs/players/loading-screens) | A custom loading screen is a `ScreenGui` shown from `ReplicatedFirst`, often after `RemoveDefaultLoadingScreen()`; it is the engine's pre-join screen. | Defines the boundary: the Hidden Gems page is a StarterPlayerScripts splash after the client starts, not a ReplicatedFirst pre-join loader. A true pre-join loader would be a larger separate change. |
| 15 | [Roblox — Improve performance](https://create.roblox.com/docs/performance-optimization/improve) | Keep `ReplicatedFirst` lean; preload only necessary assets; avoid heavy work in loading scripts. | The page is UI primitives only, with no image download and no `PreloadAsync` sweep; the bar reports the server build, not an asset preload. |
| 16 | [DevForum — a loading screen that is actually optimized](https://devforum.roblox.com/t/how-to-make-a-loading-screen-that-is-actually-optimized/3870086) (2025-08-09) | Batching, `RemoveDefaultLoadingScreen`, `game.Loaded:Wait()` and a lightweight loading UI; avoid looping every descendant. | The page does not loop the DataModel or fake a wait; it checks the world flag and the character. |
| 17 | [DevForum — how do I make an actual loading screen?](https://devforum.roblox.com/t/how-do-make-an-actual-loading-screen/3907613) (2025-08-29) | A real loader waits for client init flags and server readiness; `game.Loaded`/`ContentProvider` alone do not prove the game is ready. | The `WorldReady` server flag is the readiness signal; the page also needs `IsLoaded` and a character. |
| 18 | [DevForum — proper loading screen with streaming](https://devforum.roblox.com/t/how-to-create-a-proper-loading-screen-when-streaming-is-enabled/3790543) (2025-06-29) | In StarterPlayerScripts, `game:IsLoaded()` can return true before the game is actually loaded; server flags and streaming settings matter. | The page never trusts `IsLoaded` alone; it waits for `WorldReady` and times out instead of trapping the player. It does not force a streaming radius change. |
| 19 | [DevForum — `game.Loaded` vs assets](https://devforum.roblox.com/t/does-gameloaded-fire-when-all-instances-have-loaded-or-all-assets-have-loaded/3511511) (2025-02-27) | `game.Loaded` covers the initial instances, not every texture, mesh or sound; asset readiness is a different question. | The page promises a built world and a character, not every asset; no asset-level loading claim is made. |
| 20 | [DevForum — stop using useless loading screens](https://devforum.roblox.com/t/psa-stop-using-unnecessary-and-useless-loading-screens-unless-needed/4035738) (2025-10-31) | A loading screen that adds an arbitrary wait, or loops all descendants, makes the game worse. | The gate opens as soon as the minimum display time is over and the world is ready; the 2.4 s floor is for the authored page, not a fake asset percentage. |

The 44 px baseline is a cross-platform accessibility baseline, not a Roblox-only number. The
official UI and adaptive docs require legibility and input fluidity but do not pin one minimum
in those pages, so the implementation takes the stricter common value.

### Video index (frames and thumbnails reviewed)

The tool is `yt-dlp` **2026.12.06** from GitHub (`.tools/bin/yt-dlp`); frame extraction uses
`imageio-ffmpeg` **9.0.2**. Three public TikTok videos downloaded and their frames were
reviewed. The four YouTube references and the Short could not be downloaded: YouTube returns
"Sign in to confirm you're not a bot" to this VM. The full browser was also tried on
2026-12-09; every page showed the same sign-in wall and the Short said "Video unavailable", so
the five `youtube-*-browser.jpg` screenshots are wall evidence, not frames. Their public
thumbnails were reviewed, so those entries are thumbnail-only, not full-video evidence.

- [OrganicDev — loading screens](https://www.tiktok.com/@organicdev/video/7510445265619307781)
  — `docs/video-research/tiktok-organicdev-loading.jpg`: a full-screen black `Loading...`
  GUI with a green progress bar; the tutorial shows a black full-screen background frame and
  a separate `LoadingText` (Bangers). The simplest credible pattern: full-screen, one label,
  one bar, no image.
- [REDLiNE — main-menu animation](https://www.tiktok.com/@redline_interactive/video/7523715608869948694)
  — `docs/video-research/tiktok-redline-mainmenu.jpg`: a night city/plaza fly-through under
  a `MAIN MENU ANIMATION` label. The menu motion is a camera move over the live 3D world,
  not a raster image.
- [Dakreekcraft — starting screen update](https://www.tiktok.com/@dakreekcraft/video/7559311423634033950)
  — `docs/video-research/tiktok-dakreekcraft-starting-screen.jpg`: the official Roblox start
  screen is a near-black screen with the white Roblox logo and a short "Roblox is now loading"
  message; the 2015 comparison is a simple white `Starting ROBLOX...` card with a nearly
  full bar.
- [Main-menu reference 1](https://www.youtube.com/watch?v=Nh8iOTILF-Y) and
  [2](https://www.youtube.com/watch?v=Mo-395ETZgU) — thumbnails only: a simple room menu with
  Title/Play, a bright pirate-island menu with Play/Settings/Credits, and a sports-car layout
  with Play/Settings/Quit. The common pattern is one bright backdrop, one title, one primary
  Play.
- [Start-screen reference](https://www.youtube.com/watch?v=uO5O64n2sMw) — thumbnail only: a
  dynamic main menu with Play/Settings/Quit over a bright car/island backplate.
- [Loading-screen reference](https://www.youtube.com/watch?v=HGcurHEqX9o) — thumbnail only:
  a `GAME NAME` loader with a 0% bar and a `Skip Loading` button.
- [YouTube Short — fade effect](https://www.youtube.com/shorts/IYjBVWRv_Z0) — thumbnail and
  description only; the description warns that CanvasGroups cost memory and should be used
  sparingly. That is the same rasterisation that softened the Hidden Gems page; the page now
  uses plain frames.

The YouTube titles and descriptions were read from the public page; the full browser showed
the same sign-in wall, so no YouTube frame claims are made. The TikTok frames are local files
in `docs/video-research/`. Do not describe the YouTube entries as watched. A future pass with
a signed-in cookie or a signed-in browser can download the full videos.

## Findings

1. **The first screen must not become the tutorial.** The official guidance repeats the same
   three ideas: teach only what is needed, reach fun quickly, and avoid a long tutorial. A
   start screen with a Play button is a doorway, not a lesson. The teaching stays contextual:
   the first-vein toast appears after PLAY, when the player is in the world.
2. **Research is the differentiator, so it belongs in the first promise.** The game already
   has a 28-note Field Guide, 21 gem signatures, six marine bands, cards and Muse bonds. The
   start screen names and counts them instead of hiding them behind a menu. This makes the
   research loop visible before the first swing and gives a returning player a reason to press
   PLAY: their own field-note progress is already on the card.
3. **One action beats a menu.** The screen has exactly one button. There is no settings,
   credits, shop or second "continue" path competing with PLAY. This matches the hierarchy
   guidance and keeps the first decision at one tap.
4. **Dark glass and gold are the game's own language.** The HUD, cards and abyss UI already
   use deep navy, cyan and gold. The start screen reuses that palette. The thumbnail research
   supports a coherent, relevant theme; it does not say every game should be dark.
5. **Motion should sell the pop, then get out of the way.** Letters pop with a Back-Out
   stagger, a small shard burst frames the title, and the button has a slow glow. The research
   card and Play button do not move after entrance. Motion that delays the action is a cost,
   not a feature.
6. **Reduced motion is a first-class branch, not a cleanup.** Roblox exposes
   `GuiService.ReducedMotionEnabled`; the docs recommend time 0 or a fade. The screen checks
   the property at creation and listens for changes. It cancels ambient tweens, settles the
   letters, removes the burst and pulse, and keeps the UI static. No gameplay state changes.
7. **Safe areas and touch targets are design constraints.** PLAY sits in the centre-lower third,
   not the reserved corners, and the card is clamped so it does not touch the edges. The
   screen sets `IgnoreGuiInset = true`, so the backdrop covers the strip behind the Roblox top
   bar; the layout keeps every readable band inside the viewport below it.

## Research as a core loop

The existing loop is: **enter a band → observe a landmark, creature or seam → record a field
note → earn a first-find reward → open a card / deepen a Muse bond → go deeper.** The start
screen makes that loop explicit in three ways:

- It counts the authored research: **28 field notes, 21 gems, six marine bands**, generated
  from the same pure modules the runtime uses.
- It shows the live **FIELD NOTES n / 28** progress from the server-owned `CodexFound` and
  `CodexAll` attributes, so the player's own research is visible before the world loads in
  front of them.
- It rotates four **research prompts** that point at the Field Guide, the six marine bands,
  the card/Muse bond and the server-tracked mythical meetings. They invite observation; they
  do not grant rewards or reveal coordinates.

The screen does not invent a new research currency, a quest marker or a second progression
system. The core loop already owns those rewards. The screen only makes the loop legible.

## Studio check — 2026-12-09

The capture bridge was live with the place open in Studio. The first Play run produced two
stills of the world and HUD with **no** start screen. The title existed but every intro tween
had been built and never played: `StartScreen.create` inserted tweens into `allTweens` without
calling `tween:Play()`, so the backdrop stayed at transparency 1 and the content stayed
invisible. The `pcall` fallback was **not** the cause: the broken run still read the Play
button at `x=1174 y=752`, and the fallback destroys the screen before a button could exist.
The fallback was not forced in that session; it simply did not run. There is no player-data
wait in front of the screen either: it reads `CodexFound`/`CodexAll` with defaults and updates
on the attribute signal, so a slow server cannot block it.

After `track()` called `tween:Play()`, the same capture produced the screen in
`captures/start-screen-fixed/01-start-screen-1.jpg` and `02-start-screen-settled-1.jpg`. The
Play button rectangle was `x=1277 y=818 w=360 h=72`; a real `moveTo` + `mouseButtonClick`
turned the screen off (`start=false hud=true hud_enabled=true`) and the HUD appears in
`03-after-play-1.jpg` and `04-hud-1.jpg`. A 9.13 s clip is in
`captures/start-clip2/clip-1.mp4`: it records 2.5 s of the title, then clicks Play, then the
handoff and HUD.

The first stills also showed the design cost: the opaque backdrop hid the world and left a
bright strip above the screen, and the hero read small on a 1920 px frame. Sources 11–13
drove the pass: the world is now the background under a 0.42 tint, two shade bands protect the
copy, `IgnoreGuiInset` covers the top bar, and the desktop card and PLAY grew to 760 px and
440 px. The post-design run is in `captures/start-screen-final3/`; its outer shade bands are
fully opaque at the edge, so they cover the other HUD pills while the middle of the world
still shows. **This live-world page is superseded by the loading-page pass below.**

## Loading-page pass — 2026-12-09

The user's report was that the first page read as a blurry picture over the world. That is the
predictable result of a live-world backdrop: the camera is in the world, the world is still
streaming, and the tinted screenshot changes under the text. The fix is a different page, not
a sharper tint.

- **Opaque by design.** The page is an authored poster: indigo-to-teal sky, gold horizon,
  cyan sea, eight rays, a faceted gem and a halo. No world pixels show through. The earlier
  live-world stills are no longer the design.
- **A real readiness gate.** `game:IsLoaded()` alone is not proof (source 18); a
  StarterPlayerScripts client can run before the world is whole. The server sets
  `workspace.WorldReady` right after `build_world` succeeds, before the store, player and
  vehicle/wildlife loops start (source 17). The page waits for that flag and a character, with
  a 2.4 s minimum and a 40 s timeout.
- **No fake progress.** The bar is a readiness meter, not an asset-byte counter. It starts at
  6%, eases to 90% while the build runs, and completes when the world is ready. There is no
  `ContentProvider` sweep and no claim that every texture or mesh is loaded (source 19).
- **The boundary.** The official custom loading screen is a ReplicatedFirst screen (source
  14); this page is a post-join splash in the game's StarterPlayerScripts. It covers the
  period after the client starts, not the engine's pre-join screen. A ReplicatedFirst loader
  would be a separate change; it is not pretended here.
- **Motion and input.** A shimmer crosses the bar; the kicker cycles; PLAY stays hidden and
  inactive until ready, then the loader hides and PLAY pops for 0.42 s. Reduced motion hides
  the shimmer, snaps the bar and shows PLAY at its end state (source 7). The button is the
  only action (sources 4 and 20).
- **Camera.** The harbor camera is still parked behind the page and restores `Custom` on Play.
  The page hides it, so the world cannot show through while the camera waits.
- **What the page is not.** It is not a second menu, not a settings screen, and not a fake
  five-second wait. The 2.4 s floor is the minimum display time for the authored page; the 40 s
  timeout is a fail-safe, not a target.
- **The dark-sky fix.** The first capture showed a nearly black sky even though the gradient
  was bright: the gradient-bearing frames still had a near-black `BackgroundColor3`, which
darkened the gradient. The backdrop, sea, halo, rays, card, button and bars now have a white
base frame; the sky, sea and gem read at full strength in the final capture.
- **The preview fix.** The Edit preview was a flat 84-part test slab because the runtime world
  is built only in Play. The preview flow now builds the world in Edit, checks the part count,
  renames `HiddenGemsWorld` to `StaticMap` and saves. The open place has 10,171 static parts (10,174 at the preview save)
  and no live build; the fix is in `captures/preview-fixed/`. A fresh Rojo copy still has the
  old StaticMap until the same flow runs once.

The new page and handoff were captured on 2026-12-09 in
`captures/splash/01-loading-1.jpg`, `03-ready-1.jpg` and `04-after-play-1.jpg`. The first 1:1
crops showed the CanvasGroups softening the title and card; the content, gem and loader are
now plain Frames, the card type is 14/13/16, the subtitle 22 and the loader 14/12. The ready
frame is sharp. The client read `WorldReady=true` at the reveal and the Play click went
through. The open place is saved as Studio version 153; the live place is still version 125;
the capture and preview are in the open Studio place and the build, not live. The earlier
screenshots in `captures/hero-camera/` show the superseded live-world page.

## What this research does not prove

- The opaque page, the ready PLAY and the handoff were seen in one Studio desktop viewport
  (1920 × 875) on 2026-12-09, including a real Play click. The page is now sharp. The Edit
  preview was seen and saved in the same session. The YouTube videos and the Short could not
  be downloaded: YouTube requires a signed-in session from this VM. The full browser showed
  the same sign-in wall on 2026-12-09, so the five `youtube-*-browser.jpg` files are wall
  evidence; their thumbnails were reviewed. The TikTok videos were downloaded and watched as
  frames. No audio was heard and no YouTube frame claim is made. No physical phone, tablet or
  console has rendered it, and the reduced-motion branch is still statically checked only.
- The page is not a ReplicatedFirst pre-join loader; the engine's default join screen still
  precedes it. Whether a future pre-join screen is worth the extra code is untested.
- The 2.4 s minimum and 40 s timeout are design constraints, not measured on a live server.
- No A/B test has run. The +8.5% and +39% figures belong to Roblox's thumbnail and video
  tests, not to this start screen. They are context for "show the real loop", not a forecast.
- The 5-minute guidance is a design target, not a measurement of this game.
- The start screen cannot fix a slow first vein or a confusing HUD. Those are live-play
  questions for the first Studio session.

## Measurement plan (when a live test exists)

| Question | Signal | Target / use |
| --- | --- | --- |
| Does the screen cost players? | Time from `HiddenGemsStart` shown to `Activated` | Median under 10 s; investigate a long tail. |
| Do players understand the promise? | First-vein interaction within 5 minutes | Compare with and without the research card copy. |
| Does research read as core? | Field Guide opens and first note found in session 1 | If low, the card copy is not landing. |
| Does the screen retain? | D1 and qualified play-through rate | Compare cohorts, not a single week. |
| Does reduced motion work? | Manual check with Reduce Motion on | No burst, no drift, no pulse, instant content. |

No analytics code was added for this pass. A start screen that silently ships an untested
tracking call would be a larger change than the request.
