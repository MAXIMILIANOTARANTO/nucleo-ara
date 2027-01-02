#!/usr/bin/env python3
"""Minimal structural validation of generated image file."""
import sys
from pathlib import Path
try:
    from PIL import Image
except ImportError:
    print("NEED_PIL"); sys.exit(2)
p = Path(sys.argv[1]) if len(sys.argv)>1 else None
if not p or not p.exists():
    print("MISSING"); sys.exit(1)
im = Image.open(p)
w,h = im.size
ok = w>=512 and h>=512 and im.mode in ("RGB","RGBA")
print(f"{'PASS' if ok else 'FAIL'} {p.name} {w}x{h} {im.mode}")
sys.exit(0 if ok else 1)
