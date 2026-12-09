#!/bin/sh
# full rebuild: images -> html -> optimise -> fonts -> check
set -e
cd "$(dirname "$0")/../../.."
L=leads/blackman-gallery-clare
find $L/site/images -name '*.webp' -delete
python3 $L/source/prep_images.py
python3 $L/source/build.py
python3 scripts/optimise_images.py $L/site | tail -1
sed -i "s| loading=\"lazy\" src=\"images/blackman-mark| src=\"images/blackman-mark|" $L/site/*.html
python3 scripts/selfhost_fonts.py $L/site | tail -1
python3 scripts/check_site.py $L/site
