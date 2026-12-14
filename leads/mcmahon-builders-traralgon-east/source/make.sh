#!/bin/sh
# Rebuild site/ from source: originals -> html -> optimise images -> self-host fonts.
set -e
cd "$(dirname "$0")/.."
rm -rf site/images && mkdir site/images
cp -r source/images-site/. site/images/
python3 source/build.py
python3 ../../scripts/optimise_images.py site
python3 ../../scripts/selfhost_fonts.py site
