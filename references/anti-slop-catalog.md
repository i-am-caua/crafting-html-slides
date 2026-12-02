# Anti-Slop Catalog for HTML Presentations

AI-generated HTML slide decks fail in predictable, repetitive ways because LLMs converge on 2020–2024 SaaS/Tailwind component averages. Audiences recognize this aesthetic in under a second and mentally classify the deck as generic.

Use this catalog to diagnose and eliminate every AI-slop signature before writing CSS or HTML.

---

## 1. Cardocalypse (Nested Rounded Boxes)

| AI Slop Signature | Editorial Awwwards Fix |
| --- | --- |
| The entire slide sits inside a `border-radius: 26px` white card over a light-gray page (`#F4F7FB`). | Make each slide a full-bleed `100vw × 100dvh` warm paper canvas (`inset: 0`). |
| Every section wraps 3 or 4 identical `rounded-2xl` bordered cards (`box-shadow` + `border: 1px solid #CBD5E1`) with a small tinted icon square at the top. | Group content with **generous whitespace**, **`1px` hairline rules** (`rgba(17, 17, 15, 0.12)`), asymmetric column splits (`60/40`, `42/58`), and typographic scale contrast. |
| Three layers of nested containers (`slide card > panel card > item card`). | **Zero nested boxes.** Maximum one elevated frame only when framing a live `<iframe>`, photograph, or interactive canvas stage. |

## 2. Purple Gradient & Tailwind Rainbow Syndrome

| AI Slop Signature | Editorial Awwwards Fix |
| --- | --- |
| Indigo-to-purple-to-cyan/pink gradients (`#6366F1`, `#8B5CF6`, `#A855F7`, `#EC4899`) on headlines (`bg-clip-text`), buttons, or hero washes. | Solid, pigment-like editorial accents drawn from print and architecture: ultramarine, vermilion, burnt sienna, forest pine, ochre, or Yves Klein blue. |
| Mixing 4+ saturated Tailwind utility hues (`blue`, `teal`, `amber`, `red`) across cards on the same slide. | Commit to **1 primary accent** (meaning/focus) + **1 counterpoint/signal accent** (contrast/baseline/warning), used sparingly (< 10% of slide area). |
| Random dark-navy gradient callout banners slapped onto the bottom of a light slide. | Maintain tonal cohesion across the entire deck; create emphasis through scale, rule weight (`1.5px solid var(--ink)`), and negative space — not jarring dark strips. |
| Faint decorative grid backgrounds + glowing radial gradient orbs behind slides. | Pure, calm flat paper ground. The content and custom data graphics carry the visual interest. |

## 3. Meaningless Accent Stripes & Eyebrow Pill Spam

| AI Slop Signature | Editorial Awwwards Fix |
| --- | --- |
| Thick colored vertical/top stripes (`border-left: 5px solid`) on every callout or equation box. | Align equations and items to a clean typographic baseline separated by subtle horizontal `1px` hairlines and monospace indices (`01`, `02`, `03`). |
| Every slide begins with a pastel rounded pill badge (`border-radius: 999px`) containing a colored dot + uppercase label + `02 / 05` gray box on the right. | Use a whisper-quiet single-line editorial folio header (`02 / 12 · Contexto` on the left, technical anchor on the right) separated by a `1px` rule — or drop the header completely on cover/poster slides. |

## 4. Typography Monoculture & Projector Blindness

| AI Slop Signature | Editorial Awwwards Fix |
| --- | --- |
| Bare `Inter`, `Roboto`, or `system-ui` at uniform weights (`400` body / `600` headers) with zero voice. | Pair a sharp **display/editorial serif** accent (or distinct grotesque) with a clean geometric/humanist body and `tabular-nums` monospace for data. |
| Body copy at `14px–18px`, table text at `13px`, captions/footnotes at `11px–12px`. | Projector minimum floors: Titles `≥ 40px` (`clamp(38px, 4.4vw, 68px)`), Body `≥ 21px` (`clamp(21px, 1.8vw, 28px)`), Tables `≥ 18px`, Micro-labels `≥ 14px` bold. |
| Hairline/light font weights (`font-weight: 200–300`) that fracture under bright projector lumens. | Use sturdy weights (`400–500` body, `700–800` headlines, `600–700` mono/labels). |
| Washed-out slate grays (`#94A3B8`, `#9CA3AF`, `#64748B` on tinted cards) that vanish when projected. | Mathematically verify WCAG contrast: primary ink `≥ 12:1`, secondary ink `≥ 7:1`, muted labels `≥ 4.5:1` against the exact background underneath them. |

## 5. Sluggish, Unmotivated Motion (Anti-Emil Slop)

| AI Slop Signature | Editorial Awwwards Fix |
| --- | --- |
| `500ms` slide fade/scale + `5 × 100ms` uniform staggered child entrances (`1000ms` queue) that cannot be interrupted cleanly on rapid keypresses. | Simultaneous, interruptible `< 280ms` directional slide transitions (**Blur-Bridged Glide**, **`clip-path` Curtain Wipe**, or **Apple Depth Push**) with at most 1 subtle `55ms` support beat. |
| `transition: all 0.25s ease` across buttons and cards. | Explicitly name compositor/color properties (`transform`, `opacity`, `background-color`, `border-color`). |
| Animating `width` on progress bars and dot indicators (forces layout recalculation every frame). | Animate `transform: scaleX()` with `transform-origin: left` on progress rails. |
| `transform: scale(0)` pop-ins and ungated `:hover { transform: translateY(-4px) }`. | Enter from `scale(0.95–0.96) + opacity: 0`; gate every hover animation behind `@media (hover: hover) and (pointer: fine)`; add tactile `:active { transform: scale(0.97) }`. |
| Global `* { animation-duration: 0.01ms !important }` in `prefers-reduced-motion`. | Collapse movement and delays deliberately while preserving gentle opacity feedback and interactive state comprehension. |

## 6. Wall-of-Text & Buzzword Copy Slop

| AI Slop Signature | Editorial Awwwards Fix |
| --- | --- |
| 120–200 words per slide packed into multi-sentence bullets and bloated boxes. | **45–65 words max** per prose slide. Every bullet `≤ 12–16 words`. Speak the nuance; project the anchor fact. |
| Generic AI filler (*"Alavancando paradigmas de próxima geração"*, *"framework robusto e escalável"*, *"sinergia holística"*). | Plain, concrete nouns and real numbers (*"17,43 km contra 35,59 km"*, *"13 ativos em 480 min"*). |
| Identical layout repeated across Slides 2, 3, 4, and 5. | No two consecutive slides share the same composition; alternate dense data moments with spacious typographic tension and full-bleed interactive stages. |
