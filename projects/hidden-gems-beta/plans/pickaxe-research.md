# Pickaxe: look, model and swing test (Master, 11 Dec 16:18)

Master's words: "fix the pickaxe research what games have pickaxe and grab it from them either an asset or model it also test the swing of it I dont think it working".

## 1. What the research says about pickaxes in Roblox

- Paid packs exist but we do not buy assets: BuiltByBit "Pickaxe Pack" (30 models) and itch "Pickaxe Pack +10" ($11.99). Shape reference only, not a source.
- Free and usable: Roblox's own "Pickaxe Animation" model on the Creator Store (asset 14052273882, by OneBitBanks, contains scripts). Also the legacy built-in `toolanim = "Slash"` swing, which is Roblox's own animation and needs no upload.
- Open-source mining system worth copying in shape: github.com/DevWithARat/MiningSystem. It does client-side prediction for the hit effect, server-side validation, a 10-stud reach check, a "Pickaxe" tag on the tool, hold-to-mine, and a cooldown taken from the hit sound length.
- Tool rules that matter (Roblox docs):
  - `Tool.Activated` fires on click, tap or gamepad trigger, only in a LocalScript, and only while the tool is equipped. It does not fire if Ctrl is held during the click.
  - `Tool:Activate()` simulates a swing from a script, but the tool must be equipped, and it does not work on NPCs. `Tool.ManualActivationOnly = true` makes `Activate()` the only way to swing, which is exactly what an automated test wants.
  - Common reasons a swing does nothing: the tool never reached the Backpack, no part named exactly `Handle` while `RequiresHandle` is true, the connection lives in a script from an earlier spawn, or the tool is a welded model and not a real `Tool`, so `Activated` never fires at all.
  - Animation must be loaded through `Humanoid.Animator:LoadAnimation`, once, on `Equipped`; a new track per click is wasteful and can fail silently.

Our game also changed the input: Master removed the swing button and wants "an in-hand pickaxe swings on any tap". So the swing cannot rely on the default `Activated` alone - a tap eaten by the camera, the HUD or `ContextActionService` never reaches the tool. That is the most likely reason it feels dead.

## 2. Look: model it ourselves

Three tiers, one silhouette family, low-poly, Made-in-Abyss rustic - worn iron head, dark wrapped haft, one thin band in the tier's metal:
- timber: rough flat iron head, pale ash haft, no band
- dark: heavier head with a short back spike, dark oak haft, thin cold band
- vault: sharp narrow head, near-black haft, thin bronze band

Rules: one `Handle` part (the haft), everything else welded and `CanCollide` off, `Massless`, under 600 triangles, head under 0.9 studs so it reads in hand at the default camera, grip CFrame set so the head points forward and slightly up, no textures, flat colours from the family palette. No pictures of the model posted to the chat.

## 3. Swing: make it work, then prove it

Make it work:
- One client path for input: a single `ContextActionService` binding plus a touch overlay button, so a tap anywhere fires the swing; do not depend on `Activated` alone. Keep `Activated` as a second trigger for desktop.
- A server RemoteEvent guards it: reach under 10 studs, tool tagged `Pickaxe`, cooldown by tier.
- Play the swing on the client through `Animator:LoadAnimation`, loaded once at `Equipped`, priority Action, and tell the server the swing started so other players see it.
- Hit resolves 0.12 s after the swing starts (or at the hit keyframe if we get a custom animation). Damage only if the seam is inside the swing arc, not merely "mouse is over it".

Prove it (automated, headless, in the test rig):
1. `Tool.ManualActivationOnly = true`, then `tool:Activate()` on an equipped pickaxe. Assert `Activated` fires exactly once and the swing track reaches `IsPlaying == true`.
2. A seam 6 studs away loses exactly `shardsPerTier` HP per swing; a seam 14 studs away loses none.
3. Cooldown: two `Activate()` calls inside 0.4 s deal one hit; after the cooldown a second hit lands.
4. Tap path: fire the input binding the way a touch does, check the same seam takes damage, no keyboard involved.
5. The pickaxe in hand is a real `Tool`, has a part named exactly `Handle`, `RequiresHandle` is true, and the tool is a child of the character while equipped.
6. Tier speed: vault breaks a timber seam in fewer swings than timber does.

Every item fails loudly with a line in the log. Nothing is called fixed until all six pass on the rig, and one short picture of the pickaxe in hand goes into `captures/` for the record only.
