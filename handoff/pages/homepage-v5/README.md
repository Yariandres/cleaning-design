# Homepage v5: dark homepage

## 1. Tag and status
Tag `homepage-v5`. The owner asked for this handover on 2026-12-29. Checked against your `origin/main` at `b8d714b` and `docs/design-constraints.md` there. **It replaces the whole homepage**: hero (v4), services (v2), packages (v3) and the remaining v0 sections.

Two owner decisions change your constraints:
- **Dark only, for the whole site.** It replaces "Light only at launch". There is no light/dark switch.
- **Three fonts.** DM Mono joins Bricolage Grotesque and Figtree, over the two-family limit.

**Do not release yet.** Only the homepage has a dark design. The stroller page, quote form, privacy page and cookie banner follow in later handovers. Build this on staging; the public site should turn dark in one release. The admin stays light unless the owner says otherwise.

## 2. Issues
Homepage #43, page spec #13. The form needs photo upload (#13 in `docs/issues.md`) and sending (#14 there).

## 3. Visuals
| What | File |
|---|---|
| **Working reference (sizes and spacing: this wins)** | [`reference/index.html`](reference/index.html) |
| **What to launch while sending isn't built** | [`reference/state-form-off.html`](reference/state-form-off.html) |
| CSS | [`theme-dark.css`](theme-dark.css) (values and Nuxt UI variables), [`page.css`](page.css), [`services.css`](services.css) |
| Screens | `screens/page-{320,375,390,768,900,1024,1440}.png`, `screens/form-off-{390,1440}.png`, `screens/checks.json` |

There is no Pencil file this time. The screens hide the phone sticky bar so that it doesn't cover the page; the reference shows it. The reference loads its fonts from Google; the site must not.

## 4. Build it

### Theme
Set the Nuxt UI variables as noted beside each value in `theme-dark.css`. `--ui-primary` becomes `primary-300`, with `primary-900` text on it. The 50–950 scales in `tokens.css` don't change.

Shared components that name a shade directly need checking, because `primary-500` is too dark on this background (for example `text-primary-500` in `Steps.vue` and `after:text-primary-500` in `Faq.vue`). While the other pages are light, scope the theme to a wrapper on the homepage so the shared header, footer and sticky bar stay light elsewhere.

### Sections, in order
| Section | Component | What changes |
|---|---|---|
| Header | `counter/Header.vue` | dark; `logo-dark.svg`; phone in DM Mono |
| Hero | rewrite `home/Hero.vue` | two columns `1.1fr / .9fr` from 901px, one below. Text left, chat example right. The v4 photo, `<picture>` and light box go |
| Promise strip | `home/Promises.vue` | **removed**; the same three sentences are in the final section |
| Services `#uslugi` | `home/Services.vue` | same markup as v2, new colours |
| How it works | `counter/Steps.vue` | on the band colour; the button under the steps goes |
| Packages `#pakiety` | `home/Packages.vue` | same content as v3, new colours; heading left-aligned. The highlighted card has a 2px `primary-300` border |
| Service area | `counter/Zones.vue` | the three zones with fees replace the town sentence |
| FAQ and form `#pytania` | `counter/Faq.vue` + new form | two equal columns from 900px; stacked below, FAQ first. See "Form" |
| Final call to action `#kontakt` | `counter/FinalCta.vue` | mint `primary-300` background, dark text and buttons |
| Footer, sticky bar | shared | dark |

### Hero details
- H1 `clamp(2.3rem, 5.4vw, 4.1rem)`. "jak nowe" has the sun band behind its lower 38%, as the owner asked.
- "Wyślij 2–3 zdjęcia – wycena dziś" opens WhatsApp with `home.whatsappMessage`. "Zobacz cennik" goes to `#uslugi`.
- The chat is HTML, not an image: `role="img"` with the label in `copy.md`. The two "photos" are CSS gradients.
- Bubbles slide up 6px, one after another (0.5s each, starting at 0–2.1s), and only without `prefers-reduced-motion`. They are visible from the first paint; never fade them in.

### Form
**Off until sending works.** Your notes say photo upload and the enquiry route aren't built, so a customer's request would be lost. Launch `state-form-off.html`: the heading on the left, the questions on the right, and the small label reads "Pytania".

When it goes on:
- Fields: what to clean (checkboxes, none ticked), town (grouped select), photos, phone, one button.
- The line under the town shows zone and fee, and updates on change (the script at the end of the reference shows the three texts). It is `aria-live="polite"`.
- **The reference button does nothing.** Error, sending, sent and failed states are not drawn for this short form. Follow the patterns in `quote-form-v1`, in dark colours, or ask for a design first.

## 5. Data bindings
Nothing below may be typed into a template.

| Shown | From |
|---|---|
| Phone, WhatsApp | `{business:phone}`, `{business:whatsapp}` |
| Reply hours (final section) | `common.replyHours` |
| Service tiles and "od" prices | as in v2. The season badge isn't drawn in this design: leave it out |
| Packages, saving, highlight | as in v3 |
| Zones, fees, towns | the zones data, as on the stroller page |
| Free-travel towns in the hero tick | first four Strefa 1 towns: Poznań, Suchy Las, Swarzędz, Luboń |
| **200 zł in the chat** | `{price:stroller-2in1}` + `{price:carseat}` (today 120 + 80). It must follow the price list |
| Towns in the form | the towns data, grouped by zone |
| FAQ | see §10; three of the six questions already exist in the stroller FAQ |

## 6. States
- **Form off** (launch) and **form on**: drawn.
- No packages: the section disappears, as now.
- Tile without a price: as in v2.
- Tile photos: still icon placeholders, as in v2.
- Cookie banner: not drawn in dark. It should take its colours from the theme variables.

## 7. Accessibility and checks
- Reference at 320–1440px, both states: no sideways scroll, one H1, no broken images.
- Lowest contrast measured between text and its solid background: **4.79:1** (chat times); AA needs 4.5.
- **Known exception:** the sun band behind "jak nowe" gives about 1.4:1 where it overlaps the letters. The automatic check doesn't see gradients. The designer proposed a thin underline; the owner chose the band.
- Focus ring: 3px sun, 3px offset; `primary-900` on the mint final section.
- Controls are at least 44px, except links inside a sentence. The stroller title is short, but its whole tile is the target.
- FAQ is native `<details>`: every answer is in the HTML.
- **Not checked:** your app, real devices, a screen reader, page speed.

## 8. Assets and licences
- `handoff/brand/logo/logo-dark.svg`: the approved logo with the wordmark in `#E7F4EF`.
- `assets/fonts/`: DM Mono 400 and 500, Latin and Latin Extended (46 KB in total), SIL Open Font License 1.1 (`OFL.txt`), from Fontsource 6.0.0.
- Lucide icons. The hero ticks are "✓" characters, as in the owner's mockup; Lucide `check` is fine.
- No photos. `hero-room-*` is no longer used.

## 9. SEO
**The SEO desk has not reviewed this.** Differences from the page spec:
- **The H1 changes** from "Nowiutko — pranie tapicerki, wózków i aut u Ciebie w Poznaniu i okolicach" to "Wózek, fotelik i kanapa jak nowe – bez wychodzenia z domu". It loses the brand, "pranie tapicerki" and Poznań.
- The hero text is mostly about strollers; mattresses, rugs and cars first appear in the services section.
- New on the homepage: an FAQ and travel fees. The FAQ overlaps the stroller page, so add no FAQ structured data until the SEO desk decides.
- Title and meta description stay as they are.

Hold the release until they answer.

## 10. Open questions
**Developer**
1. Can the short form post to the same enquiry route as `/poznan/wycena`? It collects no name, e-mail or preferred time.
2. Where should the homepage FAQ live: its own list in the admin, or `pl.json`? "Czy usuniecie pleśń z gondoli?" differs by a few words from the stroller version; use the stroller wording if they share an entry.

**Owner**
1. "Gotowe tego samego dnia": the price list says 4–8 hours of drying for sofas, and the headline includes a sofa. Is the promise true for everything?
2. "zwykle odpowiada w kilka minut", "Wycena w kilka minut" and step 2 "Zwykle w kilka minut": are they true, given the reply hours?
3. The form has no "Dywan", though rugs are sold, and it starts on Suchy Las.
4. In the chat, the customer's photos sit on Nowiutko's side, and nothing visible marks the chat as an example.
5. The privacy line under the form needs a legal read.

**SEO desk**
1. The points in §9.
2. A new line for the sofa tile: "Goście na Święta?" is out of date after Christmas.
