#!/bin/sh
# Rebuild site/ from source: ./source/make.sh (run from repo root)
set -e
L=leads/hair-journey-palmerston
rm -f $L/site/images/salon-*.webp
cp $L/source/assets/salon-*.jpg $L/site/images/
python3 $L/source/build.py
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
# hero shown as a circle (cover-cropped 4:3), so it needs a wider source than its box
sed -i 's|sizes="(max-width: 900px) 100vw, 900px" fetchpriority="high"|sizes="(max-width: 899px) 112vw, 700px" fetchpriority="high"|' $L/site/index.html
python3 scripts/check_site.py $L/site
