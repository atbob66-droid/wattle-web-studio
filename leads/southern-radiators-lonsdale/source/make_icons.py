"""Favicons (SR monogram, cyan on black) + og-image + logo copy."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = Path(__file__).resolve().parent.parent
O, S = B / "source/orig", B / "site"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def mono(size):
    im = Image.new("RGB", (size, size), (12, 16, 19)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(F, int(size * .46))
    d.text((size / 2, size * .47), "SR", font=f, fill=(43, 196, 240), anchor="mm")
    bar = max(2, size // 12)
    for i, c in enumerate([(43, 196, 240), (242, 184, 75), (210, 56, 43)]):
        d.rectangle([i * size / 3, size - bar, (i + 1) * size / 3, size], fill=c)
    return im
mono(180).save(S / "apple-touch-icon.png"); mono(64).resize((32, 32), Image.LANCZOS).save(S / "favicon.png")
logo = Image.open(O / "logo.jpg").convert("RGB"); logo.save(S / "images/logo.jpg", quality=90)
og = Image.new("RGB", (1200, 630), (12, 16, 19)); d = ImageDraw.Draw(og)
for x in range(0, 1200, 7): d.line([(x, 0), (x, 630)], fill=(20, 26, 30))
ph = Image.open(O / "IMG_0681.jpg").convert("RGB").resize((620, 463), Image.LANCZOS)
og.paste(ph, (540, 84))
lg = logo.resize((470, 108), Image.LANCZOS); og.paste(lg, (40, 120))
f = ImageFont.truetype(F, 34); f2 = ImageFont.truetype(F, 26)
d.text((48, 290), "Serving the South since 1970", font=f, fill=(255, 255, 255))
d.text((48, 345), "Lonsdale SA", font=f2, fill=(201, 208, 214))
d.text((48, 440), "08 8382 2052", font=ImageFont.truetype(F, 44), fill=(43, 196, 240))
for i, c in enumerate([(43, 196, 240), (242, 184, 75), (210, 56, 43)]):
    d.rectangle([i * 400, 618, (i + 1) * 400, 630], fill=c)
og.save(S / "images/og-image.jpg", quality=85)
