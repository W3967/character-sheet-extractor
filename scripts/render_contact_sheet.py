#!/usr/bin/env python3
"""Render a PDF into labeled thumbnail contact sheets for page-by-page classification.

Usage:
    python render_contact_sheet.py <input.pdf> [--out DIR] [--cols 4] [--thumb-w 480] [--scale 1.0]

Dependencies: pymupdf, Pillow.
Outputs: sheet_1.jpg, sheet_2.jpg, ... under the output directory.
"""

import argparse
import math
import os

import pymupdf
from PIL import Image, ImageDraw, ImageFont


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", help="input PDF path")
    ap.add_argument("--out", default="contact_sheets", help="output directory")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--rows", type=int, default=4)
    ap.add_argument("--thumb-w", type=int, default=480)
    ap.add_argument("--quality", type=int, default=80)
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    doc = pymupdf.open(args.pdf)
    n = doc.page_count
    per = args.cols * args.rows
    sheets = math.ceil(n / per)

    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18)
    except Exception:
        font = ImageFont.load_default()

    for s in range(sheets):
        first = doc[s * per].rect
        thumb_h = round(args.thumb_w * first.height / first.width)
        label_h = 26
        sheet = Image.new(
            "RGB",
            (args.cols * args.thumb_w, args.rows * (thumb_h + label_h)),
            (30, 30, 30),
        )
        draw = ImageDraw.Draw(sheet)
        for k in range(per):
            idx = s * per + k
            if idx >= n:
                break
            page = doc[idx]
            scale = args.thumb_w / page.rect.width
            pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False)
            img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            img = img.resize((args.thumb_w, thumb_h))
            r, c = divmod(k, args.cols)
            x, y = c * args.thumb_w, r * (thumb_h + label_h)
            sheet.paste(img, (x, y + label_h))
            draw.text((x + 6, y + 3), f"p{idx + 1}", fill=(255, 255, 0), font=font)
        sheet.save(os.path.join(args.out, f"sheet_{s + 1}.jpg"), quality=args.quality)

    doc.close()
    print(f"pages={n} sheets={sheets} out={args.out}")


if __name__ == "__main__":
    main()
