#!/bin/bash
# Rebuild site pages from source/build.py with fresh images, then optimise.
set -e
cd "$(dirname "$0")/.."
rm -rf site/images && mkdir site/images && cp source/images-orig/* site/images/
python3 source/build.py
cd ../..
python3 scripts/optimise_images.py leads/trophy-choice-oconnor/site
python3 scripts/selfhost_fonts.py leads/trophy-choice-oconnor/site
