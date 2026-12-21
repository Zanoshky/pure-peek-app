#!/usr/bin/env python3
"""Adds the search head to every guide page in docs/ and writes docs/sitemap.xml. Safe to run again.
It sets on every page: canonical, og:url, og:type, og:image. On the home page it also sets the title, the
description, og:title, og:description and the SoftwareApplication JSON-LD. Run it after every build."""
import json, re
from pathlib import Path

D = Path(__file__).parent / "docs"
BASE = 'https://zanoshky.github.io/pure-peek-app/'
HOME = "index.html"
HOME_TITLE = 'Pure Peek: offline file viewer for Android (PDF, CSV, photos, archives)'
HOME_DESC = 'Pure Peek is an offline file viewer for Android 10 and up. It opens PDF, photos, CSV, Excel, books, code and archives. No internet permission, no ads.'
OG_IMAGE = 'https://zanoshky.github.io/pure-peek-app/img/og.png'
LD = {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'Pure Peek', 'operatingSystem': 'Android 10 or later', 'applicationCategory': 'ProductivityApplication', 'description': 'An offline file viewer for Android. It opens PDF, photos, CSV, Excel, books, code and archives. Viewing is free. Pro is one optional payment for tools. No ads, no internet permission.', 'url': 'https://play.google.com/store/apps/details?id=com.zanoshky.purepeek', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR', 'description': 'Viewing is free. Pro and Insider are optional paid extras.'}, 'publisher': {'@type': 'Person', 'name': 'Marko Zanoški', 'url': 'https://zanoski.com'}}


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


pages = sorted(p.name for p in D.glob("*.html"))
for name in pages:
    f = D / name
    h = f.read_text()
    url = BASE + ("" if name == HOME else name)
    for pat in (r'<link rel="canonical"[^>]*>\n?', r'<meta property="og:(?:url|type|image)"[^>]*>\n?', r'<script type="application/ld\+json">.*?</script>\n?'):
        h = re.sub(pat, "", h, flags=re.S)
    if name == HOME:
        h = re.sub(r"<title>.*?</title>", f"<title>{esc(HOME_TITLE)}</title>", h, count=1, flags=re.S)
        h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(HOME_DESC)}">', h, count=1)
        h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(HOME_TITLE)}">', h, count=1)
        h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(HOME_DESC)}">', h, count=1)
    add = f'<meta property="og:url" content="{url}">\n<meta property="og:type" content="website">\n<meta property="og:image" content="{OG_IMAGE}">\n'
    h, n = re.subn(r'(<meta property="og:description" content="[^"]*">\n)', lambda m: m.group(1) + add, h, count=1)
    if not n:
        raise SystemExit(f"{name}: no og:description to anchor on")
    h, n = re.subn(r'(<meta name="description" content="[^"]*">\n)', lambda m: m.group(1) + f'<link rel="canonical" href="{url}">\n', h, count=1)
    if not n:
        raise SystemExit(f"{name}: no description to anchor on")
    if name == HOME:
        h = h.replace("</head>", '<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + "</script>\n</head>", 1)
    f.write_text(h)
(D / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}{'' if n == HOME else n}</loc></url>\n" for n in pages) + "</urlset>\n")
print("seo:", len(pages), "pages")
