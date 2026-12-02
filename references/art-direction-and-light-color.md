# Art Direction & Light-Palette Architecture

**The #1 failure mode of AI slide skills is aesthetic convergence:** even when told to "be creative," LLMs fall into two predictable gravity wells:
1. Warm beige paper + charcoal text + `1px` hairlines + italic serif accent + floating pill dock.
2. Ice-white background + deep navy ink + vermilion/red accent + neo-grotesque headline + monospace eyebrow + top `3px` progress bar + bottom-right `< 01 / 05 >` controls.

This guide exists to break BOTH gravity wells and give you **genuine Awwwards art-direction freedom** inside **100% light palettes**.

---

## 1. The Mandatory Art Direction Brief (Before Writing Code)

Before writing a single line of HTML or CSS, write a 6-part creative thesis derived strictly from the subject's own physical, cultural, or emotional world:

1. **Aesthetic World (1 phrase):** Name the concrete studio, editorial, or material reference driving this deck. *(Examples: sunlit botanical field journal, minimalist Kyoto ceramic catalog, bold modernist exhibition poster, tactile daylight glass OS keynote, high-fashion photography lookbook, playful risograph studio zine, luminous gallery sculpture monograph.)*
2. **Light Chromatic World (Color-Wheel Commitment):** Commit to a distinct light-surface hue family and deep ink family grounded in the topic — NOT default gray/black or default navy+red unless the topic is genuinely maritime or Swiss print. Plan how light surfaces evolve across slides for narrative rhythm.
3. **Typographic Silhouette:** Choose an authentic display + body voice (e.g., high-contrast sculptural serif, wide avant-garde display, crisp modernist grotesque, warm editorial humanist, or condensed poster type). Use monospace *only* when numbers, coordinates, or technical telemetry truly belong to the topic — never slap uppercase monospace eyebrows on every slide by habit.
4. **Spatial & Visual Grammar:** Decide how slides compose space — full-bleed color-blocking, centered monumental typography, asymmetric magazine spreads, refined daylight Bento grids, floating translucent glass planes, editorial photography/illustrations, or live SVG/Canvas art.
5. **World-Matched Navigation Chrome:** Invent minimal navigation chrome native to this aesthetic world (vary placement, shape, and visibility — never copy-paste one default bar).
6. **Signature Motion & 1–2 Subject-Native Interactive Moments:** Define ONE cohesive transition physics metaphor and 1–2 interactions that exist *specifically* for this subject (built strictly on Emil Kowalski's engineering craft in `emil-design-engineering.md`).

### Anti-Convergence Check (Run Before Coding)
Pause and verify:
- *If I put this deck next to a totally unrelated presentation, would someone think two different Awwwards studios designed them?*
- *Did I accidentally fall back to beige/charcoal OR ice-white + navy + vermilion + top `3px` bar + bottom-right `< 01 / 05 >`?* If yes, redesign the palette, typography, and chrome from the topic's real materials before writing CSS.

---

## 2. The Only Aesthetic Constraint: 100% Light Palettes (Full Chromatic Freedom)

Every slide in the deck must live on a **light surface** (`color-scheme: light`). Dark-mode slides, dark full-bleed hero bands, and gloomy SaaS themes are forbidden.

Within "light," explore the **entire daylight color wheel** — never recycle one neutral formula:

### Explore Across Chromatic Light Territories
- **Sunlit Warm & Botanical:** Pale matcha-sage, soft pistachio, warm cream, sunlit butter, pale straw, raw linen — paired with deep moss-black, espresso, olive-charcoal, or forest ink, accented by saffron, burnt ochre, terracotta, or vivid citrus.
- **Floral, Cultural & Editorial:** Soft rose-chalk, warm peach-blush, pale lilac, misty pearl, warm alabaster — paired with deep aubergine, oxblood, espresso-plum, or warm obsidian ink, accented by crimson, iris, marigold, or emerald.
- **Gallery Pure & Jewel/Acid Accent:** Pure crisp white or whisper-warm snow — paired with razor-sharp chromatic ink or carbon black, punctuated by ONE unexpected vivid pigment (chartreuse-olive, electric cobalt, magenta-plum, jade, vermilion, or cadmium orange).
- **Luminous Atmospheric Daylight:** Soft multi-stop radial daylight gradients (morning peach → pearl, pale mint → crisp white, soft sky → warm ivory, pale lavender → sunlit snow) paired with frosted daylight glass surfaces (`rgba(255,255,255,0.68)` + crisp `1px` specular edge).
- **Color-Blocked Daylight Modernism:** Shifting full-bleed pastel/tinted planes across slides — e.g., gallery white → soft butter → pale celadon → blush chalk — so every chapter shift is felt immediately through daylight color temperature.

### Multi-Surface Narrative Rhythm
Do not lock every slide to one flat identical hex! Shift light grounds deliberately across chapters (e.g., calm pure ground for dense data, luminous tinted or color-blocked light ground for thesis turns and opening/closing posters).

### Contrast Math (Non-Negotiable Across Every Light Surface)
Verify mathematical contrast against the **actual background behind each text element**:
- **Primary headline & body ink:** target `≥ 10:1`, hard floor `≥ 7:1` (WCAG AAA).
- **Secondary copy & muted captions:** hard floor `≥ 4.5:1` (aim `≥ 5.5:1` for bright projection rooms).
- **Accent pigments used for text:** `≥ 4.5:1` against their surface (`≥ 3:1` for large strokes/shapes).
- **Color is never the sole channel:** pair color with stroke style, shape, weight, or explicit labels.
- **Purple/Violet/Pink is allowed when art-directed!** Only the lazy AI SaaS cliché (neon indigo-to-purple-to-pink gradients over generic cards) is banned. Soft lilac grounds, deep aubergine ink, and editorial iris/plum accents are completely welcome.

---

## 3. Expressive Awwwards Typography

Escape BOTH the bare `Inter`/`Roboto` monoculture AND defaulting to the exact same grotesque + monospace combo on every deck. Choose a typographic voice that actually fits the subject's culture:

### Context-Adaptive Font Loading
- **Default (Modern Web):** Load **2–3 intentional families max** from Google Fonts or Fontshare (`display=swap`), always backed by graceful system fallbacks so the deck never collapses if opened offline later.
- **Strict Offline (`file://`, only when the user explicitly requests zero-network offline):** Skip external `<link>` tags, inspect locally installed faces (`fc-list : family`), and craft expressive local stacks.

### Diverse Typographic Voices (Match the Subject — Rotate Freely)
- **High-Contrast Editorial / Luxury / Culture:** `Instrument Serif`, `Cormorant Garamond`, `Playfair Display`, `Bodoni Moda`, `Fraunces` paired with clean humanist or geometric sans (`Plus Jakarta Sans`, `Manrope`, `Outfit`, `Work Sans`).
- **Warm Literary / Organic / Architectural:** `Newsreader`, `Lora`, `Libre Baskerville`, `Crimson Pro` paired with `Source Sans 3`, `DM Sans`, or `Nunito Sans`.
- **Bold Sculptural / Poster / Avant-Garde:** `Syne`, `Unbounded`, `Bricolage Grotesque`, `Archivo Black`, `Big Shoulders Display`, `Anton` paired with a calm, open body sans.
- **Crisp Modernist / Product / Spatial:** `Space Grotesk`, `Sora`, `Plus Jakarta Sans`, `DM Sans`, `Archivo`, `Geist` (variable axes when available).
- **Technical / Data Accents (Only When Earned):** `JetBrains Mono`, `Space Mono`, `IBM Plex Mono`, or `Fira Code` strictly for measurements, coordinates, code, and `tabular-nums` data — never as a mandatory decorative eyebrow.

### Optical Sizing & Legibility Craft
- **Display scale:** Tighten tracking (`-0.025em` to `-0.055em`) and leading (`0.92–1.08`) as size grows (`clamp(42px, 5.5vw, 96px)`+).
- **Body & label readability:** Keep body prose comfortably scannable (`≥ 18px` at `1280×720` standard; `≥ 20px` when targeting large classroom or conference projectors) with open `1.4–1.55` leading, and keep secondary UI/diagram/KPI captions at `≥ 13–14px`. Avoid ultra-thin `100–200` weights on small text.
- **Numeric alignment:** Apply `font-variant-numeric: tabular-nums` on every counter, KPI, table column, and live readout so changing digits never jitter.

---

## 4. Spatial Composition & Visual Diversity

Break out of the repetitive "eyebrow + top-left H2 + 2-column split" habit. Mix spatial compositions boldly so **no two consecutive slides ever share the same structure**:

- **Centered Monumental Typographic Poster:** Oversized display statement anchored in generous negative space or subtle vector/canvas atmosphere.
- **Asymmetric Full-Bleed Color-Block:** Two contrasting light planes (`62/38` or `50/50`) where surface temperature itself creates the visual divide (zero boxes needed).
- **Editorial Magazine Bleed:** Large visual/illustration/photography bleeding cleanly to two viewport edges, balanced by sharp editorial typography on the open margin.
- **Refined Daylight Bento / Spatial Glass:** Deliberate asymmetrical panels with `1px` specular light edges, generous inner breathing room, and tactile elevation — cohesive, never identical repeated boxes.
- **Data-Art / Full-Stage Visual:** An interactive SVG diagram, custom chart, typographic timeline, or live `<canvas>` occupying 65–80% of the viewport with concise framing copy.
- **Modular Editorial Strip / Column Cadence:** Open columns separated by negative space or hairline rhythm, alternating with oversized hero KPIs.
