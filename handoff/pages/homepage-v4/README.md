# Homepage v4: full-height photo hero

## 1. Tag and status
Tag `homepage-v4`, approved by the owner on 2026-12-22. **Only the hero changes.** It replaces the hero of `homepage-v1`: the owner's portrait, the sun circle and the mint panel go, and a stock photo fills the hero. The promise strip under it, the services and the packages stay as you built them.
Checked against your `origin/main` at `c6abeef` (Nuxt UI 4.12.0). Visuals in **Pencil**.

## 2. Issues
Homepage #43, page spec #13. Follows #18 (hero v1).

## 3. Visuals
| What | File |
|---|---|
| **Working reference (sizes and spacing: this wins)** | `prototypes/homepage-v4/index.html` (`python3 prototypes/homepage-v4/build.py`) |
| CSS with your naming | [`hero.css`](hero.css) |
| Screens | `screens/hero-{320,375,390,768,900,1024,1440}.png`, `screens/checks.json` |
| Pencil | `design/homepage.pen`, frames **APPROVED · Homepage hero v4 1440 / 390** (exports: `screens/pencil-*.png`). The v1 hero frames are marked "Superseded"; don't build them |
| Photos | `assets/hero-room-{2400,1400}.jpg` (desktop), `assets/hero-room-900x1450.jpg` (phone crop); licence in [`assets/LICENCE.md`](assets/LICENCE.md) |

The Pencil frames and the reference differ in two places; **the reference wins**:
- The Pencil box is a fixed size (it is a separate layer behind the text); the reference box fits its text.
- The hours box is a fixed width in Pencil.
Keep your header as it is; the Pencil header is a sketch.

## 4. Build it: smallest change
**Edit `app/components/home/Hero.vue`; still no `UPageHero`.** Keep the text, buttons, `data-nosnippet` and `data-cta*` as they are. Change the layout around them.

| Part | Change |
|---|---|
| Section `.hh` | now `position: relative; isolation: isolate; display: grid; overflow: hidden; min-height: max(560px, calc(100svh - 68px))`; from 900px `max(600px, calc(100svh - 80px))`. **68 / 80px are the header heights in the prototype**: use your real header heights (a CSS variable if you have one) |
| Background photo | `<picture>` as the first child: `<source media="(min-width:768px)" srcset="…1400 1400w, …2400 2400w" sizes="100vw">` and the phone crop as the `img` fallback. `img.hh-bg`: `position:absolute; inset:0; width:100%; height:100%; object-fit:cover; z-index:-1` (desktop `object-position: 50% 100%`, phone `42% 100%`). **`alt=""`** (decorative). It is the page's LCP image: eager, `fetchpriority="high"`, WebP/AVIF through `NuxtImg`/`AppPhoto` |
| Box (new) | `div.hh-box` inside `UContainer.hh-wrap`, around **all** the text: `background: rgb(241 241 239 / .9)`, **square corners**, `padding: 28px 14px` (62px from 900px), text centred. Nothing else is behind the photo: **no gradient or white wash over it** (the owner asked for none) |
| Text | same order: voice pill, H1, lede, the two buttons, then the hours |
| Hours (`.hh-note`) | **a dark square box** (`neutral-900`, white text), `padding 10px 20px`, around the two lines "2–3 zdjęcia wystarczą…" and "Odpisujemy…". "sob 9:00–14:00" is in a `nowrap` span so it never splits |
| Remove | `.hv`, `.hv-panel`, `.hv-sun`, `.hv-portrait`, `.hv-card` markup and CSS, the `portrait` prop, `owner-portrait-500.png`, `hero-service-480x320.jpg` if still in `public/home/` |
| Unchanged | H1 (whole H1 in `neutral-900`, no coloured name), buttons (`UButton`), promise strip |

### Layout
- **Below 900px:** the box is almost full width, text stacked and centred, the buttons full width. The phone crop is centred on the sofa; the box covers the sofa's upper part.
- **From 900px:** the box is up to 1032px wide and centred with 62px padding. The photo shows around it, with the sofa lower right and left of the box and the window on the right.
- Sofa and table peek out below the box on every size; the hero's bottom 140px is reserved for that.
- No motion, no JavaScript.

## 5. Data bindings and copy
Nothing changes: `{business:phone}`, `{business:whatsapp}`, `{business:hours}` as now. Copy: [`copy.md`](copy.md).

## 6. States
Default only (static). If the photo fails to load, the `#D9D3C9` background stays and the box with the text is unaffected. Cookie banner and sticky bar: unchanged.

## 7. Accessibility and checks
- One H1. The photo is decorative (`alt=""`).
- Contrast, **measured on the rendered page** (worst 2% of the pixels behind each text line, with the box on, 320–1920px): H1 10.3–11.4:1, lede 10.1–11.5:1 (`neutral-900` on the light box over the photo). Hours: white on `neutral-900` 13.8:1 (computed).
- Reference, 320–1440px: no horizontal scroll, 0 links under 44px, all fonts loaded, 1 H1.
- Run the measurement again with `node prototypes/homepage-v4/contrast.mjs`.
- **Not checked:** in your app, on real devices, with a screen reader. The first screen (LCP) hasn't been measured; the desktop photo is 725 KB as JPG, so serve WebP/AVIF at the sizes above.

## 8. Assets and licences
Stock photo from Unsplash, free to use commercially (Unsplash licence): "Prydumano Design". Details in [`assets/LICENCE.md`](assets/LICENCE.md). The three files are crops/resizes of the same original. **The owner may replace it later with a real cleaning photo; keep the slot generic** (file name `hero-room-*`, a change of file only).
The room has a small Samsung logo on the air conditioner; it sits behind the text box at the sizes above (checked at 390 and 1440px).

## 9. SEO
Not yet reviewed by the SEO desk (note sent to cleaning-seo). Differences from the page spec and from v1:
- No change to the H1, the lede or any wording.
- The hero image changes from the owner's portrait (and the small cleaning photo card) to a decorative stock photo with an empty `alt`.
- The portrait (a real person) is gone from the first screen.
Nothing else.

## 10. Open questions
- Developer: your real header heights for `min-height` (§4), and whether `AppPhoto` can do the art-directed `<picture>` or whether `NuxtPicture` is needed.
- Owner: a real cleaning photo to replace the stock room (earlier open item).
