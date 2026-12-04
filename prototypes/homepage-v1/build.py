#!/usr/bin/env python3
"""Build the homepage v1 hero reference (index.html). Run: python3 prototypes/homepage-v1/build.py"""
import pathlib, re
here = pathlib.Path(__file__).parent
A = "../../handoff/pages/homepage-v1/assets/"
F = "../stroller/fonts/"
def nb(s): return re.sub(r"(?<![^\s ])([uwizaoUWIZAO]) ", lambda m: m[1] + " ", s)
def icon(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
camera = icon('<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3z"/><circle cx="12" cy="13" r="3"/>')
phone = icon('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>')
alarm = icon('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2 2M5 3 2 6M22 6l-3-3M6.4 18.7 4 21M17.6 18.7 20 21"/>')
tag = icon('<path d="M12.6 2.6A2 2 0 0 0 11.2 2H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4z"/><circle cx="7.5" cy="7.5" r=".5" fill="currentColor"/>')
back = icon('<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>')
face = lambda fam, file, rng: f'@font-face{{font-family:"{fam}";src:url({F}{file}) format("woff2");font-weight:200 900;unicode-range:{rng}}}'
fonts = "".join(face(fam, f"{k}-{s}-wght-normal.woff2", r) for fam, k in (("Figtree","figtree"),("Bricolage","bricolage-grotesque")) for s, r in (("latin","U+0000-00FF,U+2013-2014,U+201E,U+201D"),("latin-ext","U+0100-024F")))
base = """*{box-sizing:border-box;margin:0;padding:0}body{font:400 1rem/1.55 Figtree,sans-serif;background:#F5FAF8;color:#304D47}
h1{font-family:Bricolage,sans-serif;font-weight:800}a{color:inherit;text-decoration:none}
.nw-home{--p50:#EEF8F4;--p100:#D7F3E6;--p500:#0E6E5C;--p600:#0D5A4B;--p900:#06231D;--s300:#FFD45C;--n700:#304D47;--n900:#12302B;--border:#CFE3DB;--text-muted:#4E6B65;--r-2xl:24px;--body:Figtree,sans-serif}
.c{width:100%;max-width:70rem;margin-inline:auto;padding-inline:16px}@media(min-width:1152px){.c{max-width:calc(70rem + 32px)}}
header .c{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:68px}header img{display:block;height:40px;width:auto}header .c>a{display:flex;align-items:center;min-height:44px}
.act{display:flex;align-items:center;gap:20px}.tel{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:700;color:#12302B;font-variant-numeric:tabular-nums}
svg{width:20px;height:20px;flex:none}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:12px 24px;border-radius:999px;font-weight:700;line-height:1.25}
.solid{background:var(--p500);color:#fff}.solid:hover{background:var(--p600)}.line{box-shadow:inset 0 0 0 2px #12302B;color:#12302B}
header .btn{display:none;min-height:44px;padding:8px 20px}
a:focus-visible{outline:3px solid #12302B;outline-offset:3px}
@media(min-width:900px){header .c{min-height:80px}header img{height:46px}header .btn{display:inline-flex}}
"""
cta = "https://wa.me/48736369704"
promises = [(alarm,"Przyjeżdżamy na czas."),(tag,"Płacisz tyle, ile podaliśmy ze zdjęć."),(back,"Jeśli coś wyjdzie po wyschnięciu, wracamy za darmo.")]
li = "".join(f"<li>{i}<span>{nb(t)}</span></li>" for i, t in promises)
html = f"""<!doctype html><html lang="pl-PL"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Nowiutko — hero v1 (wzorzec)</title><style>{fonts}{base}{(here/"hero.css").read_text()}</style></head>
<body class="nw-home">
<header><div class="c"><a href="#"><img src="../../handoff/brand/logo/logo.svg" alt="Nowiutko" width="355" height="100"></a>
<div class="act"><a class="tel" href="tel:+48736369704">{phone}<span>736 369 704</span></a><a class="btn solid" href="{cta}">{camera}Wyślij zdjęcia na WhatsApp</a></div></div></header>
<main>
<section class="hh"><div class="c hh-wrap">
<div>
<p class="hh-voice">{nb("Świeżo i jak nowe — bez wychodzenia z domu.")}</p>
<h1 class="hh-h1">{nb("Nowiutko — pranie tapicerki, wózków i aut u Ciebie w Poznaniu i okolicach")}</h1>
<p class="lede">{nb("Przyjeżdżamy z własnym sprzętem i pierzemy u Ciebie, na miejscu: wózki, foteliki, kanapy, materace, dywany i wnętrza aut.")}</p>
<div data-nosnippet class="hh-btns"><a class="btn solid" href="{cta}">{camera}Wyślij zdjęcia na WhatsApp</a><a class="btn line" href="tel:+48736369704">{phone}Zadzwoń: 736 369 704</a></div>
<div data-nosnippet><p class="hh-promise">{nb("2–3 zdjęcia wystarczą. Cenę podamy dziś.")}</p><p class="hh-promise hh-hours">Odpisujemy pn–pt 9:00–17:00, sob 9:00–14:00</p></div>
</div>
<div class="hv">
<div class="hv-panel"><span class="hv-sun" aria-hidden="true"></span><img class="hv-portrait" src="{A}owner-portrait-500.png" width="500" height="500" alt="Osoba prowadząca Nowiutko, uśmiechnięta, ze skrzyżowanymi rękami" fetchpriority="high"></div>
<figure class="hv-card"><img src="{A}hero-service-480x320.jpg" width="480" height="320" alt="Pranie wnętrza gondoli wózka ssawką"><figcaption>{nb("Pierzemy u Ciebie")}</figcaption></figure>
</div>
</div></section>
<div class="hp"><div class="c"><ul>{li}</ul></div></div>
</main></body></html>"""
(here/"index.html").write_text(html)
