#!/bin/sh
# Rebuild site/ from source (run from repo root): sh leads/rural-wrecking-co-inverell/source/rebuild.sh
set -e
L=leads/rural-wrecking-co-inverell
rm -rf $L/site && mkdir -p $L/site/images && cp $L/source/img/* $L/site/images/
python3 $L/source/build.py $L/site
cp $L/source/favicon.png $L/source/apple-touch-icon.png $L/site/
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
python3 scripts/check_site.py $L/site
