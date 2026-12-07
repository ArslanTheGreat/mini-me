# Department 2 — AI Short-Form Videos (Voice-First Engine)

## Goal

Produce 30–60 second original short-form episodes (TikTok, Reels, Shorts) where the voiceover
is the timing spine: script, then audio, then word-level timestamps, then visuals locked to
those timestamps. Every MP4 waits in `renders/pending_approval/` until an operator signs off,
with synthetic-media disclosure enabled.

## Execution Steps

1. **Hook and script.** Instant visual hook in the first 1.5 s, curiosity gap, accelerating
   narrative, concrete payoff. 30–60 s spoken length. Original characters and worlds only.
2. **Audio anchor.** Generate voiceover locally (XTTS/Kokoro) or via an approved TTS provider.
   Keep the raw take; never time-stretch to fit visuals.
3. **Word-level alignment.** Run local Whisper for millisecond word timestamps; store as JSON
   alongside the audio.
4. **Visual synchronization.** Drive kinetic typography, transitions, pans, and motion
   graphics from those timestamps in a Remotion composition. Numbers on screen must match the
   narration exactly.
5. **Mastering.** Royalty-free or original music, ducked at −18 dB under dialog, with risers
   and impacts cut to transient peaks. 100% original or licensed audio only.
6. **QA still check.** Extract one still per scene (FFmpeg), inspect for text overflow,
   unreadable contrast, AI artifacts, and frames that contradict the claim. Fix, then render.
7. **Queue for approval.** Write the MP4 to `renders/pending_approval/` with a sidecar
   manifest: script, sources, model IDs, disclosure flags, target platform.

## Hard Rules

- No third-party IP: no Marvel, Disney, game franchises, celebrity likenesses, or artist
  styles. Original characters only.
- Synthetic-media disclosure must be enabled on every platform upload. Metadata spoofing to
  hide AI origin is prohibited and blocked by Shield.
- No unapproved publishing or paid promotion. Upload is a gated action.
- Claims about revenue or reach from case studies are unverified marketing claims; never
  restate them as results.
- Budget: $20/month API, zero ad credits. Hitting the cap halts the department.
- Keep provenance: every asset in the manifest traces to a source or a generation record.

## Toolbox Links

- `toolbox/styles/` — typography, caption, and colour presets for kinetic text.
- `toolbox/python/` — Whisper alignment, FFmpeg still extraction, audio ducking helpers.
- Remotion compositions for captions, charts, and transitions.
- Local quantized models via ComfyUI for B-roll (no cloud render dependency).

## Done Means

- [ ] Duration 30–60 s; hook lands before 1.5 s.
- [ ] Word timestamps exist for 100% of spoken words and captions match them within 80 ms.
- [ ] Every on-screen number, name, and quote matches the approved script exactly.
- [ ] Music ducks to −18 dB under dialog; no clipping; loudness checked.
- [ ] One inspected still per scene, defects either fixed or listed in the manifest.
- [ ] Disclosure flag set; manifest complete (sources, models, licences).
- [ ] File is in `renders/pending_approval/` with an operator approval request in the journal.
