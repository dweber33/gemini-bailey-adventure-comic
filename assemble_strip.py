#!/usr/bin/env python3
"""Bailey's Adventures — Strip Assembler, Contact Sheet Builder & Manifest Writer.

Panels-first workflow (Gemini sandbox):
- Generates a 2x3 comic strip from 6 standalone 1:1 panels with a guaranteed
  single-line slim header and centered Kissimmee weather footer.
- Optionally draws uniform scene titles and ink panel borders in PIL
  (--scene-titles) so all 6 panels have identical framing and title height.
- Builds an 18-panel verification contact sheet for the evening carousel check.
- Writes a chapter-ready JSON manifest (uploaded LAST to Drive as a handoff signal).
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

from PIL import Image, ImageDraw, ImageFont

PAPER_BG = (249, 246, 236)
INK_COLOR = (45, 32, 22)
FOOTER_COLOR = (105, 100, 94)

BOLD_SERIF_CANDIDATES = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf",
]

REGULAR_SERIF_CANDIDATES = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerif.ttf",
]

SANS_BOLD_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
]


def load_font(candidates: Sequence[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def fit_single_line_font(
    draw: ImageDraw.ImageDraw,
    text: str,
    candidates: Sequence[str],
    max_width: int,
    start_size: int,
    min_size: int = 20,
) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Scale font down if needed so the title ALWAYS stays on one slim line."""
    for size in range(start_size, min_size - 1, -2):
        font = load_font(candidates, size)
        bbox = draw.textbbox((0, 0), text, font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            return font
    return load_font(candidates, min_size)


def assemble_strip(
    panel_paths: Sequence[str],
    title: str,
    footer: str,
    out_path: str,
    scene_titles: Optional[Sequence[str]] = None,
    panel_size: int = 640,
    trim_px: int = 10,
    draw_borders: bool = False,
) -> Tuple[int, int]:
    if len(panel_paths) != 6:
        raise ValueError(f"Expected exactly 6 panels, got {len(panel_paths)}")
    if scene_titles is not None and len(scene_titles) != 6:
        raise ValueError(f"Expected 6 scene titles, got {len(scene_titles)}")

    panels = [Image.open(p).convert("RGB") for p in panel_paths]

    pad_x = 28
    gutter_x = 20
    gutter_y = 22
    header_h = 88
    footer_h = 64
    scene_title_h = 46 if scene_titles else 0

    cell_w = panel_size
    cell_h = panel_size + scene_title_h

    width = pad_x * 2 + cell_w * 3 + gutter_x * 2
    height = header_h + cell_h * 2 + gutter_y + footer_h

    canvas = Image.new("RGB", (width, height), PAPER_BG)
    draw = ImageDraw.Draw(canvas)

    # Single-line slim header
    title_font = fit_single_line_font(
        draw, title, BOLD_SERIF_CANDIDATES, max_width=width - pad_x * 2, start_size=44
    )
    tb = draw.textbbox((0, 0), title, font=title_font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    draw.text(((width - tw) // 2, (header_h - th) // 2 - 2), title, fill=INK_COLOR, font=title_font)

    scene_font = load_font(BOLD_SERIF_CANDIDATES, 28)

    for idx, im in enumerate(panels):
        row = idx // 3
        col = idx % 3
        x = pad_x + col * (cell_w + gutter_x)
        y = header_h + row * (cell_h + gutter_y)

        if scene_titles:
            st = scene_titles[idx]
            st_font = fit_single_line_font(
                draw, st, BOLD_SERIF_CANDIDATES, max_width=cell_w - 16, start_size=28, min_size=18
            )
            sb = draw.textbbox((0, 0), st, font=st_font)
            sw, sh = sb[2] - sb[0], sb[3] - sb[1]
            draw.text((x + (cell_w - sw) // 2, y + (scene_title_h - sh) // 2 - 2), st, fill=INK_COLOR, font=st_font)

        w, h = im.size
        t = min(trim_px, w // 20, h // 20) if trim_px > 0 else 0
        cropped = im.crop((t, t, w - t, h - t)) if t > 0 else im
        resized = cropped.resize((panel_size, panel_size), Image.Resampling.LANCZOS)

        img_y = y + scene_title_h
        canvas.paste(resized, (x, img_y))

        if draw_borders or scene_titles:
            draw.rectangle(
                [x, img_y, x + panel_size - 1, img_y + panel_size - 1],
                outline=INK_COLOR,
                width=3,
            )

    # Weather / location footer
    if footer:
        footer_font = fit_single_line_font(
            draw, footer, REGULAR_SERIF_CANDIDATES, max_width=width - pad_x * 2, start_size=24, min_size=16
        )
        fb = draw.textbbox((0, 0), footer, font=footer_font)
        fw, fh = fb[2] - fb[0], fb[3] - fb[1]
        fy = header_h + cell_h * 2 + gutter_y + (footer_h - fh) // 2 - 2
        draw.text(((width - fw) // 2, fy), footer, fill=FOOTER_COLOR, font=footer_font)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    save_kwargs = {"quality": 92} if out.suffix.lower() in {".webp", ".jpg", ".jpeg"} else {}
    canvas.save(out, **save_kwargs)
    return canvas.size


def build_contact_sheet(panels_dir: str, out_path: str, cols: int = 6, thumb_size: int = 360) -> Tuple[int, int]:
    """Assemble all numbered panels (00-cover..18-evening) into a labeled QA sheet."""
    exts = ("*.png", "*.webp", "*.jpg", "*.jpeg")
    found: List[str] = []
    for ext in exts:
        found.extend(glob.glob(os.path.join(panels_dir, ext)))
    files = sorted(
        f for f in found
        if not os.path.basename(f).startswith("contact-sheet")
        and not os.path.basename(f).startswith("strip-")
    )
    if not files:
        raise FileNotFoundError(f"No panel images found in {panels_dir}")

    rows = (len(files) + cols - 1) // cols
    pad = 20
    gutter = 16
    label_h = 30

    width = pad * 2 + cols * thumb_size + (cols - 1) * gutter
    height = pad * 2 + rows * (thumb_size + label_h) + (rows - 1) * gutter

    sheet = Image.new("RGB", (width, height), (242, 240, 234))
    draw = ImageDraw.Draw(sheet)
    font = load_font(SANS_BOLD_CANDIDATES, 15)

    for idx, fpath in enumerate(files):
        r = idx // cols
        c = idx % cols
        x = pad + c * (thumb_size + gutter)
        y = pad + r * (thumb_size + label_h + gutter)

        im = Image.open(fpath).convert("RGB").resize((thumb_size, thumb_size), Image.Resampling.LANCZOS)
        sheet.paste(im, (x, y))
        draw.rectangle([x, y, x + thumb_size - 1, y + thumb_size - 1], outline=(80, 80, 80), width=1)

        label = os.path.basename(fpath)
        if len(label) > 38:
            label = label[:35] + "..."
        draw.text((x + 4, y + thumb_size + 6), label, fill=(40, 40, 40), font=font)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    return sheet.size


def write_ready_manifest(
    chapter: str,
    date_str: str,
    title: str,
    weather_footer: str,
    strip_file: str,
    panel_files: Sequence[str],
    out_path: str,
    cover_file: Optional[str] = None,
    instagram_caption: Optional[str] = None,
) -> Path:
    payload = {
        "pipeline": "gemini-bailey-sandbox",
        "date": date_str,
        "chapter": chapter,
        "title": title,
        "weather_footer": weather_footer,
        "strip_file": strip_file,
        "panels": list(panel_files),
        "qa_passed": True,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    if cover_file:
        payload["cover_file"] = cover_file
    if instagram_caption:
        payload["instagram_caption"] = instagram_caption

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return out


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Bailey's Adventures strip assembler & QA tools")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_strip = sub.add_parser("strip", help="Assemble 6 standalone 1:1 panels into a 2x3 strip")
    p_strip.add_argument("--panels", nargs=6, required=True, help="Six panel image paths in reading order")
    p_strip.add_argument("--title", required=True, help="Single-line strip header title")
    p_strip.add_argument("--footer", default="", help="Weather/location footer line")
    p_strip.add_argument("--out", required=True, help="Output image path (.png or .webp)")
    p_strip.add_argument("--scene-titles", nargs=6, default=None, help="Optional 6 scene titles rendered uniformly in PIL")
    p_strip.add_argument("--panel-size", type=int, default=640, help="Per-panel square size in pixels (default 640)")
    p_strip.add_argument("--trim", type=int, default=10, help="Outer trim px per panel before resize (default 10)")
    p_strip.add_argument("--borders", action="store_true", help="Draw uniform 3px ink border around each panel")

    p_cs = sub.add_parser("contact-sheet", help="Build a labeled QA contact sheet from a panels folder")
    p_cs.add_argument("--dir", required=True, help="Directory containing standalone panel images")
    p_cs.add_argument("--out", required=True, help="Output contact sheet path (.png)")
    p_cs.add_argument("--cols", type=int, default=6, help="Columns in grid (default 6)")
    p_cs.add_argument("--thumb-size", type=int, default=360, help="Thumbnail size in pixels (default 360)")

    p_ready = sub.add_parser("ready", help="Write a chapter-ready JSON handoff manifest")
    p_ready.add_argument("--chapter", choices=["morning", "midday", "evening"], required=True)
    p_ready.add_argument("--date", required=True, help="YYYY-MM-DD")
    p_ready.add_argument("--title", required=True)
    p_ready.add_argument("--footer", required=True)
    p_ready.add_argument("--strip", required=True, help="Assembled strip filename")
    p_ready.add_argument("--panels", nargs="+", required=True, help="Panel filenames in story order")
    p_ready.add_argument("--cover", default=None, help="Cover filename (evening only)")
    p_ready.add_argument("--caption", default=None, help="Instagram caption text (evening only)")
    p_ready.add_argument("--out", required=True, help="Output JSON path")

    args = parser.parse_args(argv)

    if args.cmd == "strip":
        size = assemble_strip(
            panel_paths=args.panels,
            title=args.title,
            footer=args.footer,
            out_path=args.out,
            scene_titles=args.scene_titles,
            panel_size=args.panel_size,
            trim_px=args.trim,
            draw_borders=args.borders,
        )
        print(f"Assembled strip -> {args.out} ({size[0]}x{size[1]})")
    elif args.cmd == "contact-sheet":
        size = build_contact_sheet(args.dir, args.out, cols=args.cols, thumb_size=args.thumb_size)
        print(f"Built contact sheet -> {args.out} ({size[0]}x{size[1]})")
    elif args.cmd == "ready":
        out = write_ready_manifest(
            chapter=args.chapter,
            date_str=args.date,
            title=args.title,
            weather_footer=args.footer,
            strip_file=args.strip,
            panel_files=args.panels,
            out_path=args.out,
            cover_file=args.cover,
            instagram_caption=args.caption,
        )
        print(f"Wrote manifest -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
