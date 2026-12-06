import glob,re
for f in glob.glob('site/*.html'):
    s=open(f).read()
    s=re.sub(r'(<img[^>]*?)sizes="\(max-width: 900px\) 100vw, 900px"([^>]*class="g-img")', r'\1sizes="(max-width: 640px) 46vw, (max-width: 1000px) 31vw, 280px"\2', s)
    s=re.sub(r'(<img[^>]*class="g-img"[^>]*?)sizes="\(max-width: 900px\) 100vw, 900px"', r'\1sizes="(max-width: 640px) 46vw, (max-width: 1000px) 31vw, 280px"', s)
    open(f,'w').write(s)
import os
p='site/fonts.css'
if os.path.exists(p):
    c=open(p).read()
    for w in ('600','700'):
        f=f'site/fonts/work-sans-{w}-normal-latin.woff2'
        c=c.replace(f'fonts/work-sans-{w}-normal-latin.woff2','fonts/work-sans-400-normal-latin.woff2')
        if os.path.exists(f): os.remove(f)
    open(p,'w').write(c)
