#!/usr/bin/env python3
"""Bailey's Adventures — Cartoon Reels Package Validator & Safe-Zone QA Builder.

Prepares and validates a self-contained daily Cartoon Reel episode directory
for Google Drive Queue/<YYYY-MM-DD>/ handoff to Meta Muse:
  - Normalizes all clean keyframes and cover to exact 1080x1920 (9:16).
  - Validates episode.json structure, shot files, runtime, and audio/motion fields.
  - Builds qa-contact-sheet.png WITH translucent Instagram Reels Safe-Zone guides
    so characters and props can be verified clear of IG UI overlays.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

from PIL import Image, ImageDraw, ImageFont

TARGET_W, TARGET_H = 1080, 1920

# Instagram Reels UI exclusion zones (fractions of 1080x1920)
SAFE_TOP = 0.14      # Top status / Reels header
SAFE_BOTTOM = 0.24   # Bottom username, caption, audio pill
SAFE_RIGHT = 0.16    # Right-hand like / comment / share / remix stack
SAFE_LEFT = 0.05     # Left breathing margin

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
]


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def normalize_9x16(src_path: Path, dst_path: Path, trim_frac: float = 0.0) -> Tuple[int, int]:
    """Center-crop to exact 9:16 and resize to 1080x1920 PNG."""
    im = Image.open(src_path).convert("RGB")
    w, h = im.size
    if trim_frac > 0:
        dx = int(w * trim_frac)
        dy = int(h * trim_frac)
        im = im.crop((dx, dy, w - dx, h - dy))
        w, h = im.size

    target_ratio = TARGET_W / TARGET_H
    cur_ratio = w / h
    if cur_ratio > target_ratio:
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        im = im.crop((left, 0, left + new_w, h))
    else:
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        im = im.crop((0, top, w, top + new_h))

    im = im.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst_path, "PNG")
    return im.size


def validate_episode(ep_dir: Path) -> Dict[str, Any]:
    """Validate episode.json and verify all referenced 9:16 assets exist."""
    ep_file = ep_dir / "episode.json"
    if not ep_file.exists():
        raise FileNotFoundError(f"Missing {ep_file}")

    data = json.loads(ep_file.read_text(encoding="utf-8"))
    required_top = [
        "pipeline",
        "date",
        "arc_title",
        "shape",
        "cast",
        "weather_forecast",
        "cover_file",
        "instagram_caption",
        "shots",
        "qa_passed",
    ]
    missing = [k for k in required_top if k not in data]
    if missing:
        raise ValueError(f"episode.json missing top-level fields: {missing}")

    cover = ep_dir / data["cover_file"]
    if not cover.exists():
        raise FileNotFoundError(f"Missing cover file: {cover}")
    cw, ch = Image.open(cover).size
    if (cw, ch) != (TARGET_W, TARGET_H):
        raise ValueError(f"Cover must be 1080x1920, got {cw}x{ch}")

    shots = data["shots"]
    if not (6 <= len(shots) <= 12):
        raise ValueError(f"Expected 6–12 shots for a unified Cartoon Reel, got {len(shots)}")

    total_sec = 0.0
    required_shot = [
        "shot_id",
        "beat",
        "keyframe_file",
        "duration_sec",
        "camera_move",
        "motion_prompt",
        "continuity",
        "audio",
        "caption_text",
    ]
    for s in shots:
        sm = [k for k in required_shot if k not in s]
        if sm:
            raise ValueError(f"Shot {s.get('shot_id')} missing fields: {sm}")
        kf = ep_dir / s["keyframe_file"]
        if not kf.exists():
            raise FileNotFoundError(f"Missing keyframe: {kf}")
        kw, kh = Image.open(kf).size
        if (kw, kh) != (TARGET_W, TARGET_H):
            raise ValueError(f"{kf.name} must be 1080x1920, got {kw}x{kh}")
        audio = s["audio"]
        for ak in ("speaker", "voice_cue", "line", "sfx", "music_mood"):
            if ak not in audio:
                raise ValueError(f"Shot {s['shot_id']} audio missing '{ak}'")
        total_sec += float(s["duration_sec"])

    print(f"VALID episode.json: {data['date']} — '{data['arc_title']}' ({len(shots)} shots, {total_sec:.1f}s total)")
    return data


def draw_safe_zone_overlay(thumb: Image.Image) -> Image.Image:
    """Draw subtle IG Reels exclusion zones & green safe-zone frame onto a QA thumbnail."""
    w, h = thumb.size
    base = thumb.convert("RGBA")
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    top_y = int(h * SAFE_TOP)
    bot_y = int(h * (1.0 - SAFE_BOTTOM))
    right_x = int(w * (1.0 - SAFE_RIGHT))
    left_x = int(w * SAFE_LEFT)

    # Light crimson tint on IG UI chrome zones
    shade = (220, 40, 40, 48)
    d.rectangle([0, 0, w, top_y], fill=shade)
    d.rectangle([0, bot_y, w, h], fill=shade)
    d.rectangle([right_x, top_y, w, bot_y], fill=shade)

    # Crisp green safe-zone border
    d.rectangle([left_x, top_y, right_x, bot_y], outline=(34, 197, 94, 210), width=2)

    return Image.alpha_composite(base, overlay).convert("RGB")


def build_qa_contact_sheet(ep_dir: Path, out_path: Path, cols: int = 5, thumb_w: int = 270) -> Tuple[int, int]:
    """Build labeled 9:16 contact sheet (cover + all shots) with IG Safe-Zone overlays."""
    data = validate_episode(ep_dir)
    items: List[Tuple[str, Path]] = [("00 COVER", ep_dir / data["cover_file"])]
    for s in data["shots"]:
        lbl = f"{s['shot_id']} · {s['beat']} ({s['duration_sec']}s)"
        items.append((lbl, ep_dir / s["keyframe_file"]))

    thumb_h = int(thumb_w * 16 / 9)
    pad = 24
    gutter = 18
    header_h = 68
    label_h = 34
    rows = (len(items) + cols - 1) // cols

    width = pad * 2 + cols * thumb_w + (cols - 1) * gutter
    height = header_h + pad + rows * (thumb_h + label_h) + (rows - 1) * gutter + pad

    sheet = Image.new("RGB", (width, height), (245, 242, 235))
    draw = ImageDraw.Draw(sheet)

    title_font = load_font(26)
    sub_font = load_font(15)
    lbl_font = load_font(13)

    header = f"QA Safe-Zone Sheet — {data['date']} · {data['arc_title']}"
    draw.text((pad, 14), header, fill=(35, 28, 22), font=title_font)
    draw.text(
        (pad, 46),
        "Green box = Instagram Reels safe zone | Red tint = IG header / right icons / bottom captions",
        fill=(95, 90, 84),
        font=sub_font,
    )

    for idx, (label, fpath) in enumerate(items):
        r = idx // cols
        c = idx % cols
        x = pad + c * (thumb_w + gutter)
        y = header_h + pad + r * (thumb_h + label_h + gutter)

        im = Image.open(fpath).convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        im_qa = draw_safe_zone_overlay(im)
        sheet.paste(im_qa, (x, y))
        draw.rectangle([x, y, x + thumb_w - 1, y + thumb_h - 1], outline=(60, 60, 60), width=1)
        draw.text((x + 2, y + thumb_h + 7), label[:36], fill=(35, 28, 22), font=lbl_font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, "PNG")
    print(f"Built Safe-Zone QA contact sheet -> {out_path} ({sheet.size[0]}x{sheet.size[1]})")
    return sheet.size


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bailey Cartoon Reels package validator & QA contact-sheet builder")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_norm = sub.add_parser("normalize", help="Normalize an image to exact 1080x1920 (9:16) PNG")
    p_norm.add_argument("--src", required=True)
    p_norm.add_argument("--dst", required=True)
    p_norm.add_argument("--trim", type=float, default=0.0, help="Optional outer border trim fraction (0.0-0.1)")

    p_val = sub.add_parser("validate", help="Validate episode.json and all 9:16 assets in an episode folder")
    p_val.add_argument("--dir", required=True)

    p_qa = sub.add_parser("qa-sheet", help="Validate episode and generate Safe-Zone QA contact sheet")
    p_qa.add_argument("--dir", required=True)
    p_qa.add_argument("--out", default=None, help="Output PNG (defaults to <dir>/qa-contact-sheet.png)")
    p_qa.add_argument("--cols", type=int, default=5)

    args = parser.parse_args(argv)
    if args.cmd == "normalize":
        sz = normalize_9x16(Path(args.src), Path(args.dst), trim_frac=args.trim)
        print(f"Normalized {args.src} -> {args.dst} ({sz[0]}x{sz[1]})")
    elif args.cmd == "validate":
        validate_episode(Path(args.dir))
    elif args.cmd == "qa-sheet":
        ep_dir = Path(args.dir)
        out = Path(args.out) if args.out else (ep_dir / "qa-contact-sheet.png")
        build_qa_contact_sheet(ep_dir, out, cols=args.cols)
    return 0


if __name__ == "__main__":
    sys.exit(main())
