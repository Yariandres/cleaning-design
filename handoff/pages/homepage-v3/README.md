# Homepage v3: "Pakiety" section

## 1. Tag and status
Tag `homepage-v3`, approved by the owner on 2026-12-08. **This handover only adds a new section**: packages, placed between `#uslugi` (services, `homepage-v2`) and the steps section. The hero and services stay as you built them.
Checked against your `origin/main` at `2c2492d` (Nuxt UI 4.12.0) and against `docs/design-constraints.md` there. The visuals are in **Pencil**.

This is the third step of the section-by-section homepage redesign towards the "reception desk" direction in `docs/source/digital-home-plan.md`. The three packages that include a stroller are shown, because the stroller page is the only live counter.

## 2. Issues
- Homepage: #43
- Page spec: #13
- PRD: S1 (part: the 3 packages), S4

## 3. Visuals
| What | File |
|---|---|
| **Working reference (sizes and spacing come from here)** | `prototypes/homepage-v3/index.html`. State without a was-price or tag: `state-no-was-price.html`. Rebuild with `python3 prototypes/homepage-v3/build.py` |
| CSS with your naming | [`packages.css`](packages.css) |
| Screens | `screens/packages-{320,375,390,768,900,1024,1440}.png`, `screens/checks.json` |
| Pencil | `design/homepage.pen`, frames **APPROVED · Homepage packages 1440 / 390** (exports in `screens/pencil-*.png`). The other frames are history; don't build them. |

## 4. Build it
Make a **new `app/components/home/Packages.vue`** (with an optional `HomePackageCard.vue`). Don't change `CounterPackageCard`: the counter's card sits inside a price list and has different jobs. No Nuxt UI component is needed. The section is plain markup, `UIcon` and links. I didn't use `UPricingPlans` because its markup and highlight styling would have to be overridden almost everywhere.

| Part | Markup | Notes |
|---|---|---|
| Section | `section.pk` > `CounterSection`-style head: eyebrow, `h2`, lede | Uses the `neutral-100` band, so it separates from the white services section |
| Grid | `ul.pk-grid` > `li.pk-card` | One column below 900px. From 900px: 3 equal columns with `align-items: center`, so the highlighted card stands taller |
| Card head | `p.pk-tag` (only when a tag is set), `h3.pk-name`, `p.pk-for` | |
| Price | `p.pk-price` with `<b>319</b><span>zł</span>`, then `p.pk-save`: `<s><span class="sr-only">Osobno: </span>osobno 350 zł</s>` and the chip `span.pk-chip` "Oszczędzasz 31 zł" | The saving line only appears when `wasPriceGrosze` is set and greater than the price |
| Items | `div.pk-list` > `p` "W pakiecie:" + `ul` of items, each with a `check` icon (`aria-hidden`) | |
| Button | one `a.pk-btn` per card, wrapped in `data-nosnippet` | Label "Zamów na WhatsApp" + sr-only ": pakiet {name}". Keep `data-cta="whatsapp" data-cta-pos="packages"` and `rel="noopener"`. The icon is `message-circle` |
| Footnote | `p.pk-note` | |

**Highlighted card** (`.is-hi`, from the owner's `highlighted` flag): `primary-800` background, white text, white button, and the saving chip in sun yellow. That chip is the section's one sun. There's no "Najpopularniejszy" label or any other claim. The highlight only means "the owner points at this one". On phones the card keeps its colours but is not taller.
Between 900 and 1099px the cards' side padding drops to 20px so the button label stays on one line (see `screens/packages-900.png`).
Motion: none beyond your usual focus ring. The buttons get the same hover as the services buttons.

Add to `.nw-home` vars if missing: `--p200`, `--p800`, `--s300` (`primary-200`, `primary-800`, `secondary-300`).

## 5. Data bindings
| Shown | From |
|---|---|
| Which packages, order | Add `packages: ['pack-new-member','pack-family','pack-car-baby']` to `homeLayouts.poznan` in `server/data/home.ts` (the same keys as the stroller counter's `packageKeys`). Skip inactive packages; hide the whole section if none are left |
| Name, price, items | `service_package` + `service_package_item`, as on the counter (`CatalogPackage`) |
| Was-price, saving | `wasPriceGrosze`; saving = was − price, rounded to whole zł. Without a was-price there's no strike-through and no chip (`state-no-was-price.html`) |
| Tag | `tag` from the admin. **The labels in the reference are suggestions for the owner** ("Przed narodzinami", "Dla całej rodziny", "Dla kierowców"). The seed today has "przed porodem", none, and "auto i maluch". Show whatever the owner enters, uppercased by CSS |
| Highlighted | `highlighted` from the admin. The reference highlights **Rodzinny**; the owner will switch it on in the admin. Keep your seed comment: we don't claim it's popular. If no package is highlighted, all three cards are white |
| "For" line (`pk-for`) | New copy per package key (copy.md). It isn't owner data yet. If you'd rather have it in the admin, a `subtitle` column on `service_package` works too; until then, fall back to no line |
| WhatsApp link | New `home.whatsappPackageMessage` (copy.md) with `{name}` and `{price}` |

The homepage API needs to return the packages (key, name, items, price, was-price, tag, highlighted).

## 6. States
- Default.
- No was-price.
- No tag.
- No package highlighted.
- One or two packages: the grid keeps 3 columns and centres the cards (`justify-content: center` with `grid-template-columns: repeat(n, minmax(0, 360px))`).
- None: no section.
- Widths 320–1440px.

The section is static: no loading or error state. Without JS it's all server HTML.

## 7. Accessibility and checks
- Headings: H2, then three H3s (one per package). One link per card. The visible label repeats, so the package name is in the link's accessible name.
- The strike-through price has the sr-only "Osobno:" so screen readers don't read two prices without context.
- Contrast (computed):

  | Text | Colours | Ratio |
  |---|---|---|
  | Tag | `primary-500` on white | 6.2:1 |
  | "For" line | `neutral-700` on white | 9.2:1 |
  | Was-price | `neutral-500` on white | 5.8:1 |
  | Saving chip | `primary-900` on `primary-100` | 14.1:1 |
  | Highlighted card: tag | `primary-200` on `primary-800` | 9.3:1 |
  | Highlighted card: "for" line | `primary-100` on `primary-800` | 11.6:1 |
  | Highlighted card: white text | on `primary-800` | 13.6:1 |
  | Highlighted card: sun chip | `secondary-950` on `secondary-300` | 9.8:1 |
  | Highlighted card: button | `primary-900` on white | 16.6:1 |
  | Footnote | `neutral-500` on `neutral-100` | 5.0:1 |
  | Heading | `neutral-900` on `neutral-100` | 12.3:1 |

  On the dark card the focus ring is white.
- Reference at 320–1440px:
  - no horizontal scroll
  - 0 links under 44px tall
  - 3 H3s
  - all fonts loaded
- **Not checked:** in your app, on real devices, with a screen reader.

## 8. Assets and licences
None. Lucide icons only (`check`, `message-circle`).

## 9. SEO
The SEO desk hasn't reviewed this yet; a note has been sent to cleaning-seo. Differences from the page spec:
- **A new section on `/`** with H2 "Kilka rzeczy, jedna wizyta" and three H3s (package names).
- **Package prices are visible** on the homepage.

There is no Offer structured data for these cards. Hold the headings if the SEO desk objects: the cards work with `p` instead of `h3`.

## 10. Open questions
- **Developer:** "for" line in copy or as an admin column (§5)?
- **Owner:**
  - Enter the suggested tags.
  - Switch on "highlighted" for Rodzinny in the admin.
- **SEO desk:** OK with the new section, its headings and prices on `/` (§9)?
