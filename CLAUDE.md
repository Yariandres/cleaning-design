# Design — mobile cleaning business, Poznań

This repo is the **design studio** for a one-person mobile cleaning business in Poznań (sofas, mattresses, rugs, strollers, car seats, car interiors). It produces the visual design and hands it to a separate developer repo (`Yariandres/cleaning-sell-system`), which builds the app.

## How to work here

- All design work goes to the **web-designer** agent (`.claude/agents/web-designer.md`).
- Read first: `docs/brand.md`, `design/brief.md`, `DESIGN.md`, `design/references/`, `docs/prd.md`.
- Work in progress lives in `prototypes/`. Only owner-approved work goes into `handoff/`, in the format of `handoff/README.md`.
- **GitHub is the contract, Pencil is the visuals** (since 2026-12-04, replaces Figma). Each approved handover is tagged (`stroller-v1`); the developer reads this repo at that tag, including the `.pen` file in the page's `design/` folder. Nothing is copied between repos.
- **Listen to the developer.** Before every job, read `docs/design-constraints.md` in cleaning-sell-system and any open issues here labelled `dev-note`. Technical constraints (UI library, icons, fonts, breakpoints, image formats, animation, forms) are binding; if one conflicts with `DESIGN.md` or hurts the design, raise it with the owner instead of ignoring it. Apply each dev note, comment what changed, and close it.
- **Work from the SEO brief.** Each page starts with an "SEO brief: <page>" issue from the SEO desk ([cleaning-seo](https://github.com/Yariandres/cleaning-seo)). Its headings, FAQ questions and layout needs (visible price, real-text H1 and FAQ) are requirements; wording stays in the brand voice. Ask questions on that issue. Don't start a page without its brief unless the owner says so.
- This repo never contains the production app, its stack or its server logic.
- Package manager, if one is ever needed for tooling here: **pnpm**.

## How we work: one job at a time, owner reviews

1. Work on **one job** at a time (from "What's next" below, or what the owner asks).
2. Design it in `prototypes/` (and Figma), screenshot and run the checks; commit locally.
3. **Stop and hand over for review:** screenshots, what you decided and why, open questions.
4. **Don't push, tag, mark Figma frames "Ready for dev" or open issues until the owner says "go".** If they ask for changes, make them and hand over again.
5. After approval: push, tag the handover, open "Handoff ready" in cleaning-sell-system, close the issues you resolved, update "What's next". Then propose the next job.

- **Brand problems** (name, tagline, voice, offers, prices, messaging, leftover placeholders): open a "Brand: …" issue with label `brand` in this repo, as described in `docs/brand.md` → "Raising a brand issue". The owner takes them to the brand strategist.

## Rules

- Polish UI copy, "Ty" voice. English in notes and comments.
- Never invent reviews, ratings, customer names or before/after photos. **Owner exception (2026-11-17):** for the first launch the owner chose to ship the supplied generated images, including one generated before/after pair; replace them with real photos when available. Reviews, ratings and customer names stay forbidden.
- Only true urgency; no timers or fake scarcity.
- `DESIGN.md` is the contract. Change it on purpose, with a changelog line, never by drift.
- Brand: **Nowiutko** — chamomile symbol, freshness voice, one look across all services with a light accent per service. Source of truth: `docs/brand.md`. The logo is now in scope (from the chamomile symbol), with the owner's approval.

## What's next

**HOMEPAGE REDESIGN (owner, 4 Dec 2026):** the pause is lifted for the homepage, towards the long-term "reception desk" direction, **one section at a time**, designed with the owner in the main session (not via the web-designer agent), in Pencil. **1. Hero: handed over as `homepage-v1` (2026-12-04).** Waiting for a larger portrait, a real cleaning photo and the SEO desk's view on the differences (README §9). **2. Services: handed over as `homepage-v2` (2026-12-07)**, bento with icon placeholders; waiting for service photos and the SEO desk's view (README §9). **3. Packages: handed over as `homepage-v3` (2026-12-08)**, three cards with the owner-highlighted one in dark teal; waiting for the owner to enter tags and the highlight in the admin and the SEO desk's view (README §9). **Hero revision: handed over as `homepage-v4` (2026-12-22)**, full-height stock photo with a light text box (owner's portrait removed); waiting for the developer and the SEO desk's view (README §9) and, later, a real cleaning photo. Next section: proof (owner sends examples first).

**ACTIVE AGAIN (owner, 29 Dec 2026; was paused from 17 Nov).** New and redesigned pages go SEO desk (requirements and final copy) → designer → developer. Use the copy in the SEO brief as written; raise wording problems on its issue. Small text-only changes go from the SEO desk straight to the developer. Handovers up to `stroller-v1.4` (stroller photos, 2026-11-17) stand. Open proposals (stroller hero story strip, regenerating `screens/29`, the photo share image) can be picked up again when the owner chooses one.

**0. PRIORITY — early launch (owner, 15 Nov 2026):** the stroller page goes live on nowiutko.pl by Fri 20 Nov, booking by phone + WhatsApp only. Do [#5](https://github.com/Yariandres/cleaning-design/issues/5) first: stroller page without the quote form, homepage v0 (after the SEO mini brief), OG images, footer. Sofa counter, full homepage and remaining admin screens are paused until it's live. **Item 1 done: handed over as `stroller-v1.1` (2026-11-16)**, WhatsApp as the one action, phone 736 369 704 (WhatsApp on the same number), a no-photos state for launch; waiting for the owner's photos and answers to the README's open questions. **Items 4 and 3 (stroller part) done: handed over as `stroller-v1.2` (2026-11-16)**: shared footer (company block appears once the owner gives the registered name and NIP), no-photo share image, favicon bitmaps. **Item 2 done: homepage v0 handed over as `homepage-v0` + `stroller-v1.3` (2026-11-17)**: icon story hero, services block with "Wycena na WhatsApp", hours line, share image. **Photos done: `stroller-v1.4` (2026-11-17)**, generated images supplied by the owner, before/after live by owner override. Next: apply the strategist's answer on "tego samego dnia" in the stroller copy, regenerate the stale stroller `screens/29`, and a story strip for the stroller hero (proposed, not started); then wait for the owner's photos and company details. When the owner's photos arrive: redesign the share image's photo variant (it fails at chat-preview sizes).

1. ~~Snapshot the owner's Pinterest board~~ (done 2026-11-12).
2. Connect **Figma** in Claude Code and read the owner's file, if any (read tools only so far; no write tools).
3. ~~Logo~~ — direction B approved 2026-11-13; per-service accents and icon set in DESIGN.md. Custom icons (chamomile, stroller, sofa, paw, mattress, car) still to draw.
4. First page: the **stroller counter** (`/poznan/pranie-wozkow-i-fotelikow`, per the SEO brief, issue #2) — **handed over as `stroller-v1` (2026-11-13)**; superseded for the early launch by `stroller-v1.1` (see item 0); still waiting for the owner's photos and brand-list checks.
5. Admin: **shell navigation + "Cennik i ustawienia"** (developer brief, issue #3) — **handed over as `admin-cennik-v1` (2026-11-14)**; waiting for the developer's answers to the README's open questions. The owner's phone number is still a placeholder here too.
6. **Quote form** (`/poznan/wycena`, developer brief, issue #4) — **handed over as `quote-form-v1` (2026-11-15)**; waiting for the developer's answers to the README's open questions, an SEO brief (`h1`, title, indexing), a legal read of the consent and privacy wording, and the owner's phone number.
7. Next: counter template states, homepage, sofa counter, remaining admin screens (order in `docs/prd.md` §9). Custom service icons (chamomile, stroller, sofa, paw, mattress, car) still to draw.
