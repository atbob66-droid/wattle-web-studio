#!/usr/bin/env python3
"""Recreate site/images originals from source/img (run before build.py + optimise_images.py)."""
from pathlib import Path
from PIL import Image
L = Path(__file__).resolve().parent.parent
S, D = L / "source/img", L / "site/images"
D.mkdir(parents=True, exist_ok=True)
Image.open(S / "header.jpg").convert("RGB").crop((322, 22, 1280, 378)).save(D / "gallery-interior.jpg", quality=88)
m = {'Blackman-Gallery-1.jpg':'gallery-shopfront.jpg','Blackman-Gallery-2.jpg':'gallery-gate.jpg','Blackman-Gallery-13.jpg':'frame-mouldings.jpg','workshop.jpg':'framing-workshop.jpg','lake-torrens.jpg':'adelaide-riverbank-print.jpg','noarlunga-jetty.jpg':'noarlunga-jetty-panorama.jpg','stamp-enlargement.jpg':'stamp-enlargement.jpg','colourful-buildings.jpg':'framed-colourful-buildings.jpg','orange-daisies.jpg':'framed-orange-daisies.jpg','purple-red-green.jpg':'framed-purple-red-green.jpg','seagulls.jpg':'framed-seagulls.jpg','sydney-opera-house.jpg':'framed-opera-house.jpg','yellow-olive-purple.jpg':'framed-yellow-olive-purple.jpg','001.jpg':'restore-portrait-before.jpg','002.jpg':'restore-portrait-after.jpg','003.jpg':'restore-train-before.jpg','004.jpg':'restore-train-after.jpg','005.jpg':'restore-street-before.jpg','006.jpg':'restore-street-after.jpg','007.jpg':'restore-wedding-before.jpg','008.jpg':'restore-wedding-after.jpg'}
for a, b in m.items():
    Image.open(S / a).convert("RGB").save(D / b, quality=86)
lg = Image.open(S / "favicon.png").convert("RGBA")
p, k = lg.crop((0, 12, 234, 110)), lg.crop((0, 140, 234, 238))
mk = Image.new("RGBA", (234, 206), (255, 255, 255, 255)); mk.paste(p, (0, 0)); mk.paste(k, (0, 108))
bb = Image.eval(mk.convert("L"), lambda v: 255 - v).getbbox()
mk.crop((bb[0] - 4, 0, bb[2] + 4, 206)).save(D / "blackman-mark.png")
print("images prepared")
