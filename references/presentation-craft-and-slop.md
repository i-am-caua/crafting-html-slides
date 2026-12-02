# Presentation Craft, Choreography & Surgical Anti-Slop

This guide bridges **Emil Kowalski's design engineering** (`emil-design-engineering.md`) and **open art direction** (`art-direction-and-light-color.md`) into standalone HTML presentations that feel effortless, alive, and unmistakably Awwwards-grade.

---

## 1. Invisible Presenter Ergonomics (Always Built-In, Never One Fixed Look)

Every standalone HTML deck ships with **complete invisible ergonomics** while keeping the **visual design of the navigation chrome 100% bespoke to the deck's art direction**:

### Required Capabilities
1. **Viewport Lock:** Every slide fills a full-bleed `100vw × 100dvh` stage (`overflow: hidden` on the deck viewport) with **zero vertical scrollbars** at `1280×720` and `1440×900`.
2. **Full Keyboard Control:**
   - `ArrowRight` / `Space` / `PageDown` → Next slide (skip `Space` when focus is inside an interactive input/button/slider)
   - `ArrowLeft` / `PageUp` → Previous slide
   - `Home` / `End` → First / Last slide
   - `O` (or `G`) → Toggle native `<dialog>` slide overview grid (entered via `@starting-style` from `scale(0.96)`, centered)
   - `Escape` → Close overview/modal cleanly
3. **Emil-Grade Pointer/Touch Swipe Navigation:**
   - Capture horizontal drag/swipe via Pointer Events (`setPointerCapture`, single active `pointerId` for multi-touch protection).
   - Commit on **either** distance threshold OR flick velocity (`Math.abs(deltaX) / elapsed > 0.11` px/ms).
   - Apply gentle boundary resistance past the first or last slide — never a harsh dead wall.
   - Ignore drags originating inside interactive elements (`input`, `button`, `[data-interactive]`, sliders, interactive canvases).
4. **URL Hash Sync:** Sync `#slide-1`..`#slide-N` via `history.replaceState` and read the initial hash on load.
5. **Resource Hygiene:** Pause `<canvas>` / `requestAnimationFrame` loops when their slide is inactive or when `document.hidden` is true.

### Invent Fresh Chrome Per Deck (Avoid Defaulting to One Pattern)
Do NOT reuse a top `3px` progress bar + bottom-right `< 01 / 05 >` box on every presentation! Match the chrome's placement, silhouette, and restraint to the deck's aesthetic world:
- **Magazine Running Head (Top Edge):** Quiet publication title left, subtle chapter label center, clickable slide numeral / overview trigger right — bottom edge 100% clean.
- **Pure Poster Stage (Hover-Reveal Controls):** Only a single whisper-quiet fraction or minimal dot indicator visible at rest; unobtrusive prev/next/overview controls surface gently when the pointer moves near the edge.
- **Tactile Daylight Glass Capsule (Bottom Center):** Compact translucent frosted pill (`backdrop-filter: blur(20px) saturate(180%)` with `prefers-reduced-transparency` solid fallback) for spatial/product keynotes.
- **Left/Right Margin Book Index:** Typographic chapter markers along a quiet edge, scaling proportionally on `:active` with origin-aware instant tooltips (`[data-instant]`).
- **Corner Folio & Edge Thread:** Minimalist `scaleX()` progress hairline hugging an edge paired with a quiet corner index (great for architectural/Swiss worlds — just don't default to it for everything!).

---

## 2. Awwwards Slide Choreography × Emil's Physics

Invent **ONE signature slide transition language** native to the deck's art direction — don't bolt every effect together (`clip-path` + `blur` + `scale` + `translate` all at once) on every deck!

### Non-Negotiable Physics Laws (Emil Kowalski)
1. **Simultaneous:** Outgoing and incoming slides animate *together* (never fade to blank canvas between slides).
2. **Instantly Interruptible:** Rapid `ArrowRight` taps cancel active WAAPI animations immediately (`anim.cancel()`), clean up skipped slides, and never queue lag or leave ghost frames.
3. **Asymmetric Speed:** Exit faster (`150–195ms`) than entrance (`220–280ms`). Total settle stays crisp (`≤ 320ms`).
4. **Directional Spatial Consistency:** Forward (`+1`) and backward (`-1`) mirror each other spatially.
5. **Compositor-Only Properties:** Animate `transform`, `opacity`, `clip-path`, and light `filter: blur()` (`< 20px`) ONLY. Never transition `width`, `height`, `top`, `left`, or mutate parent CSS custom properties per frame.
6. **Strong Custom Easing:** Use custom `cubic-bezier(...)` curves (`--ease-out`, `--ease-in-out`, `--ease-drawer`, or curated curves from `easing.dev` / `easings.co`). Never `ease-in`. Never `scale(0)`.
7. **Thoughtful Reduced Motion:** Under `@media (prefers-reduced-motion: reduce)`, replace spatial motion with a calm `150ms ease` opacity crossfade — never a global `0.01ms !important` nuke.

### Distinct Transition Signatures (Choose ONE Clean Metaphor Per Deck)
- **Vertical Editorial Curtain (Book / Magazine / Culture):** Incoming slide unveils vertically (`clip-path: inset(100% 0 0 0)` → `inset(0 0 0 0)` with `--ease-in-out`) while outgoing settles softly downward (`translateY(-16px)` + `opacity: 0.45`).
- **Spatial Depth Push (Product / Keynote):** Clean scale + directional glide — outgoing recedes (`scale(0.95) translateX(∓28px) opacity: 0`) while incoming glides in (`scale(1.03) translateX(±36px)` → `scale(1)`).
- **Blur-Bridged Cross-Dissolve (Minimalist / Gallery / Luxury):** Minimal travel (`±14px`) bridged by Emil's subtle `blur(2px)` so overlapping type melts seamlessly without visual jitter.
- **Architectural 3D Perspective Pivot (Architecture / Exhibition):** Subtle `perspective(1400px) rotateY(±4deg)` + `translate3d` depth hinge with crisp `--ease-out` landing.
- **Horizontal Paper Wipe (Poster / Color-Block):** Crisp directional `clip-path: inset(0 0 0 100%)` wipe revealing the next light surface cleanly over the previous one.
- **CSS View Transitions Morph (`document.startViewTransition`):** Morph shared focal headlines, hero numerals, or framed imagery seamlessly between slides, backed by an interruptible WAAPI fallback.

### Minimal Interruptible WAAPI Engine (Adapt the Keyframes to Your Deck's Signature)

```js
let activeAnims = [];
let exitingSlide = null;

function flushTransition() {
  activeAnims.forEach((a) => a.cancel());
  activeAnims = [];
  if (exitingSlide) {
    exitingSlide.classList.remove('is-exiting');
    exitingSlide.style.zIndex = '';
    exitingSlide = null;
  }
}

function goToSlide(nextIndex) {
  if (nextIndex === current || nextIndex < 0 || nextIndex >= slides.length) return;
  const dir = nextIndex > current ? 1 : -1;
  flushTransition();

  const outgoing = slides[current];
  const incoming = slides[nextIndex];
  current = nextIndex;

  outgoing.classList.remove('is-active');
  outgoing.classList.add('is-exiting'); // keeps display visible + pointer-events: none
  outgoing.style.zIndex = '1';
  incoming.classList.add('is-active');
  incoming.style.zIndex = '2';
  exitingSlide = outgoing;
  updateChrome(); // Also re-measure any newly visible widgets (clip-path tabs, sliders, canvases) after `.is-active` switches off `display: none`!

  const cleanup = () => {
    outgoing.classList.remove('is-exiting');
    outgoing.style.zIndex = '';
    incoming.style.zIndex = '';
    if (exitingSlide === outgoing) exitingSlide = null;
  };

  if (prefersReducedMotion.matches) {
    const aOut = outgoing.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 150, easing: 'ease' });
    const aIn = incoming.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150, easing: 'ease' });
    activeAnims = [aOut, aIn];
    aIn.onfinish = cleanup;
    return;
  }

  const aOut = outgoing.animate(outFrames(dir), { duration: 175, easing: EASE_OUT, fill: 'forwards' });
  const aIn = incoming.animate(inFrames(dir), { duration: 260, easing: EASE_OUT });
  activeAnims = [aOut, aIn];
  aIn.onfinish = cleanup;
}
```

---

## 3. Subject-Native Interactive Moments (1–2 Purposeful Moments Per Deck)

An HTML presentation shines when interactivity **demonstrates the subject itself**. Choose **1–2 bespoke interactive moments** invented specifically for THIS topic — do **NOT** treat interactive patterns as a checklist to stuff tabs + a Before/After `< >` slider + a canvas into every single deck!

Examples of picking the *right* subject-native mechanism:
- **Process / Evolution / History:** Interactive timeline scrubber, clickable chapter plate selector, or layered geological/architectural cross-section reveal.
- **Systems / Math / Physics / Design:** Live parameter playground (sliders/toggles updating real typography, curves, geometry, or a lightweight `<canvas>` simulation in real time).
- **Comparative Scenarios / Trade-offs:** Emil's duplicated `clip-path` active-tab switcher (`getBoundingClientRect()` aligned) OR an interactive SVG chart/map updating a `tabular-nums` readout on hover/focus/click.
- **Direct Visual Transformation (Only When Comparing Two Exact Visual States):** A draggable `clip-path` Before/After comparator with `setPointerCapture` 1:1 tracking (keeping any text labels safely away from the `50%` default seam so nothing collides across the split!).

Ensure every interactive moment also works cleanly via keyboard (`Tab` / arrow keys / `Enter` / `Space`) and never traps slide navigation unexpectedly.

---

## 4. Spoken-Keynote Copy Discipline

Slides anchor the speaker; they are **not** a printed essay:
- **One clear thesis per slide.**
- **Concise, spoken-keynote copy:** sharp display headlines + scannable 1-line takeaways (typically `≤ 65–85` prose words outside tables, diagrams, hidden tabs, and interactive control/telemetry labels).
- **Zero corporate/AI filler:** replace *"leveraging next-gen scalable paradigms"* with concrete nouns, real numbers, and crisp contrasts.

---

## 5. Surgical Anti-Slop (Ban Clichés — Never Ban Valid Craft)

| Real AI Slop (Ban) | Valid Awwwards Craft (Encourage Freely!) |
| --- | --- |
| **Card-Soup Monotony:** Every slide stamped with 3–4 identical `rounded-2xl` white boxes + tinted icon square + drop shadow + `border-left: 5px solid`. | **Intentional Surfaces:** Asymmetric Bento layouts, tactile daylight glass, editorial hairlines, full-bleed color-blocked planes, photography, or open negative space — cohesive and never cloned slide after slide. |
| **Floating Card-in-Gray-Page Slide:** Wrapping the whole slide in a `border-radius: 24px` box floating over a `#F4F7FB` page background. | **Full-Bleed `100vw × 100dvh` Stage:** Every slide owns the viewport cleanly with zero vertical scrollbar. |
| **Generic SaaS Neon Purple-Pink Gradient:** `#6366F1 → #A855F7 → #EC4899` gradient headlines, glow orbs, and uncoordinated Tailwind rainbows. | **Full Chromatic Light Freedom:** Any hue family — sage, butter, blush, lilac, apricot, sky, pure white, terracotta, aubergine, jade, iris, cobalt — orchestrated deliberately with verified WCAG contrast. |
| **Typography Blindness:** Bare `Inter`/`system-ui`, tiny `13px–15px` body copy, washed-out `#94A3B8` text, walls of 180 words. | **Expressive Hierarchy:** Domain-authentic display + body pairings, generous readable scale, strong contrast (`≥ 7:1` body, `≥ 4.5:1` labels), concise spoken copy. |
| **Sluggish, Un-Emil Motion:** `transition: all`, `ease-in`, `scale(0)`, `width` progress bars, `5×100ms` blocking stagger queues, ungated `:hover` motion, global `0.01ms !important` reduced-motion nukes. | **Emil Design Engineering:** Interruptible `< 300ms` compositor transitions, custom strong curves, `scale(0.97)` press feedback, `blur(2px)` seam bridging, `clip-path` reveals, momentum swipes, `@starting-style`, thoughtful reduced motion. |
| **Copy-Pasted Default Chrome & Widget Checklists:** Putting the same top `3px` rail + bottom-right `< 01 / 05 >` + tabs + `< >` slider into every presentation. | **World-Matched Craft:** Bespoke chrome placement and 1–2 interactive mechanisms invented specifically for the topic. |
