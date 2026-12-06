#!/bin/sh
# Rebuild site/ from source (run from repo root): sh leads/rural-wrecking-co-inverell/source/rebuild.sh
set -e
L=leads/rural-wrecking-co-inverell
rm -rf $L/site && mkdir -p $L/site/images && cp $L/source/img/* $L/site/images/
python3 $L/source/build.py $L/site
cp $L/source/favicon.png $L/source/apple-touch-icon.png $L/site/
python3 scripts/optimise_images.py $L/site
python3 scripts/selfhost_fonts.py $L/site
python3 scripts/check_site.py $L/site
# hero is full-bleed: let browsers pick the 1600px file on desktop
python3 - "$L/site/index.html" <<'PY'
import re,sys
p=sys.argv[1]; t=open(p).read()
t=re.sub(r'<img [^>]*class="hero-img"[^>]*>', lambda m: re.sub(r'sizes="[^"]*"', 'sizes="(max-width: 600px) 400px, 100vw"', m.group(0)), t, count=1)
open(p,'w').write(t)
PY
# Public Sans is a variable font: Google serves the same file 3 times. Use one face for 400-700.
python3 - "$L/site" <<'PY'
import re,sys,os
d=sys.argv[1]; p=d+'/fonts.css'; t=open(p).read()
t=re.sub(r"/\* latin \*/\n@font-face \{\n  font-family: 'Public Sans';[^}]*font-weight: (600|700);[^}]*\}\n?", "", t)
t=t.replace("font-weight: 400;\n  font-display: swap;\n  src: url(fonts/public-sans","font-weight: 400 700;\n  font-display: swap;\n  src: url(fonts/public-sans")
open(p,'w').write(t)
for w in ('600','700'):
    f=f'{d}/fonts/public-sans-{w}-normal-latin.woff2'
    if os.path.exists(f): os.remove(f)
PY
python3 scripts/check_site.py $L/site
