"""Favicons (AG monogram, off-white on charcoal with an oak shadow line) + og-image."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
B = Path(__file__).resolve().parent.parent
O, S = B / "source/orig", B / "site"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INK, PAPER, OAK = (31, 33, 36), (246, 243, 238), (196, 150, 98)
def mono(size):
    im = Image.new("RGB", (size, size), INK); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(SERIF, int(size * .44))
    d.text((size / 2, size * .45), "AG", font=f, fill=PAPER, anchor="mm")
    t = max(2, size // 14)
    d.rectangle([size * .18, size * .76, size * .82, size * .76 + t], fill=OAK)
    return im
mono(180).save(S / "apple-touch-icon.png"); mono(96).resize((32, 32), Image.LANCZOS).save(S / "favicon.png")
og = Image.new("RGB", (1200, 630), PAPER); d = ImageDraw.Draw(og)
ph = ImageOps.fit(Image.open(O / "kitchens/WEB_024-1.jpg").convert("RGB"), (640, 630), Image.LANCZOS)
og.paste(ph, (560, 0))
d.text((56, 150), "Andrew Gallagher", font=ImageFont.truetype(SERIF, 50), fill=INK)
d.text((56, 220), "CABINET MAKER  ·  WARRAGUL", font=ImageFont.truetype(SANS, 22), fill=(138, 90, 43))
d.rectangle([56, 278, 300, 284], fill=OAK)
f = ImageFont.truetype(SANS, 28)
for i, line in enumerate(["Kitchens, bathrooms, laundries", "and robes, made in Warragul", "for over 30 years."]):
    d.text((56, 320 + i * 42), line, font=f, fill=INK)
d.text((56, 500), "(03) 5623 6637", font=ImageFont.truetype(SANS, 38), fill=(138, 90, 43))
og.save(S / "images/og-image.jpg", quality=85)
