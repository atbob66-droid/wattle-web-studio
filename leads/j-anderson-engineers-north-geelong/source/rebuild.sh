#!/bin/sh
# Regenerate pages, then re-run the speed scripts (they edit the HTML in place).
set -e
L=leads/j-anderson-engineers-north-geelong
rm -rf $L/site/images && mkdir -p $L/site/images
cp $L/source/originals/* $L/site/images/
python3 $L/source/build.py $L/site
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
python3 scripts/check_site.py $L/site
