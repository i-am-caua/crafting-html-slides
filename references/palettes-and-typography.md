# Projector-Safe Light Palettes & Editorial Typography

Projectors wash out low-contrast grays, distort saturated neon hues, and create optical glare on pure `#FFFFFF` + `#000000` extremes. Every palette below uses a **physical paper ground**, **carbon/charcoal ink (`> 13:1`)**, and **two disciplined accents** that preserve crisp WCAG AA/AAA contrast in sunlit classrooms.

---

## 1. Crafting a Fresh, Subject-Authentic Light Palette

**Do NOT lock every presentation into one default palette.** Treat each presentation like a bespoke print monograph whose colors come directly from its subject's physical materials, mood, and domain.

### The Four-Step Palette Formula (Invent Freely Within Contrast Math)
1. **Choose a tinted light paper ground (`--paper`, relative luminance `≥ 0.78`):**
   - Pick a subtle temperature that fits the topic — warm limestone/bone for humanities & architecture, crisp mineral mist/chalk for water & healthcare, pale warm alabaster for engineering, soft oat/sand for climate & economics, cool archival white-gray for software.
   - Avoid blinding pure `#FFFFFF` on `#000000` (causes optical halation on bright projectors) and cold `#F4F7FB` Tailwind dashboard gray.
2. **Derive a matching deep tonal ink (`--ink` `≥ 13:1`, `--ink-2` `≥ 8:1`, `--ink-3` `≥ 5.5:1`):**
   - Never default blindly to flat `#000000` or washed-out `#64748B`. Tint the dark charcoal slightly toward your subject's hue family (petrol-black, espresso-black, pine-black, burgundy-charcoal, graphite-navy).
3. **Pick 1 signature pigment accent (`--accent`, `≥ 4.5:1` vs. `--paper`):**
   - Choose a saturated, print-worthy pigment tied to the topic — never a generic neon purple/indigo gradient.
4. **Add at most 1 counterpoint accent (`--signal`, `≥ 4.5:1` vs. `--paper`):**
   - Reserved strictly for contrast, warnings, baselines, or key data tension (`< 10%` of slide surface area).

### Diverse Inspiration Seeds *(Adapt or Invent — Never Blindly Default to Row 1)*

| Subject World | Paper (`--paper`) | Tinted Ink (`--ink` / `--ink-2` / `--ink-3`) | Primary Pigment (`--accent`) | Counterpoint (`--signal`) |
| --- | --- | --- | --- | --- |
| **Water / Hydraulics / Ocean** | `#F2F6F6` *(mineral mist)* | `#0E1D21` / `#2A4248` / `#466168` | `#005F73` *(Prussian teal)* | `#BB3E03` *(rust copper)* |
| **Urbanism / Architecture / Earth** | `#F8F4EC` *(warm limestone)* | `#1B1714` / `#443C35` / `#61564C` | `#B8421B` *(terracotta)* | `#2D5A3D` *(olive pine)* |
| **Law / Economics / Editorial** | `#F7F4EE` *(archival parchment)* | `#1A1415` / `#433638` / `#625154` | `#7A1C24` *(deep oxblood)* | `#9A6700` *(antique brass)* |
| **Climate / Ecology / Agronomy** | `#F5F6F1` *(pale oat-sage)* | `#131C16` / `#324438` / `#4C6153` | `#0E6245` *(botanical spruce)* | `#B45309` *(harvest ochre)* |
| **Medicine / Biotech / Health** | `#F4F7F6` *(clinical alabaster)* | `#101E20` / `#304548` / `#4A6266` | `#0F5C6E` *(deep cerulean)* | `#C03221` *(arterial coral)* |
| **Computer Science / Design** | `#F4F4F1` *(gallery chalk)* | `#121316` / `#363940` / `#525660` | `#002FA7` *(Yves Klein blue)* | `#C2410C` *(burnt orange)* |
| **Energy / Operations / Hardware** | `#F6F4EF` *(warm alabaster)* | `#11110F` / `#3A3935` / `#57564F` | `#0B4FFF` *(ultramarine)* | `#C83219` *(signal vermilion)* |
| **History / Culture / Publishing** | `#F9F6F0` *(cream bookstock)* | `#1E1916` / `#4A4039` / `#665950` | `#1D4E5F` *(slate indigo-teal)* | `#9E2A2B` *(crimson ink)* |

*(Always run `python3 scripts/audit_slides.py` after inventing a custom palette — it verifies your exact WCAG contrast ratios mathematically!)*

### Hard Contrast Rules (Never Violate)
1. **Primary text vs. background:** `≥ 12:1` (never pure `#000000` on `#FFFFFF`; never muted `#64748B` for body prose).
2. **Secondary / muted labels vs. background:** `≥ 4.5:1` minimum (aim `≥ 6:1` for projector rooms with open blinds).
3. **Color is never the sole channel:** Always pair accent hue with line pattern (solid vs. dashed), geometry (circle vs. triangle/diamond), weight, or explicit text label (`+9,39%`, `−51%`).
4. **Never place light-tint text (`#93C5FD`, `#FCA5A5`, `#94A3B8`) on light paper.**

---

## 2. Editorial Font Pairings (Online & 100% Offline-Safe)

Match the typography voice to the deck's domain, and **always verify offline fallback fidelity** if the deck may run from `file://` on a classroom PC without internet.

| Domain | Display / Headline Voice | Accent Contrast (1 keyword/title) | Body / UI Copy | Data / Equations / Code |
| --- | --- | --- | --- | --- |
| **Scientific / Engineering / OR** | `"Plus Jakarta Sans"`, `"Space Grotesk"`, `"Noto Sans"`, `"Helvetica Neue"` | `"Instrument Serif"`, `"Newsreader"`, `"Liberation Serif"`, `Georgia` *(italic 400)* | `"Plus Jakarta Sans"`, `"Noto Sans"`, `"Cantarell"`, `system-ui` | `"JetBrains Mono"`, `"IBM Plex Mono"`, `"DejaVu Sans Mono"`, `ui-monospace` |
| **Editorial / Architecture / Strategy** | `"Fraunces"`, `"Newsreader"`, `"Playfair Display"`, `"Liberation Serif"`, `Georgia` | Italic weight of display serif | `"DM Sans"`, `"Source Sans 3"`, `"Noto Sans"`, `system-ui` | `"IBM Plex Mono"`, `"DejaVu Sans Mono"`, `ui-monospace` |
| **Software / Systems / Product** | `"Geist"`, `"Satoshi"`, `"Archivo"`, `"Noto Sans"`, `"Helvetica Neue"` | `"Instrument Serif"`, `Georgia` *(italic)* or uppercase tight mono | `"Geist"`, `"Noto Sans"`, `"Cantarell"`, `system-ui` | `"Geist Mono"`, `"JetBrains Mono"`, `ui-monospace` |

### Offline Rule
- When the presentation must work **100% offline (`file://` safe)**, NEVER depend on external CDN `<link>` tags that stall or fail in a lecture hall! Inspect locally installed fonts first (`fc-list : family` on Linux) or build an intentional stack starting with high-character editorial faces and landing gracefully on crisp locally available fonts (`"Noto Sans"`, `"Cantarell"`, `"Liberation Serif"`, `"DejaVu Sans Mono"`, `Georgia`, `system-ui`).
- When online delivery is explicitly approved, load at most **2 font families** (weights `400, 600, 700, 800` + `400i` for editorial serif) with `display=swap`.

---

## 3. Projector Type Scale & Optical Sizing (`1280×720` Baseline)

Follow Apple's optical sizing discipline (`apple-design`): **tighter negative tracking and tighter leading as text grows; neutral/slightly open tracking and sturdy weights as text shrinks.**

| Role | Size (`clamp()` for 16:9) | Weight | Line Height | Tracking | Projector Floor (`1280×720`) |
| --- | --- | ---: | ---: | ---: | ---: |
| **Cover Display (`h1`)** | `clamp(44px, 5.2vw, 78px)` | `700–800` | `0.98–1.04` | `-0.04em` | `≥ 48px` |
| **Slide Headline (`h2`)** | `clamp(36px, 4.0vw, 58px)` | `700–800` | `1.04–1.10` | `-0.035em` | `≥ 38px` |
| **Monumental Stat / KPI** | `clamp(56px, 6.4vw, 104px)` | `700` | `0.94` | `-0.045em` | `≥ 60px` |
| **Editorial Serif Italic Accent** | `1.06em` of parent heading | `400 italic` | inherit | `-0.015em` | Same as headline |
| **Subheading (`h3`)** | `clamp(22px, 2.0vw, 30px)` | `700` | `1.18` | `-0.02em` | `≥ 22px` |
| **Body Prose & List Items** | `clamp(20px, 1.75vw, 26px)` | `400–500` | `1.38–1.46` | `-0.005em` | **`≥ 20px` (NEVER `< 20px`!)** |
| **Table Cells (`td`, `th`)** | `clamp(18px, 1.45vw, 22px)` | `500–700` | `1.25` | `0` (`tabular-nums`) | **`≥ 18px`** |
| **Folio Kickers & Axis Labels** | `clamp(14px, 1.05vw, 16px)` | `700` | `1.2` | `+0.06em` (uppercase) | **`≥ 14px`** |

### Typographic Craft Rules
- **Forbid weights `100`, `200`, `300`** on projectors — thin strokes disappear against ambient light.
- **Always apply `font-variant-numeric: tabular-nums`** to every KPI, table column, equation index, and slide counter (`04 / 12`) so digits align vertically and never jitter when updated.
- **Use an editorial italic serif accent (`<em class="serif">`) on ONE pivotal word** per major headline to create unmistakable magazine-grade tension without adding visual clutter.
