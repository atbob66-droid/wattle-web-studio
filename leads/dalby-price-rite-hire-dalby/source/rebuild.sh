#!/bin/sh
# Rebuild site/ from source (run from repo root): sh leads/dalby-price-rite-hire-dalby/source/rebuild.sh
set -e
L=leads/dalby-price-rite-hire-dalby
rm -rf $L/site/images && mkdir -p $L/site/images && cp $L/source/img/* $L/site/images/
python3 $L/source/build.py $L/site
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
python3 scripts/check_site.py $L/site
