#!/bin/sh
# Juno: regenerate site/ pages, then re-run the speed scripts and preview
set -e
cd "$(dirname "$0")/.."
python3 source/build.py
python3 ../../scripts/optimise_images.py site >/dev/null
python3 ../../scripts/selfhost_fonts.py site >/dev/null
python3 ../../scripts/check_site.py site
cd ../.. && python3 scripts/make_preview.py leads/dasec-regents-park "Dasec Pty Ltd" && node scripts/screenshot.mjs leads/dasec-regents-park/preview 2>&1 | tail -4
