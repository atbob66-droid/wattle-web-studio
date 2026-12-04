#!/usr/bin/env python3
"""Zip a folder with forward-slash paths. Usage: make_zip.py <folder> <out.zip>"""
import sys
import zipfile
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(src.rglob("*")):
        if f.is_file() and not f.name.startswith("."):
            z.write(f, f.relative_to(src).as_posix())
print(f"wrote {out}")
