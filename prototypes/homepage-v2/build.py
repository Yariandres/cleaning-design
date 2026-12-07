#!/usr/bin/env python3
"""Build the homepage v2 services reference. Run: python3 prototypes/homepage-v2/build.py"""
import pathlib, re
here = pathlib.Path(__file__).parent
F = "../stroller/fonts/"
def nb(s): return re.sub(r"(?<![^\s ])([uwizaoUWIZAO]) ", lambda m: m[1] + " ", s)
def icon(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
I = {
 "baby": '<path d="M9 12h.01M15 12h.01M10 16c.5.3 1.2.5 2 .5s1.5-.2 2-.5"/><path d="M19 6.3a9 9 0 0 1 1.8 3.9 2 2 0 0 1 0 3.6 9 9 0 0 1-17.6 0 2 2 0 0 1 0-3.6A9 9 0 0 1 12 3c2 0 3.5 1.1 3.5 2.5s-.9 2.5-2 2.5c-.8 0-1.5-.4-1.5-1"/>',
 "sofa": '<path d="M20 9V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v3"/><path d="M2 16a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-5a2 2 0 0 0-4 0v1.5a.5.5 0 0 1-.5.5h-11a.5.5 0 0 1-.5-.5V11a2 2 0 0 0-4 0z"/><path d="M4 18v2M20 18v2M12 4v9"/>',
 "bed-double": '<path d="M2 20v-8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v8M4 10V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v4M12 4v6M2 18h20"/>',
 "layout-grid": '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>',
 "car": '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
 "msg": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>', "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>'}
S = [("sofa","Kanapy, narożniki i fotele","Goście na Święta? Kanapa gotowa, zanim przyjadą.","90 zł","#D7F3E6","sofa",True),
     ("mattress","Materace","Cudzy materac? Odświeżymy go u Ciebie.","100 zł","#EEF8F4","bed-double",False),
     ("rug","Dywany","Pierzemy na miejscu, bez wynoszenia.","18 zł/m²","#D7F3E6","layout-grid",False),
     ("car","Wnętrza aut","Tapicerka auta jak nowa, pod Twoim domem.","80 zł","#E3F2EC","car",False)]
def row(k,name,pr,price,tint,ic,season,season_on):
    badge = '<span class="sv-season">Teraz w sezonie</span>' if season and season_on else ""
    return f'''<li class="sv-tile sv-row" style="--tint:{tint}"><div class="sv-ph" aria-hidden="true">{icon(I[ic])}</div>
<div class="sv-body">{badge}<h3 class="sv-title">{name}</h3><p class="sv-promise">{nb(pr)}</p>
<p class="sv-price"><small>od</small>{price}</p>
<span data-nosnippet class="contents"><a class="sv-wa" href="https://wa.me/48736369704?text=" data-cta="whatsapp" data-cta-pos="services"><span class="sr-only">{name} — </span>{icon(I["msg"])}Wycena na WhatsApp</a></span></div></li>'''
def page(season_on=True):
    face = lambda fam, file, rng: f'@font-face{{font-family:"{fam}";src:url({F}{file}) format("woff2");font-weight:200 900;unicode-range:{rng}}}'
    fonts = "".join(face(fam, f"{k}-{s}-wght-normal.woff2", r) for fam, k in (("Figtree","figtree"),("Bricolage","bricolage-grotesque")) for s, r in (("latin","U+0000-00FF,U+2013-2014,U+201E,U+201D,U+00B2"),("latin-ext","U+0100-024F")))
    base = """*{box-sizing:border-box;margin:0;padding:0}body{font:400 1rem/1.55 Figtree,sans-serif;background:#F5FAF8;color:#304D47}
h2{font-family:Bricolage,sans-serif;font-weight:800;color:#12302B;font-size:clamp(1.85rem,3.6vw,2.75rem);line-height:1.1}a{color:inherit}
.nw-home{--p500:#0E6E5C;--p700:#0B473B;--s100:#FFF1C9;--s300:#FFD45C;--s950:#3A2A00;--n500:#4E6B65;--n700:#304D47;--n900:#12302B;--border:#CFE3DB;--text-muted:#4E6B65;--r-xl:22px;--body:Figtree,sans-serif;--display:Bricolage,sans-serif}
.c{width:100%;max-width:70rem;margin-inline:auto;padding-inline:16px}@media(min-width:1152px){.c{max-width:calc(70rem + 32px)}}
section{padding-block:clamp(56px,8vw,96px)}.eyebrow{font:700 .8125rem/1 Figtree;letter-spacing:.08em;text-transform:uppercase;color:var(--p500)}
.head{display:grid;gap:12px;margin-bottom:clamp(24px,4vw,48px)}.lede{font-size:1.0625rem;color:#304D47;max-width:640px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}.contents{display:contents}
a:focus-visible{outline:3px solid #12302B;outline-offset:3px}"""
    feat = f'''<li class="sv-tile sv-feat"><div class="sv-ph" aria-hidden="true">{icon(I["baby"])}</div>
<h3 class="sv-title"><a href="/poznan/pranie-wozkow-i-fotelikow">Pranie wózków i fotelików</a></h3>
<p class="sv-promise">{nb("Bezpieczne środki dla niemowląt. Wózek gotowy na popołudniowy spacer.")}</p>
<div class="sv-foot"><p class="sv-price"><small>od</small>90 zł</p><span class="sv-more" aria-hidden="true">Cennik i szczegóły {icon(I["arrow"])}</span></div></li>'''
    rows = "".join(row(*s, season_on) for s in S)
    return f"""<!doctype html><html lang="pl-PL"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Nowiutko — usługi v2 (wzorzec)</title><style>{fonts}{base}{(here/"services.css").read_text()}</style></head><body class="nw-home">
<section id="uslugi"><div class="c"><div class="head"><p class="eyebrow">Usługi</p><h2>Co mamy wyczyścić?</h2>
<p class="lede">{nb("Wybierz, co chcesz odświeżyć. Cenę podajemy ze zdjęć, zanim przyjedziemy.")}</p></div>
<ul class="sv-grid">{feat}{rows}</ul><p class="sv-note">{nb("Ceny brutto. Dokładną cenę podamy ze zdjęć.")}</p></div></section></body></html>"""
(here/"index.html").write_text(page(True))
(here/"state-no-season.html").write_text(page(False))
