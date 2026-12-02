#!/usr/bin/env python3
"""Unit tests for the objective technical slide auditor (audit_slides.py)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_slides


VALID_PASTEL_BENTO_DECK = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<style>
  :root {
    color-scheme: light;
    --surface-lavender: #D8CCF0;
    --surface-butter: #FDF3C6;
    --fg-primary: #1E124A;
    --fg-muted: #4C3F78;
    --accent-iris: #6D28D9;
    --spring-out: cubic-bezier(0.22, 1, 0.36, 1);
  }
  body {
    margin: 0;
    background: var(--surface-lavender);
    color: var(--fg-primary);
    font-size: clamp(18px, 1.6vw, 24px);
  }
  [data-slide] {
    position: fixed;
    inset: 0;
  }
  .bento-1 { border-radius: 24px; }
  .bento-2 { border-radius: 24px; }
  .bento-3 { border-radius: 28px; }
  .bento-4 { border-radius: 28px; }
  .bento-5 { border-radius: 32px; }
  button {
    transition: transform 150ms var(--spring-out), background-color 180ms ease;
  }
  button:active:not(:disabled) {
    transform: scale(0.97);
  }
  @media (hover: hover) and (pointer: fine) {
    button:hover { transform: translateY(-1px); }
  }
  @media (prefers-reduced-motion: reduce) {
    button:active { transform: none; }
  }
</style>
</head>
<body>
  <section data-slide="1">
    <h1>Luminous Craft</h1>
    <p>Concise spoken copy with crisp readability.</p>
  </section>
  <script>
    const deck = { current: 0 };
    document.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') deck.current += 1;
    });
  </script>
</body>
</html>
"""


class AuditSlidesTests(unittest.TestCase):
    def run_audit(self, html: str) -> tuple[list[str], list[str]]:
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
            tf.write(html)
            path = Path(tf.name)
        try:
            return audit_slides.audit_html(path)
        finally:
            path.unlink(missing_ok=True)

    def test_valid_pastel_lavender_bento_passes_with_zero_fails_and_warns(self) -> None:
        """Creative light pastel surface (#D8CCF0 lum ~0.64), editorial iris hex (#6D28D9),
        custom variable names, data-slide attribute, and 5 rounded Bento panels must PASS cleanly."""
        fails, warns = self.run_audit(VALID_PASTEL_BENTO_DECK)
        self.assertEqual(fails, [], f"Unexpected fails: {fails}")
        self.assertEqual(warns, [], f"Unexpected warns: {warns}")

    def test_dark_theme_background_fails(self) -> None:
        html = VALID_PASTEL_BENTO_DECK.replace("--surface-lavender: #D8CCF0;", "--surface-lavender: #0F172A;")
        fails, _ = self.run_audit(html)
        self.assertTrue(any("dark" in f.lower() or "luminance" in f.lower() for f in fails), fails)

    def test_color_scheme_dark_fails(self) -> None:
        html = VALID_PASTEL_BENTO_DECK.replace("color-scheme: light;", "color-scheme: dark;")
        fails, _ = self.run_audit(html)
        self.assertTrue(any("color-scheme: light" in f for f in fails), fails)

    def test_direct_dark_slide_background_fails(self) -> None:
        html = VALID_PASTEL_BENTO_DECK.replace(
            "inset: 0;\n  }",
            "inset: 0;\n  }\n  .slide-climax { background-color: #111827; }",
        )
        fails, _ = self.run_audit(html)
        self.assertTrue(any("dark" in f.lower() or "luminance" in f.lower() for f in fails), fails)

    def test_low_contrast_primary_ink_fails(self) -> None:
        html = VALID_PASTEL_BENTO_DECK.replace("--fg-primary: #1E124A;", "--fg-primary: #8C82A8;")
        fails, _ = self.run_audit(html)
        self.assertTrue(any("contrast" in f.lower() for f in fails), fails)

    def test_emil_ease_in_css_fails_while_ease_in_out_passes(self) -> None:
        bad_css = VALID_PASTEL_BENTO_DECK.replace("180ms ease;", "180ms ease-in;")
        fails, _ = self.run_audit(bad_css)
        self.assertTrue(any("ease-in" in f for f in fails), fails)

        ok_css = VALID_PASTEL_BENTO_DECK.replace("180ms ease;", "180ms ease-in-out;")
        fails_ok, _ = self.run_audit(ok_css)
        self.assertFalse(any("ease-in" in f for f in fails_ok), fails_ok)

    def test_emil_ease_in_js_waapi_fails(self) -> None:
        bad_js = VALID_PASTEL_BENTO_DECK.replace(
            "deck.current += 1;",
            "document.body.animate([{opacity:0},{opacity:1}], {duration: 200, easing: 'ease-in'});",
        )
        fails, _ = self.run_audit(bad_js)
        self.assertTrue(any("ease-in" in f for f in fails), fails)

    def test_emil_transition_all_and_scale_zero_fail(self) -> None:
        bad = VALID_PASTEL_BENTO_DECK.replace(
            "transform: scale(0.97);",
            "transform: scale(0); transition: all 200ms;",
        )
        fails, _ = self.run_audit(bad)
        self.assertTrue(any("transition: all" in f for f in fails), fails)
        self.assertTrue(any("scale(0)" in f for f in fails), fails)

    def test_emil_reduced_motion_nuke_fails(self) -> None:
        bad = VALID_PASTEL_BENTO_DECK.replace(
            "button:active { transform: none; }",
            "* { animation-duration: 0.01ms !important; }",
        )
        fails, _ = self.run_audit(bad)
        self.assertTrue(any("0.01ms" in f for f in fails), fails)

    def test_emil_layout_property_transition_warns(self) -> None:
        bad = VALID_PASTEL_BENTO_DECK.replace(
            "background-color 180ms ease;",
            "width 200ms var(--spring-out), top 200ms ease;",
        )
        fails, warns = self.run_audit(bad)
        self.assertEqual(fails, [])
        self.assertTrue(any("layout" in w.lower() or "width" in w.lower() for w in warns), warns)

    def test_emil_parent_css_var_mutation_in_pointermove_warns(self) -> None:
        bad = VALID_PASTEL_BENTO_DECK.replace(
            "deck.current += 1;",
            "window.addEventListener('pointermove', (ev) => { document.body.style.setProperty('--drag-x', ev.clientX + 'px'); });",
        )
        _, warns = self.run_audit(bad)
        self.assertTrue(any("setProperty" in w or "css variable" in w.lower() for w in warns), warns)

    def test_neon_purple_pink_gradient_slop_fails(self) -> None:
        bad = VALID_PASTEL_BENTO_DECK.replace(
            "margin: 0;",
            "margin: 0; background-image: linear-gradient(135deg, #6366f1, #a855f7, #ec4899);",
        )
        fails, _ = self.run_audit(bad)
        self.assertTrue(any("gradient" in f.lower() for f in fails), fails)

    def test_floating_card_slide_fails(self) -> None:
        bad = VALID_PASTEL_BENTO_DECK.replace(
            "inset: 0;",
            "inset: 24px; border-radius: 24px;",
        )
        fails, _ = self.run_audit(bad)
        self.assertTrue(any("border-radius" in f for f in fails), fails)

    def test_invalid_js_and_json_fail(self) -> None:
        bad = VALID_PASTEL_BENTO_DECK.replace(
            "const deck = { current: 0 };",
            "const deck = { current: ;",
        ).replace(
            "</body>",
            '<script type="application/json">{bad json}</script></body>',
        )
        fails, _ = self.run_audit(bad)
        self.assertTrue(any("JSON" in f for f in fails), fails)
        self.assertTrue(any("JS syntax" in f for f in fails), fails)

    def test_css_comments_and_dark_active_subelements_do_not_false_positive(self) -> None:
        html = VALID_PASTEL_BENTO_DECK.replace(
            "margin: 0;",
            "/* never use ease-in or transition: all or scale(0) */\n    margin: 0;",
        ).replace(
            ".bento-5 { border-radius: 32px; }",
            ".bento-5 { border-radius: 32px; }\n  [data-slide] .active-tab-pill { background: #111111; color: #FFFFFF; }",
        )
        fails, warns = self.run_audit(html)
        self.assertEqual(fails, [], f"Unexpected fails: {fails}")
        self.assertEqual(warns, [], f"Unexpected warns: {warns}")


if __name__ == "__main__":
    unittest.main()
