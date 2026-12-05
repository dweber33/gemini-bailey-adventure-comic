# Bailey's Adventures — Zero-Training Baseline Benchmark Suite

Run these 5 tests in ComfyUI with **zero LoRAs** using the two workflows in `local-model/workflows/`.
Compare each local output directly against the existing NanoBanana outputs in Google Drive to measure:
1. Whether **native FLUX 3 Image Klein** is already good enough for production, and
2. If not, **exactly which failure modes** a lightweight Bailey LoRA needs to fix.

> **Important:** Always feed **single-pose sliced PNGs** (from `slice_sheets.py`) into the character reference slots — never raw 2×2 turnaround grids.

---

## Test 1 — 1:1 Bedroom Panel (Apples-to-Apples vs `2026-12-04/01-morning-panel1-clean.webp`)

- **Workflow:** `workflows/bailey_flux3_klein_baseline_1x1.json` (`1024×1024`)
- **References:**
  - `Ref 0 (<ref_image_0>)`: `set-01-bedroom-9x16.png` (or another clean bedroom panel)
  - `Ref 1 (<ref_image_1>)`: Bailey single pose (`bailey_sheet_1_core_turnaround_pose2_tr.png`)
  - `Ref 2 (<ref_image_2>)`: Daniel single pose (`daniel_sheet_1_core_turnaround_pose1_tl.png`)
  - `Ref 3 (<ref_image_3>)`: Karen single pose (`karen_sheet_1_core_turnaround_pose1_tl.png`)
- **Prompt:** Pre-loaded in `bailey_flux3_klein_baseline_1x1.json`.
- **Compare against:** `BaileyAdventureAndFriends/Panels/2026-12-04/01-morning-panel1-clean.webp`
- **What this tests:** 3 characters in one frame, green checkered bedding continuity, gold golf ball prop, Bailey's exact pointy ears + 4 legs, and ink/watercolor style fidelity.

---

## Test 2 — 9:16 Porch Keyframe (Apples-to-Apples vs `2026-12-06/shot-02-clean.png`)

- **Workflow:** `workflows/bailey_flux3_klein_baseline_9x16.json` (`768×1360`)
- **References:**
  - `Ref 0 (<ref_image_0>)`: `set-03-front-yard-oak-9x16.png`
  - `Ref 1 (<ref_image_1>)`: Bailey single pose (`bailey_sheet_1_core_turnaround_pose2_tr.png`)
  - `Ref 2 (<ref_image_2>)`: Daniel single pose (`daniel_sheet_1_core_turnaround_pose1_tl.png`)
  - `Ref 3 (<ref_image_3>)`: Any clean NanoBanana panel (e.g. `2026-12-04/01-morning-panel1-clean.webp`) as style anchor
- **Prompt:** Pre-loaded in `bailey_flux3_klein_baseline_9x16.json`.
- **Compare against:** `BaileyAdventureGeminiSandbox/Queue/2026-12-06/shot-02-clean.png`
- **What this tests:** Exact Set Sheet preservation, full-body human with sneakers on wooden deck, custom prop placement (oak-leaf boat with white paper sail), and Instagram Reels middle safe-zone framing.

---

## Test 3 — 9:16 Bedroom 3-Character Shot (Apples-to-Apples vs `2026-12-06/shot-01-clean.png`)

- **Workflow:** `workflows/bailey_flux3_klein_baseline_9x16.json` (`768×1360`)
- **References:**
  - `Ref 0 (<ref_image_0>)`: `set-01-bedroom-9x16.png`
  - `Ref 1 (<ref_image_1>)`: Bailey single pose (`bailey_sheet_1_core_turnaround_pose1_tl.png`)
  - `Ref 2 (<ref_image_2>)`: Daniel single pose (`daniel_sheet_1_core_turnaround_pose1_tl.png`)
  - `Ref 3 (<ref_image_3>)`: Karen single pose (`karen_sheet_1_core_turnaround_pose1_tl.png`)
- **Prompt (paste into `Bailey Scene Prompt`):**
  > Create a full-bleed vertical 9:16 hand-drawn children's storybook watercolor and ink illustration preserving the exact bedroom layout, ceiling fan, tall windows with Florida palm trees outside, wooden bed with green-and-white checkered blanket, and wooden nightstand from `<ref_image_0>`. Place the small black-and-tan scruffy terrier dog from `<ref_image_1>` standing eagerly on all four paws atop the wooden nightstand on the left beside a tiny folded white paper sailboat, both tall upright pointy ears perked high and curly tail up, looking happily right toward the bed. Sitting up in bed under the green checkered blanket, the dark-haired bearded man in a black t-shirt from `<ref_image_2>` stretches both arms up in a cheerful morning yawn, with a small shiny gold golf ball resting beside his pillow. Next to him on the right side of the bed, the long-dark-haired woman from `<ref_image_3>` sleeps peacefully under the green checkered blanket. Zero text, zero speech bubbles, zero borders.
- **Compare against:** `BaileyAdventureGeminiSandbox/Queue/2026-12-06/shot-01-clean.png`
- **What this tests:** 4 simultaneous reference images (something NanoBanana's 3-image limit couldn't do directly!).

---

## Test 4 — Non-Human Co-Star Stress Test (Bailey + Daisy at the Pond)

- **Workflow:** `workflows/bailey_flux3_klein_baseline_9x16.json` (`768×1360`)
- **References:**
  - `Ref 0 (<ref_image_0>)`: `set-04-park-pond-9x16.png`
  - `Ref 1 (<ref_image_1>)`: Bailey single pose (`bailey_sheet_1_core_turnaround_pose2_tr.png`)
  - `Ref 2 (<ref_image_2>)`: Daisy single pose (`daisy_sheet_1_core_turnaround_pose1_tl.png`)
  - `Ref 3 (<ref_image_3>)`: Any clean NanoBanana panel as style anchor
- **Prompt (paste into `Bailey Scene Prompt`):**
  > Create a full-bleed vertical 9:16 hand-drawn children's storybook watercolor and ink illustration in the exact ink-and-watercolor style of `<ref_image_3>`, using the sunny Florida park pond with lily pads, cattails, and dry green grassy bank from `<ref_image_0>`. On the left on the dry green grassy bank, the small black-and-tan scruffy dog from `<ref_image_1>` stands proudly on all four paws with tall upright pointy ears and curly tail, facing right toward the pond. On the right on the sparkling pond water, the small green-and-white duck with an orange beak and green head feather tuft (no dog ears) from `<ref_image_2>` rides cheerfully aboard a floating green oak-leaf boat with a tiny twig mast and white paper triangle sail, raising one green wing in a playful salute toward the dog. Zero text, zero speech bubbles, zero borders.
- **What this tests:** Whether FLUX 3 Klein avoids the classic NanoBanana failure modes (*dog ears bleeding onto Daisy*, *5–6 legs on Bailey*, *characters standing in water instead of dry grass*).

---

## Test 5 — Surgical QA Edit Test (Replacing Fix Rounds)

- **Workflow:** `workflows/bailey_flux3_klein_baseline_9x16.json`
- **References:**
  - `Ref 0 (<ref_image_0>)`: Your output PNG from **Test 2**
  - `Ref 1 (<ref_image_1>)`: Toy Gator single pose (`gator_sheet_1_core_turnaround_pose1_tl.png`)
  - *(Disconnect `Ref 2` and `Ref 3` from both `ReferenceMultiLatent` and `Prompt Upsampler`)*
- **Prompt:**
  > Keep the entire scene, lighting, wooden porch, man, dog, oak-leaf boat, yard, and watercolor ink style of `<ref_image_0>` completely unchanged, except place the small green-and-blue plush toy alligator with yellow back spikes from `<ref_image_1>` sitting upright on the wooden porch boards just to the right of the small black-and-tan dog. Zero text, zero speech bubbles.
- **What this tests:** Whether you can do local surgical prop/anatomy fixes in ~8 seconds without regenerating an entire shot.

---

## Baseline Scorecard (Fill In After Running)

Score each test **1–5** (or Pass/Fail) against your existing NanoBanana quality bar:

| Test | Style Match (Ink + Watercolor) | Bailey Likeness (Pointy Ears + 4 Legs) | Co-Star / Human Likeness & Anatomy | Set Sheet / Background Fidelity | Prompt & Prop Accuracy | Zero Text/Bubbles | Time (sec) | Notes / Failure Modes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Test 1 (1:1 Bedroom)** | /5 | /5 | /5 | /5 | /5 | Y/N | | |
| **Test 2 (9:16 Porch)** | /5 | /5 | /5 | /5 | /5 | Y/N | | |
| **Test 3 (9:16 3-Cast)** | /5 | /5 | /5 | /5 | /5 | Y/N | | |
| **Test 4 (Bailey+Daisy)** | /5 | /5 | /5 | /5 | /5 | Y/N | | |
| **Test 5 (Surgical Edit)** | /5 | /5 | /5 | /5 | /5 | Y/N | | |

### Decision Rule After Baseline
- **All categories ≥ 4/5:** You can switch directly off NanoBanana with **zero training** (just wire a local ComfyUI API script to `episode.json`).
- **Character likeness good, but watercolor/ink style drifts toward glossy/3D/generic:** Train a **lightweight Style-only LoRA** (~96 clean panels + 5 SetSheets) on `flux3-image-klein-base` — fast and zero character bleed.
- **Bailey's ears/fur/coat markings drift across angles:** Train a **Style + Bailey Core LoRA** (96 clean panels + sliced Bailey/Gator/Daniel/Karen crops) and keep using multi-reference for guest characters.
