#!/bin/sh
# run from repo root: sh leads/goumas-smash-repairs-fitzroy/source/rebuild.sh
set -e
L=leads/goumas-smash-repairs-fitzroy
(cd $L && python3 source/build.py)
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
python3 scripts/check_site.py $L/site
