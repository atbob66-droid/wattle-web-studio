#!/bin/bash
# Rebuild site/ from source: copy photos (pre-sized), icons, pages, then optimise + self-host fonts.
set -e
cd "$(dirname "$0")/.."
rm -rf site; mkdir -p site/images
python3 - <<'PY'
from PIL import Image, ImageOps
for line in open("source/images.tsv"):
    src, dst, *_ = line.rstrip("\n").split("\t")
    im = ImageOps.exif_transpose(Image.open("source/orig/" + src)).convert("RGB")
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save("site/images/" + dst, quality=86)
PY
python3 source/make_icons.py
python3 source/build.py
cd ../..
python3 scripts/optimise_images.py leads/andrew-gallagher-cabinet-maker-warragul/site
python3 scripts/selfhost_fonts.py leads/andrew-gallagher-cabinet-maker-warragul/site
