#!/bin/bash
# Rebuild site/ from source: restore original images, regenerate pages, optimise, self-host fonts.
set -e
cd "$(dirname "$0")/.."
O=source/orig; I=site/images
rm -rf site/images site/fonts site/fonts.css; mkdir -p $I
while read src dst; do cp "$O/$src" "$I/$dst"; done < source/images.tsv
python3 source/make_icons.py
python3 source/build.py
cd ../..
python3 scripts/optimise_images.py leads/southern-radiators-lonsdale/site
python3 scripts/selfhost_fonts.py leads/southern-radiators-lonsdale/site
