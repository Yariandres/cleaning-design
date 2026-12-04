# Homepage v1: new hero for `/`

## 1. Tag and status
Tag `homepage-v1`, hero approved by the owner on 2026-12-04. **Only the hero changes**, plus a new promise strip under it. Everything else on `/` stays as `homepage-v0`.
Designed against `docs/design-constraints.md` in cleaning-sell-system (last changed at `473bc76`) and checked against your `origin/main` at `ba29c61`, Nuxt UI 4.12.0.

**New: we use Pencil (pen.dev) for visuals now, not Figma.** The Pencil file is in this handover.

This is the first step of redesigning the homepage section by section towards the "reception desk" direction (`docs/source/digital-home-plan.md`). Later sections get their own tags.

## 2. Issues
Replaces the hero of `homepage-v0` (cleaning-sell-system #43, page spec #13). PRD S1 (part), S9.

## 3. Visuals
| What | File |
|---|---|
| **Working reference (sizes and spacing: this wins)** | `prototypes/homepage-v1/index.html` (`python3 prototypes/homepage-v1/build.py`) |
| CSS, written with your class names | [`hero.css`](hero.css) |
| Screens | `screens/hero-{320,375,390,768,900,1024,1440}.png`, `screens/checks.json` |
| Pencil exports | `screens/pencil-1440.png`, `screens/pencil-390.png` |
| Pencil source | `design/homepage-hero.pen`: frames **APPROVED · Homepage hero 1440 / 390**. Open in pen.dev (or its MCP tools); it is not readable as text. Frames marked "Not chosen" are not to be built |

You don't need Pencil to build this: the reference, CSS and screens are enough. Line breaks differ slightly between Pencil and the browser. The Pencil header is a sketch; **keep your header as it is**.

## 4. Build it: smallest change
**Edit your `app/components/home/Hero.vue`; don't switch to `UPageHero`.** Its defaults (`py-24`–`lg:py-40`, `text-5xl sm:text-7xl`, 50/50 grid) would all need overriding, while your component already has the text column, buttons, `data-nosnippet` and analytics attributes.

| Part | Build with | Change |
|---|---|---|
| Voice line | your `<p class="voice">`, restyled as a pill (`.hh-voice`; or `UBadge`) | **moves above the H1** |
| H1 | as now | the name is **no longer teal**: whole H1 in `neutral-900` (drop `.hh-h1 .name` colour) |
| Lede, two `UButton`s, promise, hours | as now | none (same text, same `data-cta*`) |
| `#strip`, `#board` slots | — | **remove**; delete `StoryStrip.vue`, `StoryBoard.vue`, `StoryIcon.vue` (used nowhere else) and `home.story.*` copy |
| Visual (**custom**, about 25 lines) | `div.hv` > `.hv-panel` (`.hv-sun` + portrait) and `figure.hv-card` | new |
| Promise strip (**custom**, or a plain `ul`) | `UContainer` > `ul` of 3 with `UIcon` | new, directly after the hero section |
| `home.css` | replace the hero, story board and strip rules with `hero.css` | add `--p900: var(--ui-color-primary-900)` to `.nw-home`; `--r-2xl`, `--s300`, `--body`, `--text-muted` you already have |

Icons (Lucide): `i-lucide-alarm-clock`, `i-lucide-tag`, `i-lucide-rotate-ccw`; buttons keep `i-lucide-camera` and `i-lucide-phone`.

The reference uses hex values and its own `.btn`/`.c` classes only to run standalone. In the app use your tokens, `UButton` and `UContainer`.

### Layout
- **Below 900px:** one column: voice, H1, lede, buttons (full width), promise, hours, then the portrait panel (square, max 440px, centred). **The small cleaning card is hidden.** Promise strip stacked.
- **From 900px:** two columns `1fr / 400px`, gap 48; panel ratio 496/540; card 168px overlapping the panel's bottom left (-32px, -12px). Strip in one row.
- **From 1100px:** columns `1fr / 496px`, gap 64; card 200px at -44px.
- No motion, no JavaScript.

### Images (put in `public/home/`)
| File | Slot | Ratio | Loading |
|---|---|---|---|
| `assets/owner-portrait-500.png` (transparent) | portrait, sits on the panel's bottom edge, width 104% of the panel | 1:1 | the LCP image: eager, `fetchpriority="high"`, serve WebP/AVIF through `NuxtImg` |
| `assets/hero-service-480x320.jpg` | card photo | 3:2 | `loading="lazy"` |

The portrait is only 500 × 500 px, below the 2× rule: it will be a little soft on sharp screens. A larger original is coming from the owner; keep `width`/`height` and the 1:1 ratio so the swap is a file change (use a new file name).

## 5. Data bindings and copy
`{business:phone}`, `{business:whatsapp}`, `{business:hours}` (`common.replyHours`) as now. Copy: [`copy.md`](copy.md). No prices in the hero.

## 6. States
Default only (static). No-JS: all server HTML. If the portrait fails to load, the panel and sun remain and the text column is unaffected. Cookie banner and sticky bar: unchanged.

## 7. Accessibility and checks
- One H1; the strip adds no headings. Tab order: unchanged (header, then hero WhatsApp, hero call).
- `.hv-sun` and strip icons are `aria-hidden`. Alt texts in `copy.md`.
- Contrast (computed): voice 14.1, H1 13.1, lede 8.5, grey lines 5.36, button 6.17, strip 14.2.
- Reference page, 320–1440: no horizontal scroll, one H1, no broken images, no link under 44px tall (`screens/checks.json`).
- First screen (reference, no cookie banner): at 375 × 667 H1, WhatsApp and call button end at y 550, above a 76px sticky bar (591). At 320 × 640 WhatsApp ends at 542, but the call button (602) falls under the bar; the header phone is visible.
- **Not checked:** the build in your app, real devices, a screen reader, the cookie-banner state, LCP.

## 8. Assets and licences
- Portrait: the owner's own photo, supplied for the site on 2026-12-04.
- Cleaning photo: **generated image** supplied by the owner (covered by the owner's launch exception of 2026-11-17); replace with a real job photo when there is one.

## 9. SEO
Title, meta, H1 text, hero text and structured data: unchanged from the SEO desk's page spec (cleaning-seo `seo/pages/homepage.md`). Hours stay under the hero promise. **Differences from that spec, not yet reviewed by the SEO desk:** story board and its copy removed; voice line before the H1; H1 name no longer teal; promise strip added (so the brand promise appears twice on `/`); two new images.

## 10. Open questions
- Developer: anything in `home.story.*` used by tests or the quality checks?
- Owner: larger portrait; a real cleaning photo.
- Owner / SEO desk: OK with the differences in §9?
