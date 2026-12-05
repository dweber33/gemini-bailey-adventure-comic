# Gemini Sandbox Pipeline Runbook

This repository (`dweber33/gemini-bailey-adventure-comic`) is a **side-by-side Gemini sandbox** duplicated from Meta Muse's production repo. It lets us test and iterate on automated Gemini comic generation without ever touching Meta Muse's live workflow.

## Hard Isolation Guardrails (NEVER violate)
1. **GitHub:** Read and write **ONLY** `dweber33/gemini-bailey-adventure-comic`. **NEVER** modify, commit to, or push to `dweber33/meta-muse-bailey-adventure-comic`.
2. **Google Drive — Writes:** Upload outputs **ONLY** inside `BaileyAdventureGeminiSandbox` (`1TWuQjtn2PfAW2r1Sy2v5OnyHkrS1UOPQ`) → `Panels` (`1mLlEcTZVfnjN1STLvVFoK4PeZblSAY82`) → `<YYYY-MM-DD>/`. **NEVER** create, modify, move, or delete anything inside `BaileyAdventureAndFriends` (`1laQ6xjapIr_-Om-6KSXPnDPIIRX-N8SE`).
3. **Google Drive — Reads:** Character model sheets may be downloaded **read-only** (`gdrive readonly download`) from `BaileyAdventureAndFriends`:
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
4. **No external posting:** Do **not** message Karen or post directly to Instagram from this sandbox. Delivery is strictly via the Drive sandbox folder and `*-ready.json` manifest.

---

## Every Scheduled Run (`morning` / `midday` / `evening`)

1. **Sync sandbox repo:**
   - Run `git pull --rebase` in `/home/antigravity/dweber33/gemini-bailey-adventure-comic`.
   - Read the entire `story-bible.md` (plus `characters.md` / `arc-log.md` if needed for callbacks).
2. **Live Kissimmee weather:**
   - Search current weather + sunrise/sunset for **Kissimmee, FL 34747**.
   - Format footer: `<Conditions> <temp>°F at <6 a.m.|noon|6 p.m.> · sunrise <time> · Kissimmee, FL`.
3. **Plan the story:**
   - **Morning (5:45 a.m. ET):** Plan all 3 chapters in `story-bible.md` → `Today's plan`, answering every item of the **Story check** (enforce 7-day shape/setting/character rotation, old friends first, open threads, callbacks, no retired tics).
   - **Midday (11:45 a.m. ET) & Evening (5:45 p.m. ET):** Follow `Today's plan` (adjust only for weather or Daniel's notes in `story-bible.md`).
4. **Script & Strict Anapestic Tetrameter:**
   - 6 panels (Hook → Build → Build → Turn → Peak → Button).
   - Max 2 speech/thought bubbles per panel; at least 1 panel with **no dialogue** (SFX only).
   - Every spoken/thought bubble = **1 strict 12-syllable anapestic tetrameter line** (da-da-**DUM** ×4, stresses on 3/6/9/12), rhyming in **exact couplets** (Dr. Seuss feel). Read every line aloud and count syllables before drawing.
5. **Generate 6 standalone 1:1 panels (panels-first):**
   - Download the needed Sheet 1 model sheets (up to 3 per panel) read-only from `BaileyAdventureAndFriends` into a local scratch directory.
   - Generate each panel (`AspectRatio: "1:1"`) as a **borderless full-bleed square illustration without a baked-in title** so `assemble_strip.py --scene-titles ...` renders all 6 scene titles and ink borders identically! *(Alternatively, if generating panels with titles baked in, specify consistent placement across all 6 panels.)*
   - Save panels as:
     - Morning: `01-morning-panel1.png` … `06-morning-panel6.png`
     - Midday: `07-midday-panel1.png` … `12-midday-panel6.png`
     - Evening: `13-evening-panel1.png` … `18-evening-panel6.png`
6. **Full-size Pre-Posting Check (strict QA loop):**
   - Open **every** standalone panel at full resolution and audit every item from `story-bible.md`:
     1. Exact spelling & legibility of every word; strict anapestic tetrameter beat & exact rhyme.
     2. Every bubble tail points unambiguously to its speaker (list each bubble one by one).
     3. Exactly 1 Bailey per panel, **4 countable legs**, **2 big upright pointy ears** (even asleep).
     4. Every human full-body head-to-toe with both feet in shoes on the right surface (never in water, never cut off).
     5. Every friend matches their species features (e.g., Daisy has beak, feather tuft, webbed feet, **no ears**; exactly 1 Toy Gator if present).
     6. Real wooden human bed with green checkered blanket in morning Panel 1 (never a dog bed).
     7. Panel-to-panel position, prop, light, and cause-and-effect continuity (1→2→3→4→5→6).
   - If **any** panel fails: regenerate **that panel only** (or fix tiny text/tails with PIL) and re-check at full size until all 6 pass.
7. **Assemble strip (& evening cover/contact sheet):**
   ```bash
   python3 assemble_strip.py strip \
     --panels 01-morning-panel1.png ... 06-morning-panel6.png \
     --scene-titles "Title 1" "Title 2" "Title 3" "Title 4" "Title 5" "Title 6" \
     --title "<Arc Title> — <Chapter Title>" \
     --footer "<Weather Footer>" \
     --out strip-YYYY-MM-DD-morning.png
   ```
   - Inspect the assembled strip visually to verify the single-line header, alignment, borders, and footer.
   - **Evening run only:** also generate `00-cover-<slug>.png` (1:1 cover with Bailey Sheet 1 + arc title, verified clean), download the day's morning & midday panels from the Drive date folder if needed, build `contact-sheet.png` via `assemble_strip.py contact-sheet`, and write a fresh 2–4 sentence Instagram caption (`caption.txt`).
8. **Upload to Google Drive Sandbox:**
   - Find or create subfolder `<YYYY-MM-DD>` inside `BaileyAdventureGeminiSandbox/Panels` (`1mLlEcTZVfnjN1STLvVFoK4PeZblSAY82`).
   - Upload the 6 standalone panels, the assembled strip (and on evening: cover, `contact-sheet.png`, `caption.txt`).
   - Write and upload `<chapter>-ready.json` **LAST** via `assemble_strip.py ready`.
9. **Update sandbox GitHub repo:**
   - Update `story-bible.md`, `arc-log.md`, `characters.md` (if changed), and `production-log.md` per **After each strip** in `story-bible.md`.
   - Commit and push to `dweber33/gemini-bailey-adventure-comic`.
