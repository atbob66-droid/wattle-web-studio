"""Self-host fonts (Google now serves /l/font?kit= URLs that scripts/selfhost_fonts.py doesn't match)."""
import sys, re, pathlib
sys.path.insert(0, 'scripts'); import selfhost_fonts as s
site = pathlib.Path('leads/karamfiles-builders-manjimup/site')
u = 'https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=Source+Serif+4:wght@400;600&display=swap'
c = s.get(u).decode(); out = []; seen = {}
(site / 'fonts').mkdir(exist_ok=True)
for t, sub in re.findall(r'(/\* ([\w-]+) \*/\s*@font-face\s*\{[^}]+\})', c):
    if sub != 'latin': continue
    url = re.search(r'url\(([^)]+)\)', t).group(1)
    fam = re.search(r"font-family:\s*'([^']+)'", t).group(1)
    if url not in seen:
        name = f"{re.sub(r'[^a-z0-9]+', '-', fam.lower())}-latin.woff2"
        (site / 'fonts' / name).write_bytes(s.get(url)); seen[url] = name
    t = re.sub(r'src:[^;]+;', f"src: url(fonts/{seen[url]}) format('woff2');", t)
    out.append(t.strip())
(site / 'fonts.css').write_text('\n'.join(out) + '\n')
first = 'fonts/' + list(seen.values())[0]
for p in site.glob('*.html'):
    h = p.read_text()
    h = h.replace('<link rel="preconnect" href="https://fonts.googleapis.com">', '').replace('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>', '')
    h = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^"]*">', f'<link rel="preload" href="{first}" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="fonts.css">', h)
    p.write_text(h)
print('fonts self-hosted:', ', '.join(seen.values()))
