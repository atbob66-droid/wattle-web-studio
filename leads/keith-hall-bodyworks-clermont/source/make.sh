#!/bin/sh
# Rebuild site/ from source: photos -> html -> optimise -> self-host fonts.
set -e
cd "$(dirname "$0")/.."
cp source/images-site/*.jpg site/images/
python3 source/build.py
python3 ../../scripts/optimise_images.py site
python3 ../../scripts/selfhost_fonts.py site
