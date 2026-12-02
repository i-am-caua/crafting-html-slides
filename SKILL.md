---
name: crafting-html-slides
description: Use when creating, redesigning, or reviewing standalone HTML slide decks or keynote presentations, especially for classroom or conference projectors, when light themes, large scannable typography, refined motion, or escaping generic AI-slop templates (rounded-card grids, purple gradients, washed-out contrast, walls of text) matter.
---

# Crafting Editorial HTML Slides

## Overview

Build standalone HTML presentations that read like an **Awwwards-grade print editorial and Apple keynote**, engineered for back-row classroom/conference projection on a **warm light paper canvas** — never a Tailwind SaaS dashboard stuffed into rounded boxes.

**Core principle:** Violating the letter of the editorial, projector, or motion rules is violating their spirit. Every slide is a full-bleed `100vw × 100dvh` composition governed by scale contrast, `1px` hairlines, mathematical WCAG contrast, concise spoken copy, and Emil Kowalski's motion discipline.

**REQUIRED SUB-SKILLS:** Read and follow `emil-design-eng`, `animate`, `choreograph`, `apple-design`, and `modern-web-guidance` (for HTML/CSS/JS primitives such as `<dialog>`, `responsive-table`, `toolbar`, `color`, and `motion`).

## When to Use

- Building a new standalone HTML/CSS/JS presentation deck (single-file or static local folder).
- Redesigning slides the user says look generic, templated, "AI-made", cluttered, dark, or hard to read on a projector.
- Embedding live interactive HTML visualizations, canvases, or diagrams into a slide deck.

**When NOT to use:** PowerPoint (`.pptx`), Google Slides, Word/PDF documents (`docx`, `k2f`), or marketing landing pages (`design-taste-frontend`).

---

## The Six Positive Contracts

### 1. Bespoke Light Paper Palette & Verified Contrast
- Set `color-scheme: light` and **invent a fresh, subject-authentic light palette for every deck** — NEVER recycle the same default alabaster/blue palette across unrelated topics!
- Build every palette from first principles (see `references/palettes-and-typography.md`):
  1. **Light physical paper ground** (luminance `≥ 0.78`): tint subtly toward the subject's world (warm limestone, cool mineral chalk, pale mist, soft parchment, sunlit bone — avoiding pure glaring `#FFFFFF` and cold `#F4F7FB` Tailwind slate washes).
  2. **Tinted deep ink** (`≥ 13:1` vs. paper): deep espresso, petrol-charcoal, pine-black, oxblood-charcoal, or graphite — never harsh `#000000` or washed-out gray.
  3. **1 signature pigment accent + 1 optional counterpoint** drawn from the topic's real materials (e.g., Prussian teal + copper for water; terracotta + olive for urbanism; oxblood + brass for law/economics; cobalt + vermilion for engineering; spruce + ochre for climate).
- **Hard bans:** ZERO purple/indigo-to-pink gradients and ZERO 4+ color Tailwind rainbows.
- **Mathematical contrast gate:** primary ink `≥ 12:1`, body `≥ 7:1`, muted kickers/labels `≥ 4.5:1` against their actual surface. Pair color with stroke style, geometry, or explicit labels.

### 2. Projector-First Editorial Typography
- **Kill the Inter/system-ui monoculture:** pair a purposeful display/editorial voice (e.g., an editorial serif italic `<em class="serif">` on **one** keyword per major headline) with a clean neo-grotesque body and `tabular-nums` monospace for numbers, IDs, and formulas.
- **Hard projector floors at `1280×720` (16:9):**
  - Cover `h1`: `clamp(44px, 5.2vw, 78px)`, `line-height: 0.98–1.04`, `letter-spacing: -0.04em`.
  - Slide `h2`: `clamp(36px, 4.0vw, 58px)`, `line-height: 1.04–1.10`, `letter-spacing: -0.035em`.
  - Monumental KPIs: `clamp(56px, 6.4vw, 104px)`, `letter-spacing: -0.045em`, `font-variant-numeric: tabular-nums`.
  - Body prose & list items: `clamp(20px, 1.75vw, 26px)` (**absolute floor `20px`**).
  - Table cells: `clamp(18px, 1.45vw, 22px)` (**floor `18px`**).
  - Folio kickers/labels: `clamp(14px, 1.05vw, 16px)` bold uppercase (`+0.06em` tracking).
- **Never use thin weights (`100–300`)** — they fracture under projector lumens. Check local installed fonts (`fc-list : family`) when building 100% offline `file://` decks. See `references/palettes-and-typography.md`.

### 3. Concise Spoken-Keynote Copy
- Slides anchor the speaker; they are **not** an article.
- **Hard slide budgets:** **1 core idea per slide**, **≤ 45–65 prose words** (excluding tables/SVGs), **≤ 3–4 items** in any list, **≤ 12–16 words per point**.
- Replace multi-sentence paragraphs and corporate AI filler (*"leveraging next-gen paradigms", "robust scalable framework", "synergy"*) with concrete nouns, real numbers, and crisp tension pairs.

### 4. Editorial Architecture (Zero Cardocalypse)
- Each `.slide` fills the full viewport (`position: absolute; inset: 0;`) with equal horizontal margins (`clamp(40px, 5vw, 80px)`) and bottom clearance (`padding-bottom: clamp(76px, 9.5vh, 96px)`) above the dock — **never** float the slide inside a `border-radius: 24px` box over a gray background.
- Group content with **whitespace, `1px` hairlines (`rgba(17,17,15,0.12)`), asymmetric splits (`60/40`, `42/58`), and scale contrast** — never wrap every bullet group, metric, or formula in rounded bordered boxes (`rounded-2xl` + `box-shadow` + tinted icon badge + thick `border-left: 5px` accent stripes).
- **No two consecutive slides share the same layout.** Draw from the 10 bespoke editorial archetypes in `references/layouts-and-motion.md` (Asymmetric Poster Cover, Typographic Tension Split, Monumental Stat + Hairline Ledger, Full-Bleed Gallery Embed Stage, Architectural Blueprint + `clip-path` Tabs, Swiss Hairline Columns, Hero Trio + Ledger Table, Custom Editorial SVG Split, 4-Column Micro-Chart Strip, Closing Poster).

### 5. Awwwards Slide-to-Slide Transitions & Emil/Apple Motion Craft
- **Intentional, interruptible slide-to-slide transitions (both Keyboard `←`/`→`/`Space` AND Pointer clicks):** a presentation is a storytelling stage, so slides SHOULD transition smoothly and directionally — as long as transitions are **crisp (`200–280ms`), GPU-composited (`transform`, `opacity`, `clip-path`, subtle `blur(2px)`), simultaneous (outgoing + incoming move together), and immediately interruptible** when the presenter taps rapidly!
- Pick **one** cohesive signature transition family per deck from `references/layouts-and-motion.md`:
  - **Blur-Bridged Editorial Glide** (Emil's subtle `blur(2px)` cross-glide: fast `170ms` exit, crisp `250ms var(--ease-out)` directional entry ±26px + 1 subtle `55ms` support wave).
  - **Architectural `clip-path` Curtain Wipe** (`280ms var(--ease-in-out)` directional reveal while outgoing gently recedes to `scale(0.98)`).
  - **Apple Keynote Depth Push** (outgoing recedes `scale(0.96)` + shifts `∓22px` while incoming glides `±34px → 0` in `260ms var(--ease-out)`).
  - **View Transitions Morph** (`document.startViewTransition` progressive enhancement for shared headers/folios, falling back cleanly to WAAPI).
- **Never** stack a `500ms` slide fade ON TOP of a `5×100ms` uniform child stagger (`1000ms` total queue). Keep total arrival under **`320ms`** with at most 2–3 non-uniform beats (`Lead 0ms`, `Support 55ms`).
- **Purposeful interactive moments (choose 1–3 that serve the talk):**
  - Emil's **`clip-path` duplicated active-tab morph** for formula/code/scenario switches.
  - Interactive SVG chart points updating a live readout on hover/focus.
  - One-shot `stroke-dashoffset` draw on a custom cover schematic.
  - **Floating translucent Apple dock** (`backdrop-filter: blur(20px) saturate(180%)`, GPU `transform: scaleX()` progress rail, `prefers-reduced-transparency` solid fallback).
  - Native `<dialog closedby="any">` overview grid (`O` key) entering from `scale(0.96) + opacity: 0` (never `scale(0)`).
- **Strict CSS hygiene:** ZERO `transition: all`, ZERO `ease-in`, ZERO `width`/`height` transitions, `:active { transform: scale(0.97) }` on buttons, ALL `:hover` motion gated behind `@media (hover: hover) and (pointer: fine)`, gentle `@media (prefers-reduced-motion: reduce)` (`150ms` opacity crossfade, zero travel — never a global `0.01ms !important` nuke), and `@media (forced-colors: active)`.
- See `references/layouts-and-motion.md` for copy-ready transition engines & CSS patterns.

### 6. Offline Reliability & Mandatory Finish Gate
- For classroom/conference talks, embed data/SVGs inline with zero external CDN dependencies so opening via `file://` works offline with zero CORS failures.
- **Before claiming done, run BOTH gates:**
  1. Static/contrast/anti-slop audit:
     ```bash
     python3 /home/caua/.gemini/config/skills/crafting-html-slides/scripts/audit_slides.py <path/to/slides.html>
     ```
     Fix every `FAIL` and review every `WARN`.
  2. Real-browser visual inspection at **`1280×720` (16:9 projector viewport)**: step through EVERY slide and verify **0 console errors**, **0 vertical scrollbars**, **0 dock overlap**, **0 SVG text/line overlaps**, and legible back-row type.

---

## Build Sequence

1. **Plan the narrative & cast layouts first:** list every slide (`01..N`), its single core idea, its `≤ 60`-word spoken copy, and assign a non-repeating archetype from `references/layouts-and-motion.md`.
2. **Pick palette & fonts:** choose one palette + domain font pairing from `references/palettes-and-typography.md` (check `fc-list : family` if offline).
3. **Run `modern-web-guidance`** for any interactive primitive (`dialog`, `responsive-table`, `toolbar`, `motion`, `color`).
4. **Implement single-file or generator-backed HTML** applying the Emil/Apple motion contract and exact real data (never hardcoded mismatched numbers).
5. **Run `python3 .../scripts/audit_slides.py`** and inspect every slide at `1280×720` in a real browser; fix every overlap or overflow before delivery.

---

## Quick Reference: Slop vs. Editorial

| Dimension | AI Slop (Forbidden) | Awwwards Editorial (Required) |
| --- | --- | --- |
| Slide container | Rounded white card floating on gray + orb/grid bg | Full-bleed custom light paper canvas (`100vw × 100dvh`) |
| Grouping | 3–4 identical `rounded-2xl` bordered cards + icon squares | Whitespace, `1px` hairlines, asymmetric splits |
| Accent palette | Purple/indigo gradients, Tailwind rainbow, or recycled single template | Bespoke topic-authentic paper + ink + 1–2 pigments (`≥ 4.5:1`) |
| Body font size | `14px–17px` muted slate gray (`#64748B`/`#94A3B8`) | `≥ 20px` sturdy weight on tinted deep ink (`≥ 10:1`) |
| Slide header | Pastel pill badge + thick border + `02 / 05` box on all slides | Quiet 1-line folio or full-bleed poster with varied rhythm |
| Slide transitions | `500ms` fade + `5×100ms` uniform queue blocking rapid keys | Interruptible `< 300ms` directional Glide / `clip-path` Curtain / Depth Push |
| Progress / tabs | `transition: all`, animating `width` | `transform: scaleX()`, Emil `clip-path` active tab overlay |

See `references/anti-slop-catalog.md` for full diagnostics and code contrasts.

---

## Rationalizations & Red Flags

| Excuse | Reality |
| --- | --- |
| "I'll reuse Alabaster + Ultramarine, it worked last time" | Recycling one palette across every topic turns the skill into a new template. Derive a fresh light palette from the subject's own physical world. |
| "Cards organize complex info more clearly" | Rounded boxes add borders-on-borders noise and shrink usable space. Hairlines + asymmetric grids organize with 2× more legibility. |
| "16px looks clean on my laptop screen" | At 6 meters on a classroom projector, `16px` blurs into noise. Body floor is `20px`. |
| "Staggering 5 elements by 100ms each feels cinematic" | A `1000ms` uniform metronome queue feels sluggish and breaks when clicking fast. Use a crisp `< 300ms` interruptible simultaneous slide transition instead. |
| "I'll add a dark navy summary box for visual pop" | Random dark strips break tonal unity and look like a stitched SaaS template. Create contrast with scale and rules. |
| "Static audit passed, no need to open in a browser" | Vertical overflow, dock overlap, and SVG label collisions are invisible in code. Always verify at `1280×720`. |

### Red Flags — STOP and Redesign
- `.slide` has `border-radius` or `box-shadow`
- More than one slide uses a 3-column or 4-column rounded card grid
- Any purple/indigo gradient, glowing radial orb, or `border-left: 5px solid` stripe
- Any `transition: all`, `scale(0)`, `ease-in`, or `animation-duration: 0.01ms !important`
- Any prose slide exceeding ~85 words or body text below `20px`
- Uninterruptible slide transitions exceeding `350ms` or uniform `5×100ms` child stagger queues
