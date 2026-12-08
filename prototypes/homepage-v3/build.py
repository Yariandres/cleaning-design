#!/usr/bin/env python3
"""Build the homepage v3 packages reference. Run: python3 prototypes/homepage-v3/build.py"""
import pathlib, re
here = pathlib.Path(__file__).parent
F = "../stroller/fonts/"
def nb(s): return re.sub(r"(?<![^\s ])([uwizaoUWIZAO]) ", lambda m: m[1] + " ", s)
def icon(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
check = icon('<path d="M20 6 9 17l-5-5"/>'); msg = icon('<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>')
K = [("Przed narodzinami","Nowy Członek Rodziny","Gdy w domu pojawi się maluch.",319,350,["Materac dwuosobowy","Wózek 2w1","Fotelik samochodowy"],False),
     ("Dla całej rodziny","Rodzinny","Kanapa i rzeczy malucha za jednym razem.",339,380,["Kanapa 3-osobowa","Wózek 2w1","Fotelik samochodowy"],True),
     ("Dla kierowców","Auto i Maluch","Gdy wózek i fotelik jeżdżą z Tobą autem.",409,460,["Tapicerka auta (5 miejsc)","Wózek 2w1","Fotelik samochodowy"],False)]
def card(tag,name,line,price,was,items,hi,show_was=True,show_tag=True):
    save = f'<p class="pk-save"><s><span class="sr-only">Osobno: </span>osobno {was} zł</s><span class="pk-chip">Oszczędzasz {was-price} zł</span></p>' if show_was else ""
    t = f'<p class="pk-tag">{tag}</p>' if show_tag else ""
    li = "".join(f"<li>{check}{i}</li>" for i in items)
    return f'''<li class="pk-card{' is-hi' if hi else ''}"><div>{t}<h3 class="pk-name">{name}</h3><p class="pk-for">{nb(line)}</p></div>
<div><p class="pk-price"><b>{price}</b><span>zł</span></p>{save}</div>
<ul class="pk-list"><p>W pakiecie:</p>{li}</ul>
<span data-nosnippet class="contents"><a class="pk-btn" href="https://wa.me/48736369704?text=" data-cta="whatsapp" data-cta-pos="packages">{msg}Zamów na WhatsApp<span class="sr-only">: pakiet {name}</span></a></span></li>'''
def page(**kw):
    face = lambda fam, file, rng: f'@font-face{{font-family:"{fam}";src:url({F}{file}) format("woff2");font-weight:200 900;unicode-range:{rng}}}'
    fonts = "".join(face(fam, f"{k}-{s}-wght-normal.woff2", r) for fam, k in (("Figtree","figtree"),("Bricolage","bricolage-grotesque")) for s, r in (("latin","U+0000-00FF,U+2013-2014,U+201E,U+201D"),("latin-ext","U+0100-024F")))
    base = """*{box-sizing:border-box;margin:0;padding:0}body{font:400 1rem/1.55 Figtree,sans-serif;background:#F5FAF8;color:#304D47}
h2{font-family:Bricolage,sans-serif;font-weight:800;color:#12302B;font-size:clamp(1.85rem,3.6vw,2.75rem);line-height:1.1}
.nw-home{--n100:#E3F2EC;--n500:#4E6B65;--n700:#304D47;--n900:#12302B;--p100:#D7F3E6;--p200:#A0E2CD;--p500:#0E6E5C;--p800:#09342C;--p900:#06231D;--s300:#FFD45C;--s950:#3A2A00;--border:#CFE3DB;--text-muted:#4E6B65;--body:Figtree,sans-serif;--display:Bricolage,sans-serif}
.c{width:100%;max-width:70rem;margin-inline:auto;padding-inline:16px}@media(min-width:1152px){.c{max-width:calc(70rem + 32px)}}
section{padding-block:clamp(56px,8vw,96px)}.eyebrow{font:700 .8125rem/1 Figtree;letter-spacing:.08em;text-transform:uppercase;color:var(--p500)}
.lede{font-size:1.0625rem;color:#304D47;max-width:620px;text-wrap:balance}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}.contents{display:contents}
a:focus-visible{outline:3px solid #12302B;outline-offset:3px}"""
    cards = "".join(card(*k, **kw) for k in K)
    return f"""<!doctype html><html lang="pl-PL"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Nowiutko — pakiety v3 (wzorzec)</title><style>{fonts}{base}{(here/"packages.css").read_text()}</style></head><body class="nw-home">
<section class="pk" id="pakiety"><div class="c"><div class="pk-head"><p class="eyebrow">Pakiety</p><h2>{nb("Kilka rzeczy, jedna wizyta")}</h2>
<p class="lede">{nb("Pierzemy wszystko za jednym przyjazdem, więc płacisz mniej niż osobno.")}</p></div>
<ul class="pk-grid">{cards}</ul><p class="pk-note">{nb("Ceny brutto. Pakiet zamówisz na WhatsApp albo telefonicznie.")}</p></div></section></body></html>"""
(here/"index.html").write_text(page())
(here/"state-no-was-price.html").write_text(page(show_was=False, show_tag=False))
