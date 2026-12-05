#!/usr/bin/env python3
"""Slice 2x2 Bailey's Adventures character model sheets into clean single-pose PNGs.

Why: Passing a raw 4-pose turnaround sheet into FLUX 3 Image Klein (or LoRA training)
can cause multi-character cloning or split-grid layouts. Slicing each 2x2 sheet into
4 standalone single-character images gives clean reference inputs (and doubles as
training data later if we train a LoRA).

Usage:
    python3 slice_sheets.py --input ./raw_sheets --output ./refs/sliced
    python3 slice_sheets.py --input "Bailey Sheet 1 - Core Turnaround.webp" --output ./refs/sliced
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from PIL import Image, ImageChops

IMAGE_EXTS = {".webp", ".png", ".jpg", ".jpeg"}


def slugify(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", name.strip().lower()).strip("_")
    return s or "sheet"


def trim_and_pad(crop: Image.Image, pad_ratio: float = 0.08, threshold: int = 18) -> Image.Image:
    """Trim excess paper margin around a single pose and re-center with uniform padding."""
    rgb = crop.convert("RGB")
    # Sample corner pixel as background paper color
    bg_color = rgb.getpixel((4, 4))
    bg = Image.new("RGB", rgb.size, bg_color)
    diff = ImageChops.difference(rgb, bg).convert("L")
    mask = diff.point(lambda p: 255 if p > threshold else 0)
    bbox = mask.getbbox()
    if not bbox:
        return rgb

    trimmed = rgb.crop(bbox)
    tw, th = trimmed.size
    pad_x = max(16, int(tw * pad_ratio))
    pad_y = max(16, int(th * pad_ratio))
    canvas = Image.new("RGB", (tw + 2 * pad_x, th + 2 * pad_y), bg_color)
    canvas.paste(trimmed, (pad_x, pad_y))
    return canvas


def find_split(im: Image.Image, axis: int, search_lo: float = 0.35, search_hi: float = 0.65, threshold: int = 18) -> int:
    """Find the cleanest background-only row (axis=0) or column (axis=1) near the center."""
    rgb = im.convert("RGB")
    w, h = rgb.size
    bg_color = rgb.getpixel((4, 4))
    diff = ImageChops.difference(rgb, Image.new("RGB", (w, h), bg_color)).convert("L")
    mask = diff.point(lambda p: 1 if p > threshold else 0)
    data = mask.tobytes()

    if axis == 0:  # horizontal split line (row y)
        y0, y1 = int(h * search_lo), int(h * search_hi)
        best_y, best_score = h // 2, 10**18
        for y in range(y0, y1):
            row = data[y * w : (y + 1) * w]
            score = sum(row)
            if score < best_score:
                best_score, best_y = score, y
                if score == 0:
                    # Pick middle of contiguous zero-ink band
                    end_y = y
                    while end_y < y1 and sum(data[end_y * w : (end_y + 1) * w]) == 0:
                        end_y += 1
                    return (y + end_y) // 2
        return best_y
    else:  # vertical split line (col x)
        x0, x1 = int(w * search_lo), int(w * search_hi)
        best_x, best_score = w // 2, 10**18
        for x in range(x0, x1):
            score = sum(data[x::w])
            if score < best_score:
                best_score, best_x = score, x
                if score == 0:
                    end_x = x
                    while end_x < x1 and sum(data[end_x::w]) == 0:
                        end_x += 1
                    return (x + end_x) // 2
        return best_x


def slice_sheet(src_path: Path, out_dir: Path, keep_trim: bool = True) -> list[Path]:
    im = Image.open(src_path).convert("RGB")
    w, h = im.size
    mid_y = find_split(im, axis=0)
    mid_x = find_split(im, axis=1)
    boxes = [
        ("pose1_tl", (0, 0, mid_x, mid_y)),
        ("pose2_tr", (mid_x, 0, w, mid_y)),
        ("pose3_bl", (0, mid_y, mid_x, h)),
        ("pose4_br", (mid_x, mid_y, w, h)),
    ]
    stem = slugify(src_path.stem)
    saved: list[Path] = []
    for label, box in boxes:
        crop = im.crop(box)
        if keep_trim:
            crop = trim_and_pad(crop)
        out_path = out_dir / f"{stem}_{label}.png"
        crop.save(out_path, format="PNG")
        saved.append(out_path)
    return saved


def main() -> None:
    parser = argparse.ArgumentParser(description="Slice 2x2 character model sheets into single-pose PNGs.")
    parser.add_argument("--input", required=True, help="Input image file or directory of model sheets")
    parser.add_argument("--output", required=True, help="Output directory for sliced single-pose PNGs")
    parser.add_argument("--no-trim", action="store_true", help="Keep exact quadrant crop without trimming margins")
    args = parser.parse_args()

    src = Path(args.input)
    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    files = [src] if src.is_file() else sorted(
        p for p in src.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    )
    if not files:
        raise SystemExit(f"No image files found under {src}")

    total = 0
    for f in files:
        # Preserve subfolder name (e.g. Bailey/, Daniel/) when slicing a tree
        sub_out = out_dir if src.is_file() else out_dir / f.relative_to(src).parent
        sub_out.mkdir(parents=True, exist_ok=True)
        written = slice_sheet(f, sub_out, keep_trim=not args.no_trim)
        total += len(written)
        print(f"Sliced {f.name} -> {len(written)} poses in {sub_out}")

    print(f"\nDone: {total} single-pose PNGs written to {out_dir}")


if __name__ == "__main__":
    main()
