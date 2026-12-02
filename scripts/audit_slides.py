#!/usr/bin/env python3
"""Objective technical guardian for HTML slide decks (light palette, WCAG, Emil Kowalski, syntax).

Validates objective technical guardrails and the 100% light-palette constraint without
enforcing a single visual style, fixed class/variable names, or banning valid creative
choices (refined Bento, daylight glass, pastel/tinted light surfaces, or editorial purple/lilac).

Usage:
    python3 scripts/audit_slides.py path/to/slides.html
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


# Minimum relative luminance for a genuinely light slide/canvas background.
# Allows rich editorial pastels (e.g., soft lavender #D8CCF0 ~0.64, kraft sand #E6D5C3 ~0.68,
# celadon #C8DFD0 ~0.70) while catching dark and muddy mid-tone backgrounds.
MIN_LIGHT_SURFACE_LUMINANCE = 0.50

SURFACE_VAR_RE = re.compile(
    r"^--(?:bg|paper|surface|canvas|ground|slide-bg)(?:[-_][a-z0-9-]+)?$",
    re.I,
)
SURFACE_EXCLUDE_RE = re.compile(
    r"(?:accent|ink|text|fg|border|hairline|line|shadow|overlay|backdrop|active|pill|btn|button|badge|chip|dark|inverse|code|tooltip)",
    re.I,
)
PRIMARY_INK_VAR_RE = re.compile(
    r"^--(?:ink|text|fg|color-text)(?:[-_](?:primary|main|strong|default|1))?$",
    re.I,
)
SECONDARY_INK_VAR_RE = re.compile(
    r"^--(?:(?:ink|text|fg)[-_](?:2|3|secondary|muted|subtle|soft|caption|meta|label)|muted)$",
    re.I,
)

LAYOUT_PROPS = ("width", "height", "top", "left", "right", "bottom", "margin", "padding")

PURPLE_PINK_SLOP_GRADIENT_RE = re.compile(
    r"(?:bg-gradient-to-|linear-gradient|radial-gradient|conic-gradient)\([^;{}]*?"
    r"(?:#6366f1|#818cf8|#4f46e5|#8b5cf6|#a855f7|#7c3aed|#9333ea|purple|indigo|violet)"
    r"[^;{}]*?"
    r"(?:#ec4899|#f472b6|#d946ef|#c084fc|#a855f7|#8b5cf6|pink|magenta|fuchsia|purple|violet)",
    re.I | re.S,
)


def strip_css_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def hex_to_rgb(hex_str: str) -> tuple[int, int, int] | None:
    s = hex_str.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    elif len(s) == 8:
        # Ignore alpha byte for opaque-surface luminance checks if alpha is high
        alpha = int(s[6:8], 16)
        if alpha < 220:
            return None
        s = s[:6]
    if len(s) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", s):
        return None
    return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def channel(c: int) -> float:
        v = c / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(hex1: str, hex2: str) -> float | None:
    rgb1 = hex_to_rgb(hex1)
    rgb2 = hex_to_rgb(hex2)
    if not rgb1 or not rgb2:
        return None
    l1 = relative_luminance(rgb1)
    l2 = relative_luminance(rgb2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def extract_css_vars(css: str) -> dict[str, str]:
    vars_found: dict[str, str] = {}
    for m in re.finditer(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;{}]+);", css):
        vars_found[m.group(1).strip()] = m.group(2).strip()
    return vars_found


def resolve_hex(value: str, css_vars: dict[str, str], depth: int = 0) -> str | None:
    if depth > 4:
        return None
    v = value.strip()
    var_match = re.search(r"var\(\s*(--[a-zA-Z0-9_-]+)(?:\s*,\s*([^)]+))?\)", v)
    if var_match:
        ref_name = var_match.group(1)
        if ref_name in css_vars:
            return resolve_hex(css_vars[ref_name], css_vars, depth + 1)
        if var_match.group(2):
            return resolve_hex(var_match.group(2), css_vars, depth + 1)
        return None
    hex_match = re.search(r"#[0-9a-fA-F]{3,8}\b", v)
    if hex_match and hex_to_rgb(hex_match.group(0)):
        return hex_match.group(0)
    return None


def iter_css_rules(css: str):
    """Yield (selector, body) pairs for top-level and nested CSS rules (skipping @-rule wrappers)."""
    clean = strip_css_comments(css)
    # Remove @keyframes blocks so keyframe stops aren't mistaken for selectors
    clean = re.sub(r"@keyframes\s+[^{]+\{(?:[^{}]|\{[^{}]*\})*\}", "", clean, flags=re.I | re.S)
    for m in re.finditer(r"([^{}@;]+)\{([^{}]*)\}", clean):
        sel = " ".join(m.group(1).strip().split())
        body = m.group(2)
        if sel and not sel.startswith("@"):
            yield sel, body


def eval_clamp_1280(min_px: float, mid_val: float, mid_unit: str, max_px: float) -> float:
    if mid_unit == "vw":
        mid_px = mid_val * 12.8
    elif mid_unit == "vh":
        mid_px = mid_val * 7.2
    else:
        mid_px = mid_val
    return max(min_px, min(max_px, mid_px))


def audit_html(path: Path) -> tuple[list[str], list[str]]:
    fails: list[str] = []
    warns: list[str] = []

    raw = path.read_text(encoding="utf-8")
    styles_raw = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", raw, flags=re.S | re.I))
    styles = strip_css_comments(styles_raw)
    scripts = re.findall(
        r"<script(?![^>]*type=[\"']application/json[\"'])[^>]*>(.*?)</script>",
        raw,
        flags=re.S | re.I,
    )
    json_blocks = re.findall(
        r"<script[^>]*type=[\"']application/json[\"'][^>]*>(.*?)</script>",
        raw,
        flags=re.S | re.I,
    )
    no_script = re.sub(r"<script[^>]*>.*?</script>", "", raw, flags=re.S | re.I)

    # 1. Light palette enforcement (the ONLY aesthetic constraint)
    if not re.search(r"color-scheme\s*:\s*light\b", styles, flags=re.I):
        fails.append("Missing `color-scheme: light;` declaration in CSS.")
    if re.search(r"color-scheme\s*:\s*dark\b", styles, flags=re.I):
        fails.append("Forbidden `color-scheme: dark` found — all slides must use light palettes.")

    css_vars = extract_css_vars(styles)
    light_surfaces: list[tuple[str, str]] = []

    for var_name, val in css_vars.items():
        if SURFACE_VAR_RE.match(var_name) and not SURFACE_EXCLUDE_RE.search(var_name):
            hx = resolve_hex(val, css_vars)
            if hx:
                rgb = hex_to_rgb(hx)
                if rgb:
                    lum = relative_luminance(rgb)
                    if lum < MIN_LIGHT_SURFACE_LUMINANCE:
                        fails.append(
                            f"Dark surface token `{var_name}: {hx}` (luminance {lum:.2f} < {MIN_LIGHT_SURFACE_LUMINANCE:.2f}) — every slide must stay on a light palette."
                        )
                    else:
                        light_surfaces.append((var_name, hx))

    # Also check direct dark background declarations on html, body, or slide containers
    body_bg_hex: str | None = None
    body_fg_hex: str | None = None
    for sel, body in iter_css_rules(styles):
        is_slide_or_root = bool(
            re.search(r"(?:^|[\s,>])(?:html|body|\.slide\b|\[data-slide[^\]]*\]|\.slide[-_][a-z0-9-]+)", sel, flags=re.I)
        )
        if not is_slide_or_root:
            continue
        # Skip sub-elements inside slides (e.g. `.slide button`, `.slide .badge`)
        if re.search(r"(?:\.slide\b|\[data-slide[^\]]*\])\s+\S", sel, flags=re.I):
            continue

        bg_match = re.search(r"background(?:-color)?\s*:\s*([^;]+);", body, flags=re.I)
        if bg_match and "gradient(" not in bg_match.group(1).lower():
            hx = resolve_hex(bg_match.group(1), css_vars)
            if hx:
                rgb = hex_to_rgb(hx)
                if rgb:
                    lum = relative_luminance(rgb)
                    if lum < MIN_LIGHT_SURFACE_LUMINANCE:
                        fails.append(
                            f"Dark slide/canvas background on `{sel}` (`{hx}`, luminance {lum:.2f} < {MIN_LIGHT_SURFACE_LUMINANCE:.2f}) — all slides must use light palettes."
                        )
                    elif re.search(r"\bbody\b", sel, flags=re.I) and body_bg_hex is None:
                        body_bg_hex = hx

        if re.search(r"\bbody\b", sel, flags=re.I):
            fg_match = re.search(r"(?<![a-z-])color\s*:\s*([^;]+);", body, flags=re.I)
            if fg_match and body_fg_hex is None:
                body_fg_hex = resolve_hex(fg_match.group(1), css_vars)

        # Floating-card slide check (only on slide container itself, never cards inside slides)
        is_slide_container = bool(re.search(r"(?:^|[\s,>])(?:\.slide\b|\[data-slide[^\]]*\])(?:\s*$|\s*,)", sel, flags=re.I))
        if is_slide_container and re.search(r"border-radius\s*:\s*(?:[1-9]\d*(?:\.\d+)?(?:px|rem|em))", body, flags=re.I):
            fails.append(
                f"Slide container `{sel}` has a `border-radius` (floating-card slide slop) — slides must be full-bleed `100vw × 100dvh`."
            )

    # 2. WCAG contrast checks against primary light ground
    primary_bg = body_bg_hex or (light_surfaces[0][1] if light_surfaces else None)
    if primary_bg:
        checked_vars: set[str] = set()
        for var_name, val in css_vars.items():
            hx = resolve_hex(val, css_vars)
            if not hx:
                continue
            if PRIMARY_INK_VAR_RE.match(var_name):
                cr = contrast_ratio(primary_bg, hx)
                checked_vars.add(var_name)
                if cr is not None and cr < 7.0:
                    fails.append(
                        f"Low primary contrast: `{var_name}` ({hx}) on `{primary_bg}` = {cr:.2f}:1 (required >= 7.0:1)."
                    )
            elif SECONDARY_INK_VAR_RE.match(var_name):
                cr = contrast_ratio(primary_bg, hx)
                checked_vars.add(var_name)
                if cr is not None and cr < 4.5:
                    fails.append(
                        f"Low secondary contrast: `{var_name}` ({hx}) on `{primary_bg}` = {cr:.2f}:1 (required >= 4.5:1)."
                    )
        if body_fg_hex and not checked_vars:
            cr = contrast_ratio(primary_bg, body_fg_hex)
            if cr is not None and cr < 7.0:
                fails.append(
                    f"Low body text contrast: `{body_fg_hex}` on `{primary_bg}` = {cr:.2f}:1 (required >= 7.0:1)."
                )

    # 3. Emil Kowalski Design-Engineering technical hygiene
    if re.search(r"transition(?:-property)?\s*:\s*all\b", styles, flags=re.I):
        fails.append("Forbidden `transition: all` found — explicitly list GPU properties (`transform`, `opacity`, `clip-path`).")

    if re.search(r"scale(?:3d)?\(\s*0(?:\.0+)?(?:\s*,|\s*\))", styles, flags=re.I):
        fails.append("Forbidden `scale(0)` found — nothing appears from nothing; start from `scale(0.92–0.96)` + `opacity: 0`.")

    if re.search(
        r"(?:transition|animation)(?:-timing-function)?\s*:[^;{}]*\bease-in\b(?!-out)",
        styles,
        flags=re.I,
    ):
        fails.append("Forbidden `ease-in` timing function in CSS — `ease-in` feels sluggish; use a custom `ease-out` or `ease-in-out` curve.")

    for idx, sb in enumerate(scripts, 1):
        sb_no_comments = re.sub(r"//[^\n]*|/\*.*?\*/", "", sb, flags=re.S)
        if re.search(r"easing\s*:\s*['\"]ease-in['\"]", sb_no_comments, flags=re.I):
            fails.append(f"Forbidden `easing: 'ease-in'` in <script> #{idx} — use strong custom `ease-out` or `ease-in-out`.")
        if re.search(
            r"(?:pointermove|touchmove|mousemove)[\s\S]{0,400}?\.style\.setProperty\(\s*['\"]--",
            sb_no_comments,
            flags=re.I,
        ):
            warns.append(
                f"CSS variable mutation (`setProperty('--...')`) inside move handler in <script> #{idx} — mutating parent CSS variables recalculates styles for all children; set `element.style.transform` directly."
            )

    if re.search(r"(?:animation|transition)-duration\s*:\s*0\.01ms\s*!important", styles, flags=re.I):
        fails.append("Global `0.01ms !important` reduced-motion nuke detected — use calm opacity fallbacks and disable only spatial travel.")

    if "prefers-reduced-motion" not in styles:
        fails.append("Missing `@media (prefers-reduced-motion: reduce)` handling.")

    # Layout-property transition warning
    for m in re.finditer(r"transition(?:-property)?\s*:\s*([^;{}]+);", styles, flags=re.I):
        decl = m.group(1)
        hit_props = [p for p in LAYOUT_PROPS if re.search(rf"\b{p}\b", decl, flags=re.I)]
        if hit_props:
            warns.append(
                f"Layout property transition detected ({', '.join(hit_props)}) — prefer GPU compositor properties (`transform`, `opacity`, `clip-path`)."
            )
            break

    # Touch hover gating check (only warn if :hover rules actually exist)
    if re.search(r":hover\b", styles, flags=re.I) and not re.search(
        r"@media\s*\(\s*hover\s*:\s*hover\s*\)\s*and\s*\(\s*pointer\s*:\s*fine\s*\)",
        styles,
        flags=re.I,
    ):
        warns.append("`:hover` styles found without `@media (hover: hover) and (pointer: fine)` touch-safety gating.")

    if ":active" not in styles or not re.search(r"scale\(\s*0\.9\d*\s*\)", styles):
        warns.append("Missing tactile button press feedback (`:active { transform: scale(0.97); }`).")

    if "cubic-bezier(" not in styles and not any("cubic-bezier(" in sb for sb in scripts):
        warns.append("No custom `cubic-bezier(...)` easing curve found — built-in CSS easings are too weak (Emil Kowalski).")

    # 4. Surgical anti-slop (ONLY genuine AI SaaS neon purple-pink gradient cliché)
    if PURPLE_PINK_SLOP_GRADIENT_RE.search(styles):
        fails.append("Generic AI-slop neon purple/indigo-to-pink gradient detected — use bespoke light surfaces and pigments.")

    # 5. Legibility floor check on body/prose clamp() declarations
    for sel, body in iter_css_rules(styles):
        if not re.search(r"\b(?:body|p|li|\.body|\.prose)\b", sel, flags=re.I):
            continue
        clamp_m = re.search(
            r"font-size\s*:\s*clamp\(\s*(\d+(?:\.\d+)?)px\s*,\s*(\d+(?:\.\d+)?)(vw|vh|px)\s*,\s*(\d+(?:\.\d+)?)px\s*\)",
            body,
            flags=re.I,
        )
        if clamp_m:
            px_1280 = eval_clamp_1280(
                float(clamp_m.group(1)),
                float(clamp_m.group(2)),
                clamp_m.group(3),
                float(clamp_m.group(4)),
            )
            if px_1280 < 16.0:
                fails.append(f"Body text `{sel}` computes to {px_1280:.1f}px at 1280×720 (minimum readable floor >= 16px).")
            elif px_1280 < 18.0:
                warns.append(f"Body text `{sel}` computes to {px_1280:.1f}px at 1280×720 (aim >= 18–20px for crisp readability).")

    # 6. Severe wall-of-text check per slide (supports class="slide" OR data-slide)
    slide_chunks = re.findall(
        r"<(?:section|article|div)[^>]*(?:class=[\"'][^\"']*\bslide\b[^\"']*[\"']|data-slide(?:\s*=|\s|>))[^>]*>(.*?)</(?:section|article|div)>",
        no_script,
        flags=re.S | re.I,
    )
    for idx, chunk in enumerate(slide_chunks, 1):
        clean = re.sub(r"<svg[^>]*>.*?</svg>", " ", chunk, flags=re.S | re.I)
        clean = re.sub(r"<table[^>]*>.*?</table>", " ", clean, flags=re.S | re.I)
        clean = re.sub(
            r"<div[^>]*\bhidden(?:=[\"'][^\"']*[\"'])?[^>]*>.*?</div>",
            " ",
            clean,
            flags=re.S | re.I,
        )
        clean = re.sub(r"<[^>]+>", " ", clean)
        words = re.findall(r"\b\w+\b", clean, flags=re.U)
        if len(words) > 140:
            warns.append(
                f"Slide {idx:02d} has {len(words)} prose words (excluding tables/SVGs) — keep spoken-keynote copy concise."
            )

    # 7. JSON and JS syntax checks
    for i, jb in enumerate(json_blocks, 1):
        try:
            json.loads(jb)
        except json.JSONDecodeError as exc:
            fails.append(f"Invalid JSON in embedded script #{i}: {exc}")

    for i, sb in enumerate(scripts, 1):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write(sb)
            tmp_path = Path(tf.name)
        try:
            res = subprocess.run(["node", "--check", str(tmp_path)], capture_output=True, text=True, check=False)
            if res.returncode != 0:
                fails.append(f"JS syntax error in <script> #{i}: {res.stderr.strip()}")
        except FileNotFoundError:
            warns.append("`node` not found; skipped JS syntax validation.")
            break
        finally:
            tmp_path.unlink(missing_ok=True)

    return fails, warns


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/audit_slides.py <slides.html>", file=sys.stderr)
        return 2
    target = Path(sys.argv[1])
    if not target.exists():
        print(f"Error: file not found: {target}", file=sys.stderr)
        return 2

    fails, warns = audit_html(target)
    print(f"=== Slide Technical Audit: {target.name} ===")
    if fails:
        print(f"\nFAIL ({len(fails)}):")
        for f in fails:
            print(f"  [x] {f}")
    if warns:
        print(f"\nWARN ({len(warns)}):")
        for w in warns:
            print(f"  [!] {w}")
    if not fails and not warns:
        print("PASS: 0 fails, 0 warns.")
    elif not fails:
        print("\nPASS (with warnings — review above).")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
