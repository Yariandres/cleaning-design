# Copy: homepage v5

Key names are suggestions where marked *new*. `{...}` is data. Use a non-breaking space after single-letter words (u, w, i, z, a, o), except in the H1, whose line breaks follow the owner's mockup.

## Hero (`home.hero.*`)
- `eyebrow` *new* — Pranie wózków i fotelików · Poznań i okolice
- `h1` *new, replaces `name` + `h1Rest`* — Wózek, fotelik i kanapa **jak nowe** – bez wychodzenia z domu *(bold = the highlighted words)*
- `lede` *changed* — Pierzemy gondole, spacerówki, foteliki samochodowe i meble po maluchach u Ciebie w domu. Hipoalergiczne środki, foteliki według instrukcji producenta, wózek gotowy jeszcze tego samego dnia.
- `cta` *new* — Wyślij 2–3 zdjęcia – wycena dziś
- `ctaPrices` *new* — Zobacz cennik
- `ticks` *new*
  1. Gotowe tego samego dnia
  2. Dojazd gratis: {towns}
  3. Gwarancja poprawki

### Chat example (`home.hero.chat.*`, all *new*)
- `alt` — Przykładowa rozmowa o wycenie
- `name` — Nowiutko · `status` — zwykle odpowiada w kilka minut
- Left, 09:12 — Dzień dobry, gondola zrobiła się żółta od oliwki, a fotelik jest po wakacjach. Ile za całość?
- Right, two photos — gondola.jpg · fotelik.jpg
- Right, 09:16 — Dzień dobry! Wózek 2w1 ze stelażem i kołami + fotelik: {price}, dojazd do Suchego Lasu gratis.
- Right, 09:16 — Mogę jutro o 10:00. Wózek będzie gotowy na popołudniowy spacer.
- Left, 09:18 — Super, zapraszam!

## Services, steps, packages, final section, footer
Unchanged: the live keys `home.services.*`, `home.serviceList.*`, `home.steps.*`, `home.packages.*`, `home.packageList.*`, `home.final.*`, `footer.*`, `common.*`.
The sofa promise needs a new line from the SEO desk (README §10).

## Service area (`home.area.*`)
- `eyebrow` — Obszar działania · `h2` — Gdzie dojeżdżamy *(both unchanged)*
- `lede` *changed, replaces `line` + `lede`* — Poznań i powiat poznański. Napisz, gdzie mieszkasz, a potwierdzimy dojazd.
- Zones: name, fee and towns from data. Third zone: Dalej · 1,50 zł/km · Poza powiatem poznańskim. Wycenimy dojazd indywidualnie.

## FAQ (`home.faq.*`, *new*)
- `eyebrow` — Pytania i wycena *(form on)* / Pytania *(form off)*
- `h2` — Najczęstsze pytania rodziców

1. **Ile schnie wózek po praniu?** Zwykle 3–5 godzin w ciepłym, przewietrzonym mieszkaniu. Rano pierzemy, po południu wózek jest gotowy na spacer.
2. **Czy środki są bezpieczne dla niemowlęcia?** Tak. Używamy środków hipoalergicznych i dokładnie je odsysamy. Po wyschnięciu tapicerka jest bezpieczna dla dziecka.
3. **Czy czyścicie też stelaż i koła?** Tak, stelaż, koła i kosz są w cenie każdego wózka.
4. **Czy usuniecie pleśń z gondoli?** Często tak, ale stare przebarwienia po pleśni mogą nie zejść w całości. Ocenimy to uczciwie na podstawie zdjęć, zanim przyjedziemy.
5. **Jak czyścicie foteliki samochodowe?** Zgodnie z instrukcją producenta: pokrowiec i skorupa dokładnie, pasy tylko powierzchniowo.
6. **Co muszę przygotować?** Dostęp do wody, gniazdko i trochę miejsca. Resztę przywozimy.

## Form (`home.form.*`, *new*, only when the form is on)
- `title` — Wycena w kilka minut
- `items.label` — Co mamy wyprać? · options: Wózek · Fotelik · Kanapa · Materac · Auto
- `town.label` — Gdzie mamy przyjechać? · groups: Poznań · Okolice – dojazd gratis · Okolice – Strefa 2 ({fee}) · last option: Inna miejscowość – wpiszę w wiadomości
- `town.hint` — {town} · {zone} · {fee} · for the last option: Wycenimy dojazd indywidualnie
- `photos.label` — Zdjęcia (2–3)
- `phone.label` — Telefon · `phone.placeholder` — np. 600 123 456 · `phone.hint` — Oddzwonimy albo napiszemy z ceną i najbliższym terminem.
- `submit` — Wyślij zapytanie
- `privacy` — Wysyłając formularz, przekazujesz nam dane potrzebne do przygotowania wyceny. Zdjęcia do wyceny przechowujemy 12 miesięcy. Jak dbamy o dane i zdjęcia, opisuje [polityka prywatności](/polityka-prywatnosci). *(same text as `s4.privacy` in `quote-form-v1`)*

The last town option says "wpiszę w wiadomości" (I'll put it in the message), but the form has no message field. Add one text field that appears for that option, or remove the option.

## Removed
- `home.hero.voice`, `home.hero.promise`; `home.hero.promises` if nothing else uses it.
