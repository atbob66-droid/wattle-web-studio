#!/bin/sh
# Rebuild site/ from build.py: restore original jpgs, regenerate HTML, optimise images, self-host fonts.
set -e
cd "$(dirname "$0")/../../.."
S=leads/karamfiles-builders-manjimup
cp $S/source/img-originals/* $S/site/images/
find $S/site/images -name '*.webp' -delete
python3 $S/source/build.py $S/site
python3 scripts/optimise_images.py $S/site | tail -1
python3 $S/source/fonts.py
python3 scripts/check_site.py $S/site | tail -1
