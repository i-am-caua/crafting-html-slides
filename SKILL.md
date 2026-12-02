---
name: crafting-html-slides
description: Use when creating, redesigning, or reviewing standalone HTML slide decks or web presentations where Awwwards-level art direction, bespoke light palettes, creative layout freedom, Emil Kowalski design engineering, fluid motion, or eliminating generic AI-slop templates matter.
---

# Crafting Awwwards HTML Slides

## Overview

Build standalone HTML presentations with **Awwwards-level art direction** and **Emil Kowalski's design-engineering craft**, governed by **one aesthetic constraint**: **100% light palettes**.

**Core philosophy (Emil Kowalski):**
- **Taste is trained, not innate.** Look past the obvious template; make intentional visual, typographic, and physical decisions that elevate the talk.
- **Unseen details compound.** Crisp easing, instant press feedback, interruptible transitions, origin-aware reveals, and zero layout jitter combine into something that feels extraordinary without shouting why.
- **Beauty is leverage.** Audiences judge ideas through the craft of their delivery.

**Self-contained:** Everything needed lives inside this skill (`references/` and `scripts/`). Do not depend on external skills being installed.

## When to Use

- Creating a new standalone HTML/CSS/JS presentation deck or interactive keynote.
- Redesigning slides that feel generic, templated, rigid, repetitive, dark, cluttered, or "AI-made."
- Reviewing or polishing existing HTML slide UI, motion, typography, or interactivity.

**When NOT to use:** PowerPoint (`.pptx`), Google Slides, printable documents (`.docx`/PDF), or marketing websites.

---

## Creative Freedom vs. Non-Negotiable Engineering

Never force every deck into one visual mold (no default beige paper, no mandatory `1px` hairlines, no mandatory italic-serif gimmick, no hardcoded floating pill dock, no fixed list of layout templates).

| 100% Free Creative Territory (Invent Fresh Per Deck) | Non-Negotiable Guardrails (Never Violate) |
| --- | --- |
| **Aesthetic World:** photographic editorial, Bauhaus/Swiss color-blocking, daylight spatial glass, architectural monograph, kinetic typography, playful risograph, refined Bento, generative Canvas/WebGL lab, etc. | **100% Light Palettes Only:** `color-scheme: light` on every slide; no dark-mode slides or dark hero bands. Full chromatic freedom across whites, tinted papers, pastels, light color-blocking, subtle daylight gradients, and any hue family (including tasteful editorial violet/lilac/plum). |
| **Multi-Surface Light Rhythm:** shift light surfaces across slides (gallery white, soft sage, sunlit butter, glacier sky, warm sand, ice lilac, luminous daylight wash) + deep chromatic inks (navy, forest, burgundy, plum, espresso, carbon). | **Verified WCAG Contrast:** primary headline & body `≥ 7:1` (aim `≥ 10:1`), secondary/muted labels `≥ 4.5:1` against their actual surface. Color is never the sole data channel. |
| **Typography & Assets:** expressive Google Fonts / Fontshare pairings (with graceful system fallbacks), photography, bespoke SVGs, HTML5 Canvas/WebGL, optional lightweight web libs (go strict zero-network `file://` offline only if the user explicitly asks). | **Viewport & Readability:** full-bleed `100vw × 100dvh` stage, **zero vertical scrollbar** inside slides, crisp scannable hierarchy (`≥ 18px` body at `1280×720`; `≥ 20px` when targeting large classroom/conference projectors), concise spoken-keynote copy, no two consecutive slides with identical layouts. |
| **Navigation Chrome & Motion Signature:** design navigation UI and slide-to-slide transition choreography unique to the deck's world (View Transitions, `clip-path` curtains, blur-bridged glides, 3D depth pushes, choreographed beats). | **Complete Emil Design Engineering:** interruptible compositor-only motion, custom strong easing curves, zero `transition: all` / `ease-in` / `scale(0)`, `:active { scale(0.97) }`, momentum swipes, touch-safe hover gating, thoughtful `prefers-reduced-motion`, and zero console/syntax errors. |

---

## Build Workflow

Follow these five steps in order. Read the referenced guides before authoring.

### 1. Author the Art Direction Brief (Required Before Coding)
Read `references/art-direction-and-light-color.md` and commit to a brief derived strictly from this subject's physical, cultural, or emotional world before writing CSS/HTML:
1. **Aesthetic World** — the studio, editorial, or material reference driving this deck.
2. **Light Chromatic World** — primary light surface hue family, 1–2 secondary light surfaces for narrative rhythm, deep ink family, and pigment accents (avoid defaulting to beige/charcoal OR ice-white + navy + vermilion unless the topic genuinely belongs to that world).
3. **Typographic Silhouette** — domain-authentic display + body pairing (use monospace only when numbers/telemetry belong to the subject — never as a default eyebrow habit).
4. **Composition & Media Grammar** — how space, color-blocking, photography/SVG/Canvas, Bento/glass, or monumental type carry each slide.
5. **World-Matched Navigation Chrome** — custom minimal controls whose placement and form fit this world (avoid defaulting to a top `3px` progress bar + bottom-right `< 01 / 05 >` box on every deck).
6. **Motion Signature & 1–2 Subject-Native Interactive Moments** — ONE cohesive slide transition metaphor + 1–2 interactions invented specifically for this topic.

### 2. Shape the Narrative & Slide Rhythm
Read `references/presentation-craft-and-slop.md`:
- Assign **1 thesis per slide** with punchy, spoken-keynote copy (concrete nouns and real data; zero corporate AI filler).
- Vary spatial composition on every consecutive slide so no two adjacent slides share the same layout.
- Build **1–2 subject-native interactive moments** that genuinely demonstrate the idea (never treat widget patterns as a checklist to stuff tabs + a `< >` comparison slider + a canvas into every deck).

### 3. Apply Emil Kowalski's Design-Engineering System (Complete)
Read `references/emil-design-engineering.md` in full and apply every applicable rule:
- **Animation Decision Framework:** Ask *Should it animate?* → *What is its purpose?* → *Which easing?* → *How fast?*
  - **Slide-deck calibration:** Slide transitions (including `←`/`→`/`Space`) animate deliberately because the audience experiences each slide beat once — keep them **simultaneous**, **instantly interruptible**, **asymmetric** (exit `150–200ms`, enter `220–280ms`, total `≤ 320ms`), and **directionally consistent**. High-frequency utility UI (repeating toolbar tooltips, quick utility toggles) stays instant or ultra-snappy (`< 200ms`).
- **Custom strong easing curves** (house defaults below — or any stronger curated `cubic-bezier(...)` curve from `easing.dev`/`easings.co`; **NEVER `ease-in`** on UI):
  ```css
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
  ```
- **Component & Micro-Interaction Craft:**
  - Pressable controls: `:active:not(:disabled) { transform: scale(0.97); }` (`100–160ms var(--ease-out)`).
  - **Never animate from `scale(0)`** — start from `scale(0.92–0.96)` + `opacity: 0`.
  - **Origin-aware popovers/tooltips** (`transform-origin` at trigger; centered modals exempt). Subsequent tooltips in a group open instantly (`transition-duration: 0ms`).
  - **Blur-bridge seams** with subtle `filter: blur(2px)` (`< 20px`) when crossfading overlapping states.
  - Use **`@starting-style`** for native mount animations (`<dialog open>`, popovers) and **CSS transitions or interruptible WAAPI** over rigid `@keyframes` for anything triggered rapidly.
  - Use **springs** (critically damped by default; subtle bounce `0.1–0.3` only on momentum/playful moments) for drag/pointer-driven craft, never on functional data charts being read.
  - Use **short, non-uniform staggers** (`30–80ms` tapering steps, e.g., `0ms / 45ms / 80ms / 105ms`) that never block user input.
- **GPU Performance & Accessibility:**
  - Animate **compositor properties only** (`transform`, `opacity`, `clip-path`, light `filter: blur`). Never transition `width`, `height`, `top`, `left`, `margin`, or `padding`.
  - **Never mutate a CSS custom property on a parent during drag/pointermove** (recalculates styles for all descendants) — write `element.style.transform` directly on the moving element.
  - Gate **every** `:hover` animation behind `@media (hover: hover) and (pointer: fine)`.
  - Implement calm `@media (prefers-reduced-motion: reduce)` (keep gentle `150ms ease` opacity transitions, remove spatial travel/wipes — **never** a global `0.01ms !important` nuke).
  - Add `@media (prefers-reduced-transparency: reduce)` solid fallbacks if using frosted glass, and clean `:focus-visible` outlines.

### 4. Wire Invisible Presenter Ergonomics
Build these into every deck cleanly, styled to match the deck's bespoke chrome:
- Full keyboard navigation: `ArrowRight`/`Space`/`PageDown`, `ArrowLeft`/`PageUp`, `Home`/`End`, `O` (native `<dialog>` overview grid), `Escape`.
- Emil pointer/touch swipe: `setPointerCapture`, single active `pointerId` (multi-touch safe), commit on threshold OR flick velocity (`Math.abs(deltaX) / elapsed > 0.11`), progressive boundary damping at first/last slide, ignoring drags inside interactive controls.
- URL hash sync (`#slide-1`..`#slide-N`) via `history.replaceState`.
- Pause canvas/rAF loops when off-slide or when `document.hidden` is true.

### 5. Mandatory Finish Gate (Static Audit + Real-Browser Verification)
Before claiming done, run **both** gates:
1. **Static technical audit** (using this skill's bundled auditor):
   ```bash
   python3 <skill-dir>/scripts/audit_slides.py <path/to/slides.html>
   ```
   Fix every `FAIL` and inspect every `WARN`.
2. **Real-browser visual & motion verification (`1280×720`):**
   Open the deck in a real browser, step through **every slide**, test rapid-fire keyboard navigation + swipe/interactive moments + overview modal, and verify **0 console errors**, **0 vertical scrollbars**, **0 overlapping text/SVG/chrome**, sharp contrast, and smooth interruptible transitions (inspecting at 2–5× slow motion if anything feels off).

---

## Code Review Mode (Required Emil Format)

When reviewing or auditing an existing slide deck or UI snippet, you **MUST** present findings in a single markdown table with `| Before | After | Why |` columns (never separated `Before:` / `After:` lines):

| Before | After | Why |
| --- | --- | --- |
| `transition: all 300ms ease-in` | `transition: transform 200ms var(--ease-out)` | Explicit GPU property; `ease-in` feels sluggish |
| `transform: scale(0)` | `transform: scale(0.95); opacity: 0` | Nothing in the real world appears from nothing |

---

## Rationalizations & Red Flags

| Excuse | Reality |
| --- | --- |
| "Warm off-white paper + charcoal + hairlines (or ice-white + navy + vermilion) is always safe" | Recycling ANY single house look across unrelated decks defeats Awwwards craft. Derive palette, typography, chrome, and interactions fresh from the topic's own world. |
| "I'll add one dark slide for drama" | The single aesthetic constraint is 100% light palettes. Build drama with monumental scale, chromatic light surfaces, full-bleed visuals, and negative space. |
| "Rapid key presses won't happen during a talk" | Presenters skip forward and back constantly. Transitions must cancel and clean up mid-flight cleanly. |
| "Static audit passed, no need to open the browser" | Vertical overflow, cropped typography, broken fonts, and SVG collisions are invisible in source code. Always visually inspect every slide at `1280×720`. |

### Red Flags — STOP and Fix
- Any dark-mode slide, dark background strip, or generic neon purple-to-pink SaaS gradient
- Repetitive Tailwind card-soup cloned across consecutive slides or floating-card `.slide` framed over a gray page
- Any `transition: all`, `ease-in`, `scale(0)`, `width`/`height` transition, ungated `:hover` motion, missing `:active` press feedback, parent CSS-variable drag updates, or `0.01ms !important` reduced-motion nuke
- Skipping the Art Direction Brief or shipping without auditing and inspecting every slide in a browser
