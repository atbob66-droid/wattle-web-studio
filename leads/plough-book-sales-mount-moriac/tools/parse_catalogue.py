#!/usr/bin/env python3
"""Parse Plough Book Sales' generated catalogue pages into catalogue.json."""
import re, html, json, sys
from pathlib import Path
RAW = Path(__file__).resolve().parent.parent / "raw"

def clean(s):
    s = re.sub(r'<[^>]+>', '', s); s = html.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()

def parse_li(li):
    it = {}
    m = re.match(r'\s*<a name="(\d+)"></a>\s*', li)
    if m: it["code"] = m.group(1); li = li[m.end():]
    det = re.search(r'href="(\d+)\.htm"', li)
    img = re.search(r'href="(images/[^"]+)"', li)
    if det: it["details"] = det.group(1) + ".htm"
    if img: it["cover"] = img.group(1)
    subj = re.findall(r'href="(\d+)\.htm#\d+">([^<]*)</a>', li)
    if subj: it["subjects"] = [[a, html.unescape(b)] for a, b in subj]
    li = re.split(r'<br>|, listed under subjects', li, maxsplit=1)[0]
    m2 = re.match(r'\s*(\d{6}) ', li)
    if m2 and 'code' not in it: it['code'] = m2.group(1)
    stock = re.search(r'<font color="red">,?\s*([^<]*)</font>', li)
    if stock: it["stock"] = clean(stock.group(1)).strip(', ')
    li = re.sub(r'<font color="red">.*?</font>', '', li)
    bolds = [clean(b).strip(', ') for b in re.findall(r'<b>(.*?)</b>', li)]
    price = [b for b in bolds if b.startswith('$') or 'Application' in b]
    flags = [b for b in bolds if b not in price and b]
    if price: it["price"] = price[0]
    if flags: it["flags"] = flags
    text = clean(re.sub(r'<b>.*?</b>', '', li)).rstrip(', ').strip()
    if it.get("code") and text.startswith(it["code"]): text = text[len(it["code"]):].strip()
    it["title"] = text
    return it

def parse_flat(path):
    s = path.read_text(encoding="latin-1", errors="ignore")
    body = s.split('</form>',1)[-1]
    items = [parse_li(li) for li in re.findall(r'<li>(.*?)</li>', body, re.S)]
    return [i for i in items if i.get("title")]

def parse_page(path):
    s = path.read_text(encoding="latin-1", errors="ignore")
    title = clean(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).replace("Plough Book Sales: ", "")
    upd = re.search(r'last updated.*?(\d+)<sup>\w+</sup> of (\w+ \d{4})', s)
    sections = []
    for m in re.finditer(r'<h2>(.*?)</h2>\s*<ul>(.*?)</ul>', s, re.S):
        name = clean(m.group(1))
        items = [parse_li(li) for li in re.findall(r'<li>(.*?)</li>', m.group(2), re.S)]
        sections.append({"name": name, "items": [i for i in items if i.get("title")]})
    kw = re.search(r'name="keywords" content="books, ([^"]*)"', s)
    return {"title": title, "keywords": html.unescape(kw.group(1)) if kw else title,
            "updated": f"{upd.group(1)} {upd.group(2)}" if upd else "", "sections": sections}

if __name__ == "__main__":
    contents = (RAW / "contents.htm").read_text(encoding="latin-1", errors="ignore")
    subjects = []
    for num, label in re.findall(r'href="(\d+)\.htm">([^<]*)</a>', contents):
        p = parse_page(RAW / "cat" / f"{num}.htm")
        p["num"] = num; p["label"] = html.unescape(label)
        subjects.append(p)
    rem = parse_flat(RAW / "deleted.htm")
    new = parse_flat(RAW / "whatsnew.htm")
    out = {"subjects": subjects, "remainders": rem, "whatsnew": new}
    Path(RAW.parent / "source" / "catalogue.json").write_text(json.dumps(out, ensure_ascii=False))
    n = sum(len(sec["items"]) for p in subjects for sec in p["sections"])
    print(len(subjects), "subjects", n, "items; remainders", len(rem), "new", len(new))
    for p in subjects[:3]: print(p["num"], p["title"], p["updated"], [(s["name"], len(s["items"])) for s in p["sections"]])
    print(json.dumps(subjects[0]["sections"][1]["items"][:3], indent=1)); print(rem[:2], new[:2])
