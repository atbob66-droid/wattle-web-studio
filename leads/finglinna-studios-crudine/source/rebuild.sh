#!/bin/sh
# Regenerate pages + images, then re-run the speed scripts (they edit the HTML in place). Run from repo root.
set -e
L=leads/finglinna-studios-crudine
python3 $L/source/build.py $L
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
python3 scripts/check_site.py $L/site
