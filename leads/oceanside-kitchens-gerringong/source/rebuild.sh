#!/bin/sh
# Rebuild site/ from build.py, then speed passes, preview and screenshots. Run from repo root.
set -e
L=leads/oceanside-kitchens-gerringong
python3 $L/source/build.py
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
python3 scripts/check_site.py $L/site
python3 scripts/make_preview.py $L "Oceanside Kitchens & Joinery"
node scripts/screenshot.mjs $L/preview
