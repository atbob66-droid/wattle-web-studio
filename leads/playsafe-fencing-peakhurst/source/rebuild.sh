#!/bin/sh
# rebuild pipeline (run from the lead folder)
set -e
python3 source/build.py
python3 ../../scripts/optimise_images.py site | tail -1
python3 ../../scripts/selfhost_fonts.py site | tail -1
python3 ../../scripts/check_site.py site
python3 ../../scripts/make_preview.py . "Playsafe Fencing" | tail -1
node ../../scripts/screenshot.mjs preview 2>&1 | tail -6
