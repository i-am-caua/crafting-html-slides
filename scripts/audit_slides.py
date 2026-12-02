#!/usr/bin/env python3
"""Auditoria automatizada anti-slop, contraste, tipografia e motion para slides HTML.

Uso:
    python3 scripts/audit_slides.py caminho/para/slides.html
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


PURPLE_SLOP_HEXES = {
    "#6366f1", "#818cf8", "#4f46e5", "#4338ca",
    "#8b5cf6", "#a78bfa", "#7c3aed", "#6d28d9",
    "#a855f7", "#c084fc", "#9333ea", "#ec4899", "#d946ef",
}


def hex_to_rgb(hex_str: str) -> tuple[int, int, int] | None:
    s = hex_str.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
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
    for m in re.finditer(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);", css):
        vars_found[m.group(1).strip()] = m.group(2).strip()
    return vars_found


def audit_html(path: Path) -> tuple[list[str], list[str]]:
    fails: list[str] = []
    warns: list[str] = []

    raw = path.read_text(encoding="utf-8")
    styles = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", raw, flags=re.S | re.I))
    scripts = re.findall(r"<script(?![^>]*type=[\"']application/json[\"'])[^>]*>(.*?)</script>", raw, flags=re.S | re.I)
    json_blocks = re.findall(r"<script[^>]*type=[\"']application/json[\"'][^>]*>(.*?)</script>", raw, flags=re.S | re.I)
    no_script = re.sub(r"<script[^>]*>.*?</script>", "", raw, flags=re.S | re.I)

    # 1. Light theme check
    if "color-scheme: light" not in styles.lower():
        fails.append("Missing `color-scheme: light;` declaration in CSS.")

    # 2. Emil motion rules
    if re.search(r"transition\s*:\s*all\b", styles, flags=re.I):
        fails.append("Forbidden `transition: all` found — specify exact properties (`transform`, `opacity`, etc.).")

    if re.search(r"scale\(\s*0(?:\.0+)?\s*\)", styles, flags=re.I):
        fails.append("Forbidden `scale(0)` entrance found — start from `scale(0.95)` + `opacity: 0`.")

    if re.search(r"animation-duration\s*:\s*0\.01ms\s*!important", styles, flags=re.I):
        fails.append("Global `animation-duration: 0.01ms !important` nuke in reduced-motion — use purposeful reduced-motion overrides.")

    if "prefers-reduced-motion" not in styles:
        fails.append("Missing `@media (prefers-reduced-motion: reduce)` handling.")

    if not re.search(r"@media\s*\(\s*hover\s*:\s*hover\s*\)\s*and\s*\(\s*pointer\s*:\s*fine\s*\)", styles):
        warns.append("Hover transitions are not gated behind `@media (hover: hover) and (pointer: fine)`.")

    if ":active" not in styles or "scale(0.9" not in styles:
        warns.append("Missing tactile button press feedback (`:active { transform: scale(0.97); }`).")

    if "cubic-bezier(0.23, 1, 0.32, 1)" not in styles and "--ease-out" not in styles:
        warns.append("Missing custom `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` motion token.")

    if re.search(r"transition\s*:[^;]*\bwidth\b", styles, flags=re.I):
        warns.append("Animating `width` detected in CSS transitions — prefer GPU `transform: scaleX()`.")

    # 3. Anti-slop palette & card checks
    lower_css = styles.lower()
    found_purple = sorted({hx for hx in PURPLE_SLOP_HEXES if hx in lower_css})
    if found_purple:
        fails.append(f"AI-slop purple/indigo/pink hexes detected: {', '.join(found_purple)}.")

    if re.search(r"bg-gradient-to-|linear-gradient\([^)]*(?:purple|indigo|violet|#6366f1|#8b5cf6|#a855f7)", raw, flags=re.I):
        fails.append("Purple/violet gradient slop detected.")

    big_radius_hits = re.findall(r"border-radius\s*:\s*(2[0-9]|3[0-9])px", styles)
    if len(big_radius_hits) >= 4:
        warns.append(f"Heavy rounded-box usage detected ({len(big_radius_hits)} rules with border-radius >= 20px) — check for Cardocalypse.")

    if re.search(r"\.slide\s*\{[^}]*border-radius\s*:\s*[1-9]", styles, flags=re.S):
        fails.append("The `.slide` container itself has a `border-radius` (floating-card slide slop) — slides should be full-bleed.")

    if re.search(r"radial-gradient\([^)]+\)[^;]*linear-gradient\([^)]*1px", styles, flags=re.S):
        warns.append("Decorative orb + faint grid background slop detected.")

    # 4. Contrast ratio check on declared CSS vars
    css_vars = extract_css_vars(styles)
    bg_hex = None
    for k in ("--paper", "--bg", "--bg-page", "--canvas", "--surface"):
        if k in css_vars and hex_to_rgb(css_vars[k]):
            bg_hex = css_vars[k]
            break

    if bg_hex:
        bg_lum = relative_luminance(hex_to_rgb(bg_hex))  # type: ignore[arg-type]
        if bg_lum < 0.75:
            fails.append(f"Background `{bg_hex}` luminance ({bg_lum:.2f}) is too dark for a light-theme projector deck (target >= 0.75).")

        for k in ("--ink", "--text-primary", "--ink-2", "--text-secondary", "--ink-3", "--ink-muted", "--text-muted"):
            if k in css_vars and hex_to_rgb(css_vars[k]):
                cr = contrast_ratio(bg_hex, css_vars[k])
                if cr is not None:
                    min_req = 7.0 if k in ("--ink", "--text-primary", "--ink-2", "--text-secondary") else 4.5
                    if cr < min_req:
                        fails.append(f"Low contrast: `{k}` ({css_vars[k]}) on `{bg_hex}` = {cr:.2f}:1 (required >= {min_req:.1f}:1).")

    # 5. Projector typography floor check (evaluates real size at 1280x720!)
    tiny_fonts = re.findall(r"font-size\s*:\s*(1[0-3](?:\.\d+)?|\d(?:\.\d+)?)px", styles)
    if tiny_fonts:
        warns.append(f"Small fixed font sizes found ({len(tiny_fonts)} declarations <= 13px): verify nothing readable on slides is < 14px (body >= 20px).")

    def eval_clamp_1280(min_px: float, mid_val: float, mid_unit: str, max_px: float) -> float:
        if mid_unit == "vw":
            mid_px = mid_val * 12.8
        elif mid_unit == "vh":
            mid_px = mid_val * 7.2
        else:
            mid_px = mid_val
        return max(min_px, min(max_px, mid_px))

    for m in re.finditer(
        r"([^{};]*\b(?:p|li|\.body|\.prose)\b[^{};]*)\{[^}]*font-size\s*:\s*clamp\(\s*(\d+(?:\.\d+)?)px\s*,\s*(\d+(?:\.\d+)?)(vw|vh|px)\s*,\s*(\d+(?:\.\d+)?)px\s*\)",
        styles,
        flags=re.S,
    ):
        sel = " ".join(m.group(1).strip().split())
        px_1280 = eval_clamp_1280(float(m.group(2)), float(m.group(3)), m.group(4), float(m.group(5)))
        if px_1280 < 17.5:
            fails.append(f"Body text `{sel}` computes to {px_1280:.1f}px at 1280×720 (projector floor >= 18px; target >= 20px).")
        elif px_1280 < 20.0:
            warns.append(f"Body text `{sel}` computes to {px_1280:.1f}px at 1280×720 (aim >= 20px for back-row legibility).")

    # 6. Word-count conciseness check per slide (excludes hidden tabpanels, tables, SVGs)
    slide_chunks = re.findall(r"<section[^>]*class=[\"'][^\"']*\bslide\b[^\"']*[\"'][^>]*>(.*?)</section>", no_script, flags=re.S | re.I)
    if not slide_chunks:
        warns.append("No `<section class=\"slide\">` elements detected.")
    else:
        for idx, chunk in enumerate(slide_chunks, 1):
            clean = re.sub(r"<svg[^>]*>.*?</svg>", " ", chunk, flags=re.S | re.I)
            clean = re.sub(r"<table[^>]*>.*?</table>", " ", clean, flags=re.S | re.I)
            # Exclude hidden / inactive tabpanels (only visible panel counts toward on-screen density)
            clean = re.sub(
                r"<div[^>]*\bhidden(?:=[\"'][^\"']*[\"'])?[^>]*>.*?</div>",
                " ",
                clean,
                flags=re.S | re.I,
            )
            clean = re.sub(
                r"<div[^>]*role=[\"']tabpanel[\"'](?![^>]*is-active)[^>]*>.*?</div>\s*(?=<div[^>]*role=[\"']tabpanel[\"']|</div>)",
                " ",
                clean,
                flags=re.S | re.I,
            )
            clean = re.sub(r"<[^>]+>", " ", clean)
            words = re.findall(r"\b\w+\b", clean, flags=re.U)
            if len(words) > 130:
                warns.append(f"Slide {idx:02d} has {len(words)} prose words (excluding tables/SVGs) — aim for <= 65–85 concise spoken-keynote words.")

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
        print("Uso: python3 scripts/audit_slides.py <arquivo_slides.html>", file=sys.stderr)
        return 2
    target = Path(sys.argv[1])
    if not target.exists():
        print(f"Erro: arquivo não encontrado: {target}", file=sys.stderr)
        return 2

    fails, warns = audit_html(target)
    print(f"=== Auditoria Editorial de Slides: {target.name} ===")
    if fails:
        print(f"\nFAIL ({len(fails)}):")
        for f in fails:
            print(f"  [x] {f}")
    if warns:
        print(f"\nWARN ({len(warns)}):")
        for w in warns:
            print(f"  [!] {w}")
    if not fails and not warns:
        print("PASS: 0 falhas e 0 avisos.")
    elif not fails:
        print("\nPASS (com avisos — revisar acima).")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
