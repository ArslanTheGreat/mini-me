# Department 3 — Authorized Clipping (Bounty Engine)

## Goal

Earn only from **authorized** clipping campaigns: active creator reward programs that grant
explicit repurposing licences. Scout bounties, find peak moments, cut compliant 9:16 clips,
and route each one to an operator for sign-off before submission.

## Execution Steps

1. **Scout.** Check verified reward platforms (e.g. Whop Content Rewards, contentrewards.com)
   for campaigns with a written repurposing licence and a live payout. Record campaign ID,
   licence text URL, rate, deadline, and required disclosures in the journal.
2. **Qualify.** Reject any campaign without an explicit licence, any paywalled or broadcast
   source, and any clip request that would need unlicensed third-party footage.
3. **Transcribe and detect.** Local Whisper transcript plus FFmpeg audio transient analysis to
   flag peak moments (laughter, punchline, drop, reaction).
4. **Cut.** OpenCV/FFmpeg 9:16 vertical crop with face tracking, burned-in kinetic captions,
   source-attribution card, and campaign-required hashtags/disclosures.
5. **Compliance pass.** Confirm licence scope (platform, duration, territory), required credit,
   and that the clip contains no prohibited excerpt (music, third-party footage, private data).
6. **Sign-off dispatch.** Queue the clip and manifest in `renders/pending_approval/`; submit
   to the campaign only after an operator approval token.

## Hard Rules

- Authorized campaigns only. Zero scraping, ripping, or distribution of movies, TV broadcasts,
  paywalled shows, or unlicensed third-party streams.
- Never fabricate a licence or reuse a licence across campaigns.
- Attribution and disclosure requirements are hard requirements, not defaults.
- No automated account creation, no purchased accounts, no view botting or engagement pods.
- Budget: $10/month API, zero ad credits. Every submission is a gated action.
- Unverified earnings claims from campaign marketing are not evidence of payout.

## Toolbox Links

- `toolbox/python/` — download/segment helpers (licence-gated), Whisper wrapper, crop and
  caption utilities.
- `toolbox/styles/` — caption and attribution-card presets.
- FFmpeg filter graphs for face-tracked vertical crops.

## Done Means

- [ ] Campaign ID and licence URL recorded in the journal before any download.
- [ ] Source footage is within licence scope; attribution card present in-frame.
- [ ] Output is 1080×1920, captions burned in, audio normalized, no letterboxing artifacts.
- [ ] Peak moment clipping is justified by transcript timestamps.
- [ ] Compliance checklist attached; zero prohibited excerpts.
- [ ] Operator approval token recorded before submission; submission reference logged.
