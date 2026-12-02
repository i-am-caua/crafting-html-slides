# Editorial Slide Archetypes & Emil Kowalski Motion Craft

## 1. Ten Non-Repeating Editorial Slide Archetypes

**Rule:** Never repeat the same layout on two consecutive slides. Every slide has equal left/right margins (`clamp(40px, 5vw, 80px)`), reserves bottom clearance (`padding-bottom: clamp(76px, 9.5vh, 96px)`) above the floating dock, and fits **100% inside `1280×720` with zero vertical scrollbar**.

| # | Archetype | Visual Structure (Zero Rounded-Card Soup) | Best For |
| --- | --- | --- | --- |
| 1 | **Asymmetric Poster Cover** | `60%` left oversized display headline + horizontal hairline + crisp author/institution colophon; `40%` right custom vector schematic (one-shot `stroke-dashoffset` draw) + quiet data seal. | Slide 1 (Title / Opening) |
| 2 | **Typographic Tension Split** | `50/50` split separated by **one `1px` vertical hairline**. Left: giant counterpoint numeral (`--signal`) + concise takeaway. Right: giant primary numeral (`--accent`) + concise takeaway. Bottom 3-cell hairline fact strip. | Problem framing, Before vs. After, Why naive fails |
| 3 | **Monumental Stat + Hairline Ledger** | `42%` left colossal hero percentage/number + thin horizontal proportion bar; `58%` right 3 numbered rows (`01`, `02`, `03`) separated solely by `1px` horizontal hairlines. | Data audits, scope & empirical findings |
| 4 | **Full-Bleed Gallery Embed Stage** | Ultra-minimal 1-line top folio (`04 · Title · metric · Fullscreen ↗`) + museum-framed `<iframe>` or live `<canvas>` taking `~84%` of viewport height with soft shadow on warm paper. | Interactive maps, live demos, graphs, prototypes |
| 5 | **Architectural Blueprint + `clip-path` Tabs** | `42%` left oversized mathematical equation / core architecture + citations; `58%` right interactive **Emil `clip-path` duplicated active-tab pill** switching cleanly between 3 hairline spec panels without layout shift. | Math formulation, system architecture, methodology |
| 6 | **Swiss Hairline Columns** | 3 or 4 equal columns separated ONLY by vertical `1px` hairlines (one column subtly accented by typography/top rule), plus an open 2-column horizontal band below. | Scenarios, strategies, comparative pillars |
| 7 | **Hero Trio + Editorial Ledger Table** | Top band: 3 monumental KPI numbers separated by vertical hairlines above a `1.5px solid var(--ink)` rule. Below: clean hairline-only table (`border-collapse: separate`, sticky `<thead>`, `tabular-nums`, subtle tint on lead row, zero outer box). | Main quantitative results & benchmarks |
| 8 | **Custom Editorial SVG Split** | Direct-on-paper `50/50` split separated by 1 vertical hairline (no gray boxes!): bespoke dumbbell/delta chart on left, interactive SVG scatter/Pareto curve on right with hover/focus updating a crisp bottom readout line. | Trade-offs, Pareto frontiers, multi-objective comparisons |
| 9 | **4-Column Micro-Chart Strip** | 4 vertical hairline columns, each stacking: monospace index → short title → inline vector sparkbar/SVG → bold stat → 1-line insight (`≤ 14` words). | Sensitivity analysis, ablation studies, timelines |
| 10 | **Editorial Closing Poster** | Full-bleed monumental 3-line thesis statement over a whisper-subtle vector watermark (`opacity: 0.08`), anchored by a hairline footer with authors and tactile quick-jump pills to key interactive slides for Q&A. | Closing / Q&A slide |

---

## 2. Awwwards Slide-to-Slide Transitions & Emil/Apple Motion Craft

A live presentation is an intentional storytelling stage (10–15 transitions seen once by an audience) — **slides SHOULD have crisp, physical, directional transitions** on both keyboard (`←`/`→`/`Space`) and pointer clicks, governed by Emil Kowalski & Apple fluid-interface principles:

1. **Simultaneous (`Together`):** The outgoing slide exits *while* the incoming slide enters — never wait for the old slide to disappear before showing the new one.
2. **Interruptible:** Pressing `ArrowRight` rapidly twice must cancel in-flight WAAPI animations immediately and cleanly hide skipped slides (zero stuck frames or queued lag!).
3. **Asymmetric timing:** Exit slightly faster (`160–190ms`) than entry (`240–280ms`), total settle `< 320ms`.
4. **Directional truth:** Next enters from right / exits left; Previous enters from left / exits right.
5. **Reduced motion:** Replace spatial travel/wipes with a calm `150ms` opacity crossfade (`prefers-reduced-motion: reduce`).

### Motion Contract Table
| Interaction | Treatment |
| --- | --- |
| **Slide-to-Slide (`←`/`→`/`Space`/Click)** | Choose **1 signature family** below (`Blur-Bridged Glide`, `Clip-Path Curtain Wipe`, or `Apple Depth Push`), `< 280ms`, simultaneous & interruptible. |
| **Internal Slide Beats (optional)** | At most **1 subtle wave** (`Lead 0ms` → `Support 55ms`, max `12px` rise, `220ms var(--ease-out)`) synced to arrival — NEVER a 5-step uniform metronome queue! |
| **Button press (`:active`)** | Instant tactile press: `transform: scale(0.97)` in `140ms var(--ease-out)`. |
| **Interactive tab switch** | **Emil's `clip-path` duplicated overlay pill** (`220ms var(--ease-out)`), retargetable mid-flight via CSS transition. |
| **Overview modal (`O` key)** | Native `<dialog closedby="any">` via `showModal()`, entering from `scale(0.96) + opacity: 0` (`200ms var(--ease-out)`). |
| **Cover vector schematic draw** | One-shot `stroke-dashoffset` draw (`900ms var(--ease-out)`), static under `prefers-reduced-motion: reduce`. |

### Exact CSS Motion Tokens & Rules

```css
:root {
  color-scheme: light;
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
}

/* Tactile button press — NEVER transition: all */
button {
  transition:
    transform 140ms var(--ease-out),
    background-color 180ms ease,
    border-color 180ms ease,
    color 180ms ease;
}
button:active:not(:disabled) {
  transform: scale(0.97);
}

/* Gate ALL hover motion for touch safety */
@media (hover: hover) and (pointer: fine) {
  .dock-btn:hover { background: rgba(17, 17, 15, 0.06); }
  .jump-pill:hover { transform: translateY(-1px); }
}

/* Floating Apple translucent dock — never a full-width opaque strip */
.apple-dock {
  position: fixed;
  bottom: 16px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 40;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 10px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.78);
  backdrop-filter: blur(20px) saturate(180%);
  border: 1px solid rgba(17, 17, 15, 0.10);
  box-shadow: 0 12px 32px -12px rgba(17, 17, 15, 0.16);
}

/* Progress fill uses scaleX (GPU compositor), NEVER width */
.dock-progress-fill {
  display: block;
  width: 100%;
  height: 100%;
  background: var(--accent);
  transform-origin: left center;
  transform: scaleX(0.083);
  transition: transform 200ms var(--ease-out);
}

/* Emil's clip-path duplicated active tab layer */
.clip-tabs-wrap { position: relative; display: inline-flex; }
.clip-tabs-overlay-layer {
  position: absolute;
  inset: 0;
  display: inline-flex;
  background: var(--ink);
  color: var(--paper);
  border-radius: 8px;
  pointer-events: none;
  clip-path: inset(0 66% 0 0 round 8px);
  transition: clip-path 220ms var(--ease-out);
}

/* Native dialog scoped to [open] (modern-web-guidance: dialog) */
dialog#overview-dialog {
  border: 1px solid var(--hairline-strong);
  border-radius: 16px;
  background: var(--paper);
  color: var(--ink);
  overscroll-behavior: contain;
}
dialog#overview-dialog[open] {
  display: flex;
  flex-direction: column;
  opacity: 1;
  transform: scale(1);
  transition: opacity 200ms var(--ease-out), transform 200ms var(--ease-out);
  @starting-style { opacity: 0; transform: scale(0.96); }
}

/* Accessibility & material fallbacks — NEVER global 0.01ms nuke */
@media (prefers-reduced-motion: reduce) {
  button:active:not(:disabled) { transform: none; }
  .clip-tabs-overlay-layer, .dock-progress-fill { transition-duration: 0ms; }
  dialog#overview-dialog[open] { transform: none; transition: opacity 150ms ease; }
}
@media (prefers-reduced-transparency: reduce) {
  .apple-dock { background: #FFFFFF; backdrop-filter: none; }
}
@media (forced-colors: active) {
  :where(a, button, [tabindex]):focus-visible { outline: 3px solid Highlight; }
}
```

### Three Signature Interruptible Slide-to-Slide Transition Engines (WAAPI)

Pick **one** `TRANSITION_STYLE` (`'blur-glide'`, `'curtain-wipe'`, or `'depth-push'`) to match the deck's personality. All three animate outgoing + incoming slides **simultaneously**, work smoothly on keyboard and clicks, and survive rapid-fire key spamming cleanly:

```js
const TRANSITION_STYLE = 'curtain-wipe'; // 'blur-glide' | 'curtain-wipe' | 'depth-push'
const EASE_OUT = 'cubic-bezier(0.23, 1, 0.32, 1)';
const EASE_IN_OUT = 'cubic-bezier(0.77, 0, 0.175, 1)';
let runningAnims = [];
let exitingSlide = null;

function flushTransition() {
  runningAnims.forEach((a) => a.cancel());
  runningAnims = [];
  if (exitingSlide) {
    exitingSlide.classList.remove('is-exiting');
    exitingSlide.style.zIndex = '';
    exitingSlide = null;
  }
}

function goToSlide(nextIdx) {
  if (nextIdx === current || nextIdx < 0 || nextIdx >= slides.length) return;
  const dir = nextIdx > current ? 1 : -1;
  flushTransition();

  const outgoing = slides[current];
  const incoming = slides[nextIdx];
  current = nextIdx;

  outgoing.classList.remove('is-active');
  outgoing.classList.add('is-exiting'); // keeps display: flex during exit!
  outgoing.style.zIndex = '1';
  incoming.classList.add('is-active');
  incoming.style.zIndex = '2';
  exitingSlide = outgoing;
  updateChrome();

  const cleanup = () => {
    outgoing.classList.remove('is-exiting');
    outgoing.style.zIndex = '';
    incoming.style.zIndex = '';
    if (exitingSlide === outgoing) exitingSlide = null;
  };

  // Reduced motion: calm opacity crossfade only
  if (prefersReducedMotion) {
    const aOut = outgoing.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 150, easing: 'ease' });
    const aIn = incoming.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150, easing: 'ease' });
    runningAnims = [aOut, aIn];
    aIn.onfinish = cleanup;
    return;
  }

  let outFrames, inFrames, outOpts, inOpts;
  if (TRANSITION_STYLE === 'curtain-wipe') {
    // Architectural paper wipe + gentle depth recede
    outFrames = [
      { transform: 'scale(1)', opacity: 1 },
      { transform: 'scale(0.98)', opacity: 0.35 },
    ];
    inFrames = dir > 0
      ? [{ clipPath: 'inset(0 0 0 100%)' }, { clipPath: 'inset(0 0 0 0%)' }]
      : [{ clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)' }];
    outOpts = { duration: 240, easing: EASE_OUT, fill: 'forwards' };
    inOpts = { duration: 280, easing: EASE_IN_OUT };
  } else if (TRANSITION_STYLE === 'depth-push') {
    // Apple Keynote fluid depth push
    outFrames = [
      { transform: 'translateX(0) scale(1)', opacity: 1 },
      { transform: `translateX(${-24 * dir}px) scale(0.96)`, opacity: 0 },
    ];
    inFrames = [
      { transform: `translateX(${36 * dir}px) scale(1.01)`, opacity: 0 },
      { transform: 'translateX(0) scale(1)', opacity: 1 },
    ];
    outOpts = { duration: 190, easing: EASE_OUT, fill: 'forwards' };
    inOpts = { duration: 260, easing: EASE_OUT };
  } else {
    // Emil's Blur-Bridged Editorial Glide (masks crossfade seam with subtle 2px blur)
    outFrames = [
      { transform: 'translateX(0)', opacity: 1, filter: 'blur(0px)' },
      { transform: `translateX(${-18 * dir}px)`, opacity: 0, filter: 'blur(2px)' },
    ];
    inFrames = [
      { transform: `translateX(${26 * dir}px)`, opacity: 0, filter: 'blur(2px)' },
      { transform: 'translateX(0)', opacity: 1, filter: 'blur(0px)' },
    ];
    outOpts = { duration: 170, easing: EASE_OUT, fill: 'forwards' };
    inOpts = { duration: 250, easing: EASE_OUT };
  }

  const aOut = outgoing.animate(outFrames, outOpts);
  const aIn = incoming.animate(inFrames, inOpts);
  runningAnims = [aOut, aIn];

  // Optional subtle Lead -> Support arrival wave (max 1 extra 55ms beat, never a slow queue)
  const supportEl = incoming.querySelector('[data-beat="support"]');
  if (supportEl && TRANSITION_STYLE !== 'curtain-wipe') {
    const aSup = supportEl.animate(
      [
        { opacity: 0, transform: `translateY(10px)` },
        { opacity: 1, transform: 'translateY(0)' },
      ],
      { duration: 220, delay: 55, easing: EASE_OUT, fill: 'backwards' }
    );
    runningAnims.push(aSup);
  }

  aIn.onfinish = cleanup;
}
```

*(CSS requirement for simultaneous exit + enter: `.slide.is-active, .slide.is-exiting { display: flex; }` and `.slide.is-exiting { pointer-events: none; }` so outgoing content never intercepts clicks during the 170–240ms exit!)*

*(Optional progressive enhancement: if using `document.startViewTransition` for shared folio/accent morphs, check `if (document.startViewTransition && !prefersReducedMotion)` and always keep the WAAPI engine above as the seamless fallback.)*
