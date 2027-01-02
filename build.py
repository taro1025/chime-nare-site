#!/usr/bin/env python3
"""ピンポンへいきの公開ページ（ja と en）を書き出す。python3 build.py"""
import html
import json
import os

BASE = "https://taro1025.github.io/chime-nare-site/"
MAIL = "rintaro.sakino@process-craft-ai.com"
UPDATED = {"ja": "2026年12月28日", "en": "December 28, 2026"}
NAME = {"ja": "ピンポンへいき", "en": "Pinpon Heiki"}
STYLE = """
:root{--ground:#F3EEE3;--ink:#1E2A3F;--soft:#5B6578;--card:#E8E1D2;--brass:#A8791A}
@media (prefers-color-scheme:dark){:root{--ground:#1E2A3F;--ink:#F3EEE3;--soft:#B9B4A8;--card:#283650;--brass:#D9A93B}}
*{box-sizing:border-box}body{margin:0;background:var(--ground);color:var(--ink);font-family:-apple-system,"Hiragino Sans","Hiragino Kaku Gothic ProN",sans-serif;line-height:1.8}
main{max-width:720px;margin:0 auto;padding:32px 20px 64px}header{display:flex;align-items:center;gap:14px;margin-bottom:28px}
header img{width:56px;height:56px;border-radius:13px}header a{color:var(--ink);text-decoration:none;font-weight:700;font-size:1.15rem}
h1{font-size:1.7rem;line-height:1.4;margin:.2em 0 .6em}h2{font-size:1.15rem;margin:2em 0 .4em}a{color:var(--brass)}
.lead{font-size:1.1rem}.card{background:var(--card);border-radius:16px;padding:18px 20px;margin:14px 0}
.muted{color:var(--soft);font-size:.92rem}nav.foot{margin-top:48px;display:flex;flex-wrap:wrap;gap:18px;font-size:.92rem}
.hero{width:100%;max-width:320px;display:block;margin:24px auto;border-radius:28px}
"""


def head(lang, page, title, desc):
    url = BASE + ("" if lang == "ja" else "en/") + ("" if page == "index" else f"{page}.html")
    root = "" if lang == "ja" else "../"
    alt = BASE + ("en/" if lang == "ja" else "") + ("" if page == "index" else f"{page}.html")
    ld = schema(lang) if page == "index" else ""
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{'en' if lang == 'ja' else 'ja'}" href="{alt}">
<meta property="og:site_name" content="{NAME[lang]}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}icon-512.png">
<link rel="icon" href="{root}favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" href="{root}icon-192.png" sizes="192x192">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<style>{STYLE}</style>{ld}
</head><body><main>
<header><img src="{root}icon-192.png" alt=""><a href="{root}{'' if lang == 'ja' else 'en/'}">{NAME[lang]}</a></header>
"""


def schema(lang):
    data = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": NAME[lang],
         "alternateName": ["ピンポンへいき", "ぴんぽんへいき", "Pinpon Heiki", "Pinpon Heiki: Doorbell Calm"],
         "url": BASE},
        {"@context": "https://schema.org", "@type": "MobileApplication", "name": NAME[lang],
         "operatingSystem": "iOS", "applicationCategory": "LifestyleApplication",
         "downloadUrl": "https://apps.apple.com/app/id6855335150",
         "url": BASE, "image": BASE + "icon-512.png",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"}},
    ]
    return "\n<script type=\"application/ld+json\">" + json.dumps(data, ensure_ascii=False) + "</script>"


def foot(lang):
    root = "" if lang == "ja" else ""
    labels = {"ja": ("トップ", "サポート", "プライバシーポリシー", "利用規約", "English", "en/"),
              "en": ("Home", "Support", "Privacy Policy", "Terms of Use", "日本語", "../")}[lang]
    return f"""<nav class="foot"><a href="./">{labels[0]}</a><a href="support.html">{labels[1]}</a>
<a href="privacy.html">{labels[2]}</a><a href="terms.html">{labels[3]}</a><a href="{labels[5]}">{labels[4]}</a></nav>
<p class="muted">© 2026 Process Craft AI</p></main></body></html>
"""


def write(lang, page, title, desc, body):
    path = page + ".html" if lang == "ja" else os.path.join("en", page + ".html")
    with open(path, "w") as f:
        f.write(head(lang, page, title, desc) + body + foot(lang))


from pages import PAGES  # noqa: E402

if __name__ == "__main__":
    for (lang, page), (title, desc, body) in PAGES.items():
        write(lang, page, title, desc, body)
    urls = [BASE + ("" if l == "ja" else "en/") + ("" if p == "index" else f"{p}.html") for l, p in PAGES]
    with open("sitemap.xml", "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.writelines(f"  <url><loc>{u}</loc><lastmod>2026-12-28</lastmod></url>\n" for u in urls)
        f.write("</urlset>\n")
    with open("robots.txt", "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    print("\n".join(urls))
