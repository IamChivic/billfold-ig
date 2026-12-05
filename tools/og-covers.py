#!/usr/bin/env python3
"""Render img/blog/*.svg to img/blog/*.png, for social previews only.

Why this exists: an og:image pointing at an SVG is a silent failure. The file
is there and returns 200, but Facebook, LinkedIn, X, Slack, WhatsApp and
Discord all refuse to rasterise SVG, so the preview shows no image at all.
Google's structured-data guidelines have the same gap — the accepted image
formats are BMP, GIF, JPEG, PNG and WebP, and again no SVG. So every page
points its og:image and its JSON-LD image at the PNG, and the article itself
keeps showing the SVG, which is smaller and stays crisp at any zoom.

Needs cairosvg — the only third-party dependency anywhere in this repository,
and only when a cover has changed:

    pip install cairosvg      (or: pkg install python-cairosvg)

    python3 tools/og-covers.py

Output is 1280x720, matching the og:image:width and og:image:height already
declared in the markup. Regenerating is idempotent; run it after editing any
svg in img/blog.
"""
import glob, os, sys

SRC = os.path.join(os.path.dirname(__file__), '..', 'img', 'blog')
W, H = 1280, 720

try:
    import cairosvg
except ImportError:
    sys.exit("cairosvg is not installed. Try: pip install cairosvg\n"
             "Without it the cover PNGs cannot be regenerated, and the social\n"
             "previews will keep showing whatever was last rendered.")

svgs = sorted(glob.glob(os.path.join(SRC, '*.svg')))
if not svgs:
    sys.exit(f'no covers found in {SRC}')

for s in svgs:
    out = s[:-4] + '.png'
    cairosvg.svg2png(url=s, write_to=out, output_width=W, output_height=H)
    print(f'{os.path.basename(out):44} {os.path.getsize(out):>7} bytes')

print(f'\n{len(svgs)} covers rendered at {W}x{H}.')
