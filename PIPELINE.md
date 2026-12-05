# Gemini Sandbox Pipeline Runbook — Cartoon Reels Edition

This repository (`dweber33/gemini-bailey-adventure-comic`) is an **isolated side-by-side Gemini sandbox** producing **7-day-ahead Cartoon Reel asset packs** (`1080×1920`, clean `9:16` keyframes + structured animation/voice/SFX scripts) for Meta Muse to animate, voice, stitch, and post to Instagram Reels.

## Hard Isolation Guardrails (NEVER violate)
1. **GitHub:** Read and write **ONLY** `dweber33/gemini-bailey-adventure-comic`. **NEVER** modify, commit to, or push to `dweber33/meta-muse-bailey-adventure-comic`.
2. **Google Drive — Writes:** Upload outputs **ONLY** inside `BaileyAdventureGeminiSandbox` (`1TWuQjtn2PfAW2r1Sy2v5OnyHkrS1UOPQ`):
   - `SetSheets/` (`1R_NZFogiZaA2lOMWJb0lruIYNtuBf_Gj`) — reusable `1080×1920` clean background sheets
   - `Queue/` (`1NQfRv818AjRCS5xQtbskGueA-uCaFMRx`) → `<YYYY-MM-DD>/` — daily self-contained Cartoon Reel packages
   - **NEVER** create, modify, move, or delete anything inside `BaileyAdventureAndFriends` (`1laQ6xjapIr_-Om-6KSXPnDPIIRX-N8SE`).
3. **Google Drive — Read-Only References:**
   - **Character Model Sheets** (`BaileyAdventureAndFriends`, read-only):
     - Bailey: `1lG5KJjMX9iRcef2PvhEIfLe-pneNEzYL`
     - Daniel: `1cu8cSFXkwGGPn47eV6HYnIogKK68YANJ`
     - Karen: `1e71V0E_zkFU5e1QCvVBuupaE6CEo2uUD`
     - Daisy: `1xnfqErzbikN4ukYzHQrenaTzVVDRT8yG`
     - Toy Gator: `1xGmsguEuPNcLeV7rHmd2JxBn8Za_PuUu`
     - Glenda: `1T5Hz7muBmWR4M92DvU8mMr9N56azyCJ2`
     - Brad: `14B0KRA-lPbKlrPo0UhMuI6z_n26S7Yz_`
     - Jennifer: `1HEX2FoGjf2oCGN70nPmoztTtLd_6gyaP`
     - Andrew: `1zD-lSM74LiZDEJM1TmdOkClOpXE5BZo2`
     - George Michael: `1EQcbfDnZccCcfsWrZXgcPsQrW7GDVDNe`
     - Dori: `1Nfgf5lk4F-Tr4qY2LobP-HYs2jUK6wj_`
     - Jaina: `1PZRMXr40GM5JHADJo_97KPjztWjtloXe`
     - Kellie: `1YVWiaAyxjY5HoySCMpwT156gsl_X5ArC`
   - **Reusable 9:16 Set Sheets** (`BaileyAdventureGeminiSandbox/SetSheets/`):
     - `set-01-bedroom-9x16.png`: `1IK0y8BYrOaeDMn60lP057RQnFh5ZlLNg`
     - `set-02-living-room-tree-9x16.png`: `1gpa0ygtnDftAFJi4mgKbrmArD0KzRwx3`
     - `set-03-front-yard-oak-9x16.png`: `1AcKfo1z1kUNYxMMBYkHk3rQ6otyNM49Y`
     - `set-04-park-pond-9x16.png`: `1NeAzE2Lj-nYeMaJ6y3erTEwmfPsZIhXN`
     - `set-05-golf-fairway-9x16.png`: `1kwfTmpq-tOLEDobPz3UU8pjJawRB9UCF`
4. **No external posting:** Gemini NEVER messages Karen or posts to Instagram. Writing `episode.json` (`"qa_passed": true`) **last** into `Queue/<YYYY-MM-DD>/` is the atomic handoff signal for Meta Muse.

---

## Rolling 7-Day Buffer Cadence (Quota-Safe!)
- Image generation has a rolling quota of roughly **~12–13 images per ~5-hour window**.
- Therefore, **NEVER** try to batch-generate 7 full days in one turn.
- Instead, run **1× per day** (e.g., 9:00 a.m. ET):
  1. Check `weekly-plan.md` and `Queue/` for the next 7 dates (`today+1` through `today+7`).
  2. If fewer than 7 future days are planned in `weekly-plan.md`, check the 7-day Kissimmee, FL (`34747`) forecast and plan the next 7-day story slate (7 distinct arc shapes, old friends first, holiday countdowns, callbacks).
  3. Pick the **earliest unbuilt future date** in the 7-day window and generate **1 complete episode** (**8 clean `9:16` keyframes + 1 `9:16` cover = 9 images**, comfortably under the rolling quota with room for 2–3 QA fix retries).

---

## Episode Production Steps (1 Unified Daily Cartoon Reel, ~40–50s)

1. **Sync sandbox repo:** `git pull --rebase` in `/home/antigravity/dweber33/gemini-bailey-adventure-comic`. Read `story-bible.md`, `weekly-plan.md`, `characters.md`, and `voice-bible.md`.
2. **Script 8 shots in `episode.json`** (see `examples/episode-2026-12-06.json`):
   - Format: **8 shots** (~4.5–5.5s each = **~40–45s total**), covering Hook → Build → Turn → Peak → Heart → Loop-friendly Button.
   - Audio style: **Narrator + Character dialogue**, every line in **strict 12-syllable anapestic tetrameter** (da-da-**DUM** ×4, stresses on 3/6/9/12), rhyming in **exact couplets** (4 couplets across 8 shots).
   - Every shot specifies `keyframe_file`, `duration_sec`, `camera_move`, `motion_prompt` (including screen direction / continuity), `continuity`, `audio` (`speaker`, `voice_cue` from `voice-bible.md`, `line`, `sfx`, `music_mood`), and `caption_text`.
3. **Generate clean `9:16` keyframes + `9:16` cover:**
   - Pass **up to 2 character model sheets + 1 Set Sheet** (`<= 3` reference images per call) at `AspectRatio: "9:16"`.
   - Keyframes (`shot-01-clean.png` … `shot-08-clean.png`): **strictly ZERO text, ZERO speech bubbles, ZERO borders**, full-bleed, with main characters framed inside Instagram's middle safe zone (away from top 14%, bottom 24%, right 16%).
   - Cover (`00-cover.png`): Bailey + co-star in the day's hero scene with large storybook title centered cleanly inside the safe zone.
4. **Full-size Visual QA + Safe-Zone Check:**
   - Normalize every asset to exact `1080×1920` via `python3 build_reel_package.py normalize`.
   - Open EVERY shot at full size and verify: 1 Bailey per shot, **4 countable legs**, **2 tall upright pointy ears**, humans full-body on dry ground with shoes visible, Daisy has NO ears (beak + green feather tuft + webbed feet), zero baked text/bubbles on clean shots, prop/lighting continuity across all 8 cuts.
   - Regenerate any failing shot individually until all pass.
   - Run `python3 build_reel_package.py qa-sheet --dir <ep_dir>` to validate `episode.json` and build `qa-contact-sheet.png` (with Instagram Reels Safe-Zone overlays). Inspect the QA sheet to confirm no key faces/props sit in the red UI exclusion zones.
5. **Upload to Google Drive Sandbox (`Queue/<YYYY-MM-DD>/`):**
   - Create folder `<YYYY-MM-DD>` inside `Queue` (`1NQfRv818AjRCS5xQtbskGueA-uCaFMRx`).
   - Upload `00-cover.png`, `shot-01-clean.png` … `shot-08-clean.png`, `qa-contact-sheet.png`.
   - Upload **`episode.json` LAST** (only after `validate` passes and `qa_passed: true`) so Meta Muse never pulls an incomplete folder.
6. **Update sandbox GitHub repo:**
   - Mark the date ✅ Queued in `weekly-plan.md`, update `story-bible.md` / `arc-log.md` / `production-log.md`, and push to `dweber33/gemini-bailey-adventure-comic`.
