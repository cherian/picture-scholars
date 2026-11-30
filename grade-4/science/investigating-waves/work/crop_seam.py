#!/usr/bin/env python3
"""crop_seam.py <png> [lo hi]: find the darkest horizontal line between lo and hi (fractions of the height), crop everything above it,
and scale back to the original 16:9 size (cropping the sides evenly). For AI scenes that came back with a drawn seam near the top."""
import sys
from PIL import Image
p = sys.argv[1]; lo = float(sys.argv[2]) if len(sys.argv) > 2 else .15; hi = float(sys.argv[3]) if len(sys.argv) > 3 else .42
im = Image.open(p).convert('RGB'); W, H = im.size; px = im.load(); best = (0, 0)
for y in range(int(H * lo), int(H * hi)):
    d = sum(1 for x in range(0, W, 4) if sum(px[x, y]) < 250)
    if d > best[1]: best = (y, d)
top = best[0] + 10; nh = H - top; nw = int(nh * W / H); x0 = (W - nw) // 2
im.crop((x0 + 6, top, x0 + nw - 6, H)).resize((W, H), Image.LANCZOS).save(p); print(p.split('/')[-1], 'seam at', best)
