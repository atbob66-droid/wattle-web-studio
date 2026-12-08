#!/bin/sh
# Rebuild site/ from source (run from repo root): images, pages, then speed passes.
set -e
L=leads/acs-interiors-airport-west
rm -rf $L/site/images && cp -r $L/source/images-jpg $L/site/images
python3 $L/source/build.py
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
