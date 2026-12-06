#!/bin/sh
# Regenerate site/ from source (restores original jpgs, then re-optimises). Run from lead folder.
set -e
rm -rf site/images && cp -r source/originals/images site/images
python3 source/build_site.py
python3 ../../scripts/optimise_images.py site
python3 ../../scripts/selfhost_fonts.py site
python3 source/postfix.py
