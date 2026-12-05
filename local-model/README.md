# Bailey's Adventures — Local Image Generation Baseline (RTX 5070 Ti / ComfyUI)

Zero-training baseline kit to test **FLUX 3 Image Klein (5.6B)** locally on an **RTX 5070 Ti (16 GB)** using native ComfyUI multi-reference conditioning — before investing time in LoRA training.

## 1. Requirements
- **ComfyUI `v0.41.3` or newer** (required for native `ReferenceMultiLatent`, `TextGenerateV2`, and `flux3` CLIP type — **zero custom nodes required**).
  - On RTX 50-series (Blackwell), use **PyTorch with CUDA 12.8 / 13.0 (`cu128` or `cu130`)** for best performance.
- **Hugging Face account** with access accepted on the gated model repo:
  👉 https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy (click **Agree** on the FLUX Kommunity License).

---

## 2. Download the 4 Model Files (~17.7 GB total)

Run from the parent directory containing your `ComfyUI/` folder (after `hf auth login`):

```bash
hf download black-forest-labs/flux-3-image-klein-comfy \
  diffusion_models/flux3-image-klein-int8-convrot.safetensors \
  text_encoders/qwen3vl_4b_int8_convrot.safetensors \
  text_encoders/qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors \
  vae/flux2-vae.safetensors \
  --local-dir ComfyUI/models
```

Verify the folder layout:
```text
ComfyUI/models/
├── diffusion_models/
│   └── flux3-image-klein-int8-convrot.safetensors        (5.83 GB)
├── text_encoders/
│   ├── qwen3vl_4b_int8_convrot.safetensors               (4.86 GB)
│   └── qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors (6.72 GB)
└── vae/
    └── flux2-vae.safetensors                             (0.34 GB)
```

> **RTX 5070 Ti Blackwell Tip:** You can also try `diffusion_models/flux3-image-klein-nvfp4.safetensors` (5.28 GB) from the same Hugging Face repo — Blackwell has native FP4 tensor cores. Start with `int8-convrot` first since it's the official ComfyUI default and has near-BF16 fidelity.
>
> **Want to compare the 50-step Base model?** Download `diffusion_models/flux3-image-klein-base-int8-convrot.safetensors`, select it in `Load Diffusion Model`, and change `KSampler` to `steps = 50`, `cfg = 3.5`.

---

## 3. Slice Your Character Model Sheets (1 Minute)

Download the character model sheets you want to test from Google Drive (`BaileyAdventureAndFriends/Bailey/`, `Daniel/`, `Karen/`, `Daisy/`, `Toy Gator/`) and the Set Sheets (`BaileyAdventureGeminiSandbox/SetSheets/`), then slice the 2×2 character grids into standalone single-pose PNGs:

```bash
python3 local-model/slice_sheets.py \
  --input local-model/refs/raw_sheets \
  --output local-model/refs/sliced
```

Copy the sliced PNGs and Set Sheets you want to test into `ComfyUI/input/` (or just click **choose file to upload** directly on each `LoadImage` node in ComfyUI).

---

## 4. Load a Baseline Workflow & Run the Benchmark

1. Drag and drop either workflow straight into ComfyUI:
   - **`workflows/bailey_flux3_klein_baseline_1x1.json`** — `1024×1024` clean comic panel (recreates `2026-12-04/01-morning-panel1-clean.webp`)
   - **`workflows/bailey_flux3_klein_baseline_9x16.json`** — `768×1360` clean Reel keyframe (recreates `2026-12-06/shot-02-clean.png`)
2. Select your sliced character poses + Set Sheet in the 4 `LoadImage` nodes on the left.
3. Click **Run** (first run loads models into memory; warm runs take ~6–12 seconds on an RTX 5070 Ti).
4. Work through the 5 tests and scorecard in **[`baseline_tests.md`](baseline_tests.md)**.

### Helpful Controls Inside the Workflow
- **`Bypass Upsampler?` (`ComfySwitchNode`)**:
  - `false` *(default)*: Qwen3.5-9B inspects all 4 reference images and rewrites your prompt into a rich FLUX 3 caption (shown in `Final Prompt Sent to FLUX 3 Klein`).
  - `true`: Sends your `Bailey Scene Prompt` verbatim (useful if the upsampler drops a specific detail or if you want to save ~3s per run).
- **`Output Size` (`EmptyFlux2LatentImage`)**: Set any width/height in multiples of 16 (`1024×1024` for 1:1 panels, `768×1360` or `1088×1920` for 9:16 Reels).
- **Fewer than 4 references?** Simply unplug the unused `LoadImage` node from both `Set Reference Multi Latent` and `Prompt Upsampler` so it isn't encoded.
- **If you hit OOM on 16 GB VRAM** (e.g., with 4 large references + 9B upsampler): launch ComfyUI normally first (ComfyUI's async weight streaming handles 16 GB well), and only add `--reserve-vram 2` if needed.
