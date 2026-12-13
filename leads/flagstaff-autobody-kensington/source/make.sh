#!/bin/bash
# Rebuild site pages from source/build.py with fresh images, then optimise.
set -e
cd "$(dirname "$0")/.."
rm -rf site/images site/fonts site/fonts.css && mkdir site/images && cp source/images-orig/* site/images/
mv site/images/favicon.png site/images/apple-touch-icon.png site/
python3 source/build.py
cd ../..
python3 scripts/optimise_images.py leads/flagstaff-autobody-kensington/site
python3 scripts/selfhost_fonts.py leads/flagstaff-autobody-kensington/site
