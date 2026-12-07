# Homepage v2: "Co mamy wyczyścić?" service tiles

## 1. Tag and status
Tag `homepage-v2`, approved by the owner on 2026-12-07. **Only the services section changes** (`#uslugi`). The hero stays as you built it from `homepage-v1` (without the photo card, as the owner asked you); everything else stays as `homepage-v0`.
Checked against your `origin/main` at `e65d3f0` (Nuxt UI 4.12.0) and `docs/design-constraints.md` there. Visuals in **Pencil**.

Second step of the section-by-section homepage redesign towards the "reception desk" direction (`docs/source/digital-home-plan.md`: one tile per service, a photo, a one-line promise and a "from" price; the stroller tile first and largest; the seasonal item with the yellow badge).

## 2. Issues
Homepage #43, page spec #13. PRD S1 (part), S4.

## 3. Visuals
| What | File |
|---|---|
| **Working reference (sizes and spacing: this wins)** | `prototypes/homepage-v2/index.html`; season off: `state-no-season.html` (`python3 prototypes/homepage-v2/build.py`) |
| CSS with your naming | [`services.css`](services.css) |
| Screens | `screens/services-{320,375,390,768,900,1024,1440}.png`, `screens/checks.json` |
| Pencil | `design/homepage.pen`, frames **APPROVED · Homepage services 1440 / 390** (exports: `screens/pencil-*.png`). Other frames are history; don't build them |

## 4. Build it
**Rewrite `app/components/home/Services.vue`** (same props idea, new markup); no new Nuxt UI component needed. It's a CSS grid of `li`s with `UIcon`, plain links and your stretched-link pattern. `UPageGrid`/`UPageCard` don't give the 2-row featured tile, so I didn't use them.

| Part | Markup | Notes |
|---|---|---|
| Section | `CounterSection id="uslugi"` as now | H2 text changes (copy.md) |
| Grid | `ul.sv-grid` | below 900: one column; 900–1099: `1.25fr 1fr 1fr`; from 1100: `2fr 1fr 1fr`; two rows, min 330px |
| Featured tile (service with a page; today the stroller) | `li.sv-tile.sv-feat`: image slot, `h3.sv-title > NuxtLink` (stretched over the tile), promise, price, decorative "Cennik i szczegóły" pill (`aria-hidden`) | the H3 link text stays "Pranie wózków i fotelików" (SEO criterion 2). Spans both rows from 900px |
| Other tiles (no page yet) | `li.sv-tile.sv-row` with `--tint`: image slot, optional season badge, `h3`, promise, price, **one** WhatsApp link | keep `data-nosnippet`, `data-cta="whatsapp" data-cta-pos="services"`, `rel="noopener"`; link text = sr-only "<name> — " + visible "Wycena na WhatsApp" |
| Service whose counter ships later | same as a row tile, but the link goes to its page with the counter's anchor text and an `arrow-right`, no WhatsApp | no template change: driven by `pagePath` |
| Footnote | `p.sv-note` | |

Phones: the featured tile stays big (image 16:9 on top); the others are compact rows (image 96px left, title, price, link). The promise lines are hidden in rows below 900px.
From 900px the rows become tinted tiles: title, promise, image (fills the remaining height, min 110px), price, full-width outline "Wycena na WhatsApp" button.
Hover (only with a mouse and no reduced motion): lift 2px + shadow, 200ms. Focus ring on the whole tile via `:has(a:focus-visible)`, as on v0.

Add to `.nw-home` vars: `--s100`, `--s950` (`secondary-100`, `-950`), `--display` (your heading font). Remove the old `.svc`, `.svc-card`, `.soon`, `.sv-link*` rules.

### Tints (one light accent per service, DESIGN.md)
stroller `secondary-100` · sofa `primary-100` · mattress `primary-50` · rug `primary-100` · car `neutral-100`. Rows on phones are white with a 1px `border`; only the image slot carries the tint.

### Images: placeholders for now
No photos yet. Each tile has a fixed image slot that shows a **Lucide service icon on white at 55%** until a photo exists: `baby` (stroller), `sofa`, `bed-double` (mattress), `layout-grid` (rug), `car`. **Never ship the dashed "Zdjęcie: …" boxes from the Pencil frames**; they are design placeholders.
When photos arrive (a later handover): `NuxtImg`, `object-fit: cover`, lazy. Slots: featured 16:9 on phones, fills the tile from 900px (about 476 × 500 at 1440); rows 96 × 104 on phones, about 230 × 170 from 900px. Supply photos at least 1000px wide.

## 5. Data bindings
| Shown | From |
|---|---|
| Tiles, order, `pagePath` | `server/data/home.ts` (`homeLayouts.poznan.services`), as now |
| "od … zł" | **`{price:from:<group>}`**: the lowest `priceFromGrosze` among that group's `service_item`s (`stroller`, `sofa`, `mattress`, `rug`, `car`), shown as "od 90 zł"; for `unit = m2` append "/m²". Prototype values come from `docs/source/price-list.md`. If a group has no item, show the tile without a price |
| "Teraz w sezonie" | `{season:serviceKey}`: the owner's "Teraz w sezonie" setting (admin-cennik-v1). If it isn't built yet, add an optional `seasonKey` to `homeLayouts.poznan` (today `sofa`); no badge when empty (`state-no-season.html`) |
| WhatsApp links | `home.whatsappServiceMessage` with `serviceList.<key>.object`, as now |

The homepage API needs to return the per-group "from" price and unit, plus the season key.

## 6. States
Default; season off; a counter ships (row tile with a page link, see §4); no price for a group; 320–1440. Static, no loading or error state. No-JS: all server HTML.

## 7. Accessibility and checks
- H2 then five H3 (one per tile). One link per tile; the whole tile is the tap target.
- Icons and image slots `aria-hidden`. The "Cennik i szczegóły" pill is decorative (the title is the link).
- Contrast (computed): titles `neutral-900` on every tint ≥ 12.3:1; promise `neutral-700` on `secondary-100` 8.2, `primary-100` 7.8, `neutral-100` 8.0; "od" `neutral-500` on `primary-100` 4.9; badge `secondary-950` on `secondary-100` 12.4; WhatsApp link `primary-700` on white 10.6.
- Reference, 320–1440: no horizontal scroll, all fonts loaded. `checks.json` counts one link under 44px tall: the stroller title, whose stretched `::after` makes the whole tile the target.
- **Not checked:** in your app, real devices, screen reader.

## 8. Assets and licences
None. Lucide icons only.

## 9. SEO
Not yet reviewed by the SEO desk (note sent to cleaning-seo). Differences from the page spec: H2 "Co pierzemy" becomes **"Co mamy wyczyścić?"**; **prices are now shown** on the homepage (the spec said none); each service gets an H3 and a one-line promise (the spec said no heading, paragraph or price per service row); car service named "Wnętrza aut". Still: no Service/Offer structured data for these tiles, no links to pages that don't exist. Hold the H2 and H3 changes if the SEO desk objects; the layout works either way.

## 10. Open questions
- Developer: does "Teraz w sezonie" exist in the admin data yet?
- Owner: photos for each service (real jobs preferred).
- SEO desk: OK with prices, H3s and the new H2 (§9)?
