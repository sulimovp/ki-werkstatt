"""Offline-Browserpruefung (Playwright/Chromium), Screenshots in _shots/ und Fallback-Bilder.

Prueft alle vier HTML-Seiten (folien.html, attention, schach stufe1, schach stufe2)
in beiden Farbschemata (light, dark) und beiden Sprachen (de, en):
- 0 Konsolenfehler, 0 Seitenfehler, 0 externe Netzwerkanfragen
- Sprachwechsel (#btn-de / #btn-en) aendert sichtbaren Text und speichert in localStorage
- Themenwechsel (#btn-light / #btn-dark) speichert in localStorage; prefers-color-scheme wirkt als Default
- WCAG-Kontrast (>= 4.5:1) fuer maskierte Tokens, Token-Chips + sup, Brettkoordinaten, th und Fliesstext
- Schachbrett-Farben unveraendert (a1 dunkel, h1 hell); Zug d1->d8 meldet Richtig / Correct;
  Loesung-Knopf loescht Auswahl und laesst Serie bei geloestem Puzzle unangetastet
- Attention Panel B bei 0 Ballast 66.5% und bei 20 Ballast-Woertern 15.5% / 76.6% / 7.8%
- Stufe 2 (Flask + SQLite) liefert zweisprachige Server-Fehler und Erfolgsmeldungen
- kein Text-Ueberlauf und keine zu kleine Schrift (< 16px) auf allen 31 Folien in DE/EN und light/dark;
  Space auf fokussiertem Button blaettert nicht; SVG aria-hidden folgt Sprache
- speichert PNGs fuer Folien 1, 6, 12, 20, 30 sowie alle drei Demo-Seiten in light-DE und dark-EN in _shots/.
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "_shots"
FALLBACK_DIR = ROOT / "lektion" / "fallback"
SHOT_SLIDES = (1, 6, 12, 20, 30)

STUFE2_DIR = ROOT / "demos" / "prototyp-schach" / "stufe2"
if str(STUFE2_DIR) not in sys.path:
    sys.path.insert(0, str(STUFE2_DIR))


WCAG_CONTRAST_JS = """(args) => {
    const selectors = args.selectors;
    const minRatio = args.minRatio;
    const canvas = document.createElement('canvas');
    canvas.width = 1;
    canvas.height = 1;
    const ctx = canvas.getContext('2d', { willReadFrequently: true });

    function parseCssColor(cssColor) {
        if (!cssColor || cssColor === 'transparent' || cssColor === 'rgba(0, 0, 0, 0)') {
            return [0, 0, 0, 0];
        }
        ctx.clearRect(0, 0, 1, 1);
        ctx.fillStyle = cssColor;
        ctx.fillRect(0, 0, 1, 1);
        const d = ctx.getImageData(0, 0, 1, 1).data;
        return [d[0], d[1], d[2], d[3] / 255];
    }

    function composite(fg, bg) {
        const a = fg[3];
        if (a >= 0.999) return [fg[0], fg[1], fg[2], 1];
        const outA = a + bg[3] * (1 - a);
        if (outA <= 0) return [0, 0, 0, 0];
        return [
            (fg[0] * a + bg[0] * bg[3] * (1 - a)) / outA,
            (fg[1] * a + bg[1] * bg[3] * (1 - a)) / outA,
            (fg[2] * a + bg[2] * bg[3] * (1 - a)) / outA,
            outA
        ];
    }

    function relLum(rgb) {
        const lin = [rgb[0], rgb[1], rgb[2]].map(v => {
            const c = v / 255;
            return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
        });
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2];
    }

    function contrastRatio(c1, c2) {
        const l1 = relLum(c1);
        const l2 = relLum(c2);
        return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
    }

    function effectiveBgAndOpacity(el) {
        const chain = [];
        let cur = el;
        while (cur && cur.nodeType === 1) {
            chain.push(cur);
            cur = cur.parentElement;
        }
        chain.reverse();
        let bg = [255, 255, 255, 1];
        let effOpacity = 1;
        for (const node of chain) {
            const cs = getComputedStyle(node);
            const nodeOp = parseFloat(cs.opacity);
            if (!Number.isNaN(nodeOp)) effOpacity *= nodeOp;
            const c = parseCssColor(cs.backgroundColor);
            if (c[3] > 0) {
                bg = composite([c[0], c[1], c[2], c[3] * effOpacity], bg);
            }
        }
        return { bg, effOpacity };
    }

    const failures = [];
    let minSeen = 999;
    let checked = 0;

    for (const sel of selectors) {
        const nodes = document.querySelectorAll(sel);
        for (const el of nodes) {
            const cs = getComputedStyle(el);
            if (cs.display === 'none' || cs.visibility === 'hidden') continue;
            const rect = el.getBoundingClientRect();
            if (rect.width === 0 || rect.height === 0) continue;
            if (!(el.innerText || el.textContent || '').trim()) continue;
            const { bg, effOpacity } = effectiveBgAndOpacity(el);
            const rawFg = parseCssColor(cs.color);
            const fg = composite([rawFg[0], rawFg[1], rawFg[2], rawFg[3] * effOpacity], bg);
            const ratio = contrastRatio(fg, bg);
            checked += 1;
            if (ratio < minSeen) minSeen = ratio;
            if (ratio < minRatio) {
                failures.push({
                    selector: sel,
                    text: (el.innerText || el.textContent || '').trim().slice(0, 32),
                    ratio: Number(ratio.toFixed(2)),
                    fg: cs.color,
                    bg: bg.slice(0, 3).map(Math.round).join(',')
                });
            }
        }
    }
    return { checked, minSeen: checked ? Number(minSeen.toFixed(2)) : 0, failures: failures.slice(0, 8) };
}"""


def check_wcag_contrast(
    page,
    label: str,
    selectors: list[str],
    min_ratio: float,
    errors: list[str],
    summary: dict[str, float],
) -> None:
    res = page.evaluate(WCAG_CONTRAST_JS, {"selectors": selectors, "minRatio": min_ratio})
    if res["checked"] == 0:
        errors.append(f"[{label}] WCAG contrast check matched 0 visible elements for {selectors}")
        return
    summary[label] = res["minSeen"]
    for f in res["failures"]:
        errors.append(
            f"[{label}] WCAG contrast {f['ratio']}:1 < {min_ratio}:1 on {f['selector']} ({f['text']!r}, fg={f['fg']}, bg=rgb({f['bg']}))"
        )


def file_url(path: Path, query: str = "") -> str:
    url = path.resolve().as_uri()
    return f"{url}?{query}" if query else url


def start_stufe2_server(db_path: Path):
    from app import create_app

    app = create_app(db_path=db_path)
    server = make_server("127.0.0.1", 0, app)
    port = server.server_port
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, f"http://127.0.0.1:{port}"


def check_toggle_persistence(page, label: str, errors: list[str]) -> None:
    """Verify #btn-de/#btn-en and #btn-light/#btn-dark toggle DOM, visible text and localStorage."""
    page.locator("#btn-de").click()
    page.wait_for_timeout(40)
    txt_de = page.locator("body").inner_text().strip()
    title_de = page.title()

    page.locator("#btn-en").click()
    page.wait_for_timeout(40)
    txt_en = page.locator("body").inner_text().strip()
    title_en = page.title()

    if txt_de == txt_en:
        errors.append(f"[{label}] switching DE->EN did not change visible text")
    if title_de == title_en:
        errors.append(f"[{label}] switching DE->EN did not change document.title ({title_de!r})")
    if page.evaluate("document.documentElement.getAttribute('data-locale')") != "en":
        errors.append(f"[{label}] data-locale did not become 'en'")
    if page.evaluate("localStorage.getItem('prog1-locale')") != "en":
        errors.append(f"[{label}] prog1-locale not persisted in localStorage")

    page.locator("#btn-dark").click()
    page.wait_for_timeout(30)
    if page.evaluate("document.documentElement.getAttribute('data-theme')") != "dark":
        errors.append(f"[{label}] #btn-dark did not set data-theme='dark'")
    if page.evaluate("localStorage.getItem('prog1-theme')") != "dark":
        errors.append(f"[{label}] prog1-theme='dark' not persisted in localStorage")

    page.locator("#btn-light").click()
    page.wait_for_timeout(30)
    if page.evaluate("document.documentElement.getAttribute('data-theme')") != "light":
        errors.append(f"[{label}] #btn-light did not set data-theme='light'")
    if page.evaluate("localStorage.getItem('prog1-theme')") != "light":
        errors.append(f"[{label}] prog1-theme='light' not persisted in localStorage")

    page.locator("#btn-de").click()
    page.wait_for_timeout(30)


def run_checks() -> int:
    SHOTS.mkdir(parents=True, exist_ok=True)
    FALLBACK_DIR.mkdir(parents=True, exist_ok=True)
    for old in SHOTS.glob("*.png"):
        old.unlink()

    errors: list[str] = []
    contrast_summary: dict[str, float] = {}
    slide_word_counts: list[tuple[int, str, int]] = []

    with tempfile.TemporaryDirectory() as tmp_dir:
        server, stufe2_base = start_stufe2_server(Path(tmp_dir) / "verify.db")
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                context = browser.new_context(viewport={"width": 1280, "height": 720})
                page = context.new_page()

                console_errs: list[str] = []
                page_errs: list[str] = []
                net_errs: list[str] = []
                block_data_scripts = False

                def handle_route(route):
                    url = route.request.url
                    if block_data_scripts and (
                        url.endswith("/real_attention_data.js") or url.endswith("/puzzles_data.js")
                    ):
                        route.abort()
                        return
                    if url.startswith("file://") or url.startswith("data:") or url.startswith(stufe2_base):
                        route.continue_()
                    else:
                        net_errs.append(f"Blocked external request: {url}")
                        route.abort()

                page.route("**/*", handle_route)
                page.on("console", lambda m: console_errs.append(f"{m.type}: {m.text}") if m.type == "error" else None)
                page.on("pageerror", lambda exc: page_errs.append(str(exc)))

                def reset_err_lists():
                    console_errs.clear()
                    page_errs.clear()
                    net_errs.clear()

                def assert_clean(label: str):
                    for msg in console_errs:
                        errors.append(f"[{label}] console error: {msg}")
                    for msg in page_errs:
                        errors.append(f"[{label}] page error: {msg}")
                    for msg in net_errs:
                        errors.append(f"[{label}] network error: {msg}")

                # 0. Check prefers-color-scheme: dark default on a fresh context (no localStorage, no ?theme)
                dark_ctx = browser.new_context(
                    viewport={"width": 1280, "height": 720},
                    color_scheme="dark",
                )
                dark_page = dark_ctx.new_page()
                for check_label, url in (
                    ("att-pref", file_url(ROOT / "demos" / "attention" / "index.html")),
                    ("s1-pref", file_url(ROOT / "demos" / "prototyp-schach" / "stufe1" / "index.html")),
                    ("s2-pref", stufe2_base + "/"),
                    ("deck-pref", file_url(ROOT / "lektion" / "folien.html")),
                ):
                    dark_page.goto(url, wait_until="load")
                    dark_page.wait_for_timeout(80)
                    got_theme = dark_page.evaluate("document.documentElement.getAttribute('data-theme')")
                    if got_theme != "dark":
                        errors.append(f"[{check_label}] prefers-color-scheme:dark expected data-theme='dark', got {got_theme!r}")
                dark_ctx.close()

                # 1. Attention page (both themes x both languages + exact Softmax + WCAG contrast + fallback)
                att_html = ROOT / "demos" / "attention" / "index.html"
                panel_c_arias: dict[str, str] = {}
                for theme in ("light", "dark"):
                    for lang in ("de", "en"):
                        reset_err_lists()
                        page.goto(file_url(att_html, f"theme={theme}&lang={lang}"), wait_until="load")
                        page.wait_for_timeout(120)
                        kpi_rule = page.locator("#kpiRule").inner_text().strip()
                        kpi_ballast = page.locator("#kpiBallast").inner_text().strip()
                        kpi_recent = page.locator("#kpiRecent").inner_text().strip()
                        if (kpi_rule, kpi_ballast, kpi_recent) != ("15.5%", "76.6%", "7.8%"):
                            errors.append(
                                f"[attention-{theme}-{lang}] slider=20 expected 15.5%/76.6%/7.8%, got {kpi_rule}/{kpi_ballast}/{kpi_recent}"
                            )
                        page.locator("#ballastSlider").fill("0")
                        page.locator("#ballastSlider").dispatch_event("input")
                        kpi0 = page.locator("#kpiRule").inner_text().strip()
                        if kpi0 != "66.5%":
                            errors.append(f"[attention-{theme}-{lang}] slider=0 expected 66.5%, got {kpi0}")
                        page.locator("#ballastSlider").fill("20")
                        page.locator("#ballastSlider").dispatch_event("input")
                        page.locator("#toyTokens .tok-btn").nth(2).click()
                        page.locator("#toyTokens .tok-btn").nth(6).click()
                        tabs = page.locator("#realTabs .tab-btn")
                        if tabs.count() >= 4:
                            tabs.nth(3).click()
                            page.wait_for_timeout(60)
                        panel_c_aria = page.locator("#realContent .stacked").get_attribute("aria-label") or ""
                        if not panel_c_aria:
                            errors.append(f"[attention-{theme}-{lang}] Panel C bar missing aria-label")
                        panel_c_arias[lang] = panel_c_aria
                        if lang == "en":
                            body_en = page.locator("body").inner_text()
                            if "ballast" in body_en.lower():
                                errors.append(f"[attention-{theme}-en] English text still contains 'ballast'")
                            if '"queen,' in body_en:
                                errors.append(f"[attention-{theme}-en] quoted token contains comma")
                        if lang == "de":
                            check_wcag_contrast(
                                page,
                                f"attention-{theme}",
                                [".bar-col.future .bar-word", ".bar-col.future .bar-pct", ".tok-chip", ".tok-chip sup", ".lead", ".explain-box"],
                                4.5,
                                errors,
                                contrast_summary,
                            )
                        page.evaluate("window.scrollTo(0, 0)")
                        page.wait_for_timeout(40)
                        assert_clean(f"attention-{theme}-{lang}")
                        if (theme, lang) in (("light", "de"), ("dark", "en"), ("dark", "de")):
                            page.screenshot(path=str(SHOTS / f"attention_{theme}_{lang}.png"), full_page=True)
                if panel_c_arias.get("de") == panel_c_arias.get("en"):
                    errors.append(f"[attention] Panel C bar aria-label not localized: {panel_c_arias!r}")

                reset_err_lists()
                page.goto(file_url(att_html, "theme=light&lang=de"), wait_until="load")
                check_toggle_persistence(page, "attention", errors)
                assert_clean("attention-toggles")

                # Standalone fallback check for Attention without real_attention_data.js
                block_data_scripts = True
                page_errs.clear()
                page.goto(file_url(att_html, "theme=light&lang=de"), wait_until="load")
                page.wait_for_timeout(80)
                fb_de = page.locator("#realContent").inner_text()
                page.locator("#btn-en").click()
                page.wait_for_timeout(40)
                fb_en = page.locator("#realContent").inner_text()
                if "offline" not in fb_de.lower() or "offline" not in fb_en.lower() or fb_de == fb_en:
                    errors.append(f"[attention-standalone] expected bilingual fallback, got DE={fb_de!r} EN={fb_en!r}")
                if page_errs:
                    errors.append(f"[attention-standalone] page errors: {page_errs}")
                block_data_scripts = False

                # 2. Chess Stage 1 (both themes x both languages + board colours + WCAG contrast + Show solution + fallback)
                chess_html = ROOT / "demos" / "prototyp-schach" / "stufe1" / "index.html"
                expected_sq_rgb = {
                    "light": ("rgb(181, 136, 99)", "rgb(240, 217, 181)"),
                    "dark": ("rgb(138, 100, 71)", "rgb(215, 195, 163)"),
                }
                for theme in ("light", "dark"):
                    for lang in ("de", "en"):
                        reset_err_lists()
                        page.goto(file_url(chess_html, f"theme={theme}&lang={lang}"), wait_until="load")
                        page.evaluate("localStorage.removeItem('ki_werkstatt_schach_stufe1_v1')")
                        page.reload(wait_until="load")
                        page.wait_for_timeout(120)
                        a1_cls = page.locator('button.sq[data-sq="a1"]').get_attribute("class") or ""
                        h1_cls = page.locator('button.sq[data-sq="h1"]').get_attribute("class") or ""
                        if "dark" not in a1_cls or "light" not in h1_cls:
                            errors.append(f"[schach1-{theme}-{lang}] board classes inverted: a1={a1_cls!r} h1={h1_cls!r}")
                        a1_bg = page.locator('button.sq[data-sq="a1"]').evaluate("el => getComputedStyle(el).backgroundColor")
                        h1_bg = page.locator('button.sq[data-sq="h1"]').evaluate("el => getComputedStyle(el).backgroundColor")
                        if (a1_bg, h1_bg) != expected_sq_rgb[theme]:
                            errors.append(
                                f"[schach1-{theme}-{lang}] board colours changed: got {(a1_bg, h1_bg)}, expected {expected_sq_rgb[theme]}"
                            )
                        if lang == "de":
                            check_wcag_contrast(
                                page,
                                f"schach1-{theme}",
                                [
                                    ".sq.dark .coord-file",
                                    ".sq.dark .coord-rank",
                                    ".sq.light .coord-file",
                                    ".sq.light .coord-rank",
                                    "#statusBox",
                                    ".limit-note",
                                ],
                                4.5,
                                errors,
                                contrast_summary,
                            )
                        page.locator('button.sq[data-sq="d1"]').click()
                        page.locator('button.sq[data-sq="d8"]').click()
                        page.wait_for_timeout(80)
                        status_text = page.locator("#statusBox").inner_text()
                        expected_prefix = "Richtig." if lang == "de" else "Correct."
                        if expected_prefix not in status_text or "!" in status_text or "->" in status_text:
                            errors.append(f"[schach1-{theme}-{lang}] unexpected status after d1->d8: {status_text!r}")
                        assert_clean(f"schach1-{theme}-{lang}")
                        if (theme, lang) in (("light", "de"), ("dark", "en")):
                            page.screenshot(path=str(SHOTS / f"schach_stufe1_{theme}_{lang}.png"), full_page=True)

                # Verify Show solution leaves streak intact when already solved and clears selectedSq on unsolved
                reset_err_lists()
                page.goto(file_url(chess_html, "theme=light&lang=de"), wait_until="load")
                page.evaluate("localStorage.removeItem('ki_werkstatt_schach_stufe1_v1')")
                page.reload(wait_until="load")
                page.locator('button.sq[data-sq="d1"]').click()
                page.locator('button.sq[data-sq="d8"]').click()
                page.locator("#solveBtn").click()
                if page.locator("#statStreak").inner_text().strip() != "1":
                    errors.append("[schach1] #solveBtn changed streak after puzzle was already solved")
                page.locator("#nextBtn").click()
                page.locator('button.sq[data-sq="g3"]').click()
                if page.locator(".sq.selected").count() != 1:
                    errors.append("[schach1] selecting g3 did not highlight square")
                page.locator("#solveBtn").click()
                if page.locator(".sq.selected").count() != 0:
                    errors.append("[schach1] #solveBtn did not clear selectedSq")
                if page.locator("#statStreak").inner_text().strip() != "0":
                    errors.append("[schach1] #solveBtn on unsolved puzzle did not reset streak")
                check_toggle_persistence(page, "schach1", errors)
                assert_clean("schach1-toggles")

                # Standalone fallback check for Stage 1 without puzzles_data.js
                block_data_scripts = True
                page_errs.clear()
                page.goto(file_url(chess_html, "theme=light&lang=de"), wait_until="load")
                page.wait_for_timeout(80)
                s1_fb_de = page.locator("#statusBox").inner_text()
                page.locator("#btn-en").click()
                page.wait_for_timeout(40)
                s1_fb_en = page.locator("#statusBox").inner_text()
                if "puzzles_data.js" not in s1_fb_de or "puzzles_data.js" not in s1_fb_en or s1_fb_de == s1_fb_en:
                    errors.append(f"[schach1-standalone] expected bilingual fallback, got DE={s1_fb_de!r} EN={s1_fb_en!r}")
                if page_errs:
                    errors.append(f"[schach1-standalone] page errors: {page_errs}")
                block_data_scripts = False

                # 3. Chess Stage 2 (live Flask app, both themes x both languages + WCAG + bilingual JSON errors/success)
                reset_err_lists()
                page.goto(f"{stufe2_base}/?theme=light&lang=de", wait_until="load")
                page.wait_for_timeout(120)
                check_toggle_persistence(page, "schach2", errors)
                assert_clean("schach2-toggles")

                reset_err_lists()
                page.evaluate(
                    """() => {
                        const inp = document.getElementById('playerName');
                        inp.removeAttribute('minlength');
                        inp.value = 'A';
                    }"""
                )
                page.locator('button[type="submit"]').click()
                page.wait_for_timeout(150)
                err_de = page.locator("#formMsg").inner_text().strip()
                page.locator("#btn-en").click()
                page.wait_for_timeout(60)
                err_en = page.locator("#formMsg").inner_text().strip()
                if "Fehler:" not in err_de or "Error:" not in err_en or err_de == err_en:
                    errors.append(f"[schach2] bilingual 400 error failed: DE={err_de!r} EN={err_en!r}")
                for msg in page_errs:
                    errors.append(f"[schach2-400] page error: {msg}")
                for msg in net_errs:
                    errors.append(f"[schach2-400] network error: {msg}")

                reset_err_lists()
                page.locator("#btn-de").click()
                page.locator("#playerName").fill("Lea")
                page.locator("#elapsedMs").fill("3200")
                page.locator('button[type="submit"]').click()
                page.wait_for_timeout(150)
                ok_de = page.locator("#formMsg").inner_text().strip()
                page.locator("#btn-en").click()
                page.wait_for_timeout(60)
                ok_en = page.locator("#formMsg").inner_text().strip()
                if "Gespeichert" not in ok_de or "Saved" not in ok_en:
                    errors.append(f"[schach2] bilingual 201 message failed: DE={ok_de!r} EN={ok_en!r}")
                assert_clean("schach2-valid-submit")

                for theme in ("light", "dark"):
                    for lang in ("de", "en"):
                        reset_err_lists()
                        page.goto(f"{stufe2_base}/?theme={theme}&lang={lang}", wait_until="load")
                        page.wait_for_timeout(100)
                        if lang == "de":
                            check_wcag_contrast(
                                page,
                                f"schach2-{theme}",
                                ["th", "td", "label"],
                                4.5,
                                errors,
                                contrast_summary,
                            )
                        assert_clean(f"schach2-{theme}-{lang}")
                        if (theme, lang) in (("light", "de"), ("dark", "en")):
                            page.screenshot(path=str(SHOTS / f"schach_stufe2_{theme}_{lang}.png"), full_page=True)

                # 4. Slide deck (31 slides x 2 themes x 2 languages: overflow, font >= 16px, WCAG, Space guard, SVG aria-hidden)
                deck_html = ROOT / "lektion" / "folien.html"
                reset_err_lists()
                page.goto(file_url(deck_html, "theme=light&lang=de&slide=1"), wait_until="load")
                page.wait_for_timeout(120)
                check_toggle_persistence(page, "folien", errors)

                # Space must NOT advance slide when a button has focus
                page.locator("#btn-en").focus()
                page.keyboard.press(" ")
                page.wait_for_timeout(40)
                if page.locator("#counter").inner_text().strip() != "1 / 30":
                    errors.append(f"[folien] Space on focused button changed slide: {page.locator('#counter').inner_text()!r}")
                page.locator("#btn-de").click()

                # Arrow keys advance and go back
                page.keyboard.press("ArrowRight")
                page.wait_for_timeout(40)
                if page.locator("#counter").inner_text().strip() != "2 / 30":
                    errors.append(f"[folien] ArrowRight failed, counter={page.locator('#counter').inner_text()!r}")
                page.keyboard.press("ArrowLeft")
                page.wait_for_timeout(40)
                if page.locator("#counter").inner_text().strip() != "1 / 30":
                    errors.append(f"[folien] ArrowLeft failed, counter={page.locator('#counter').inner_text()!r}")

                # SVG aria-hidden follows active locale on slides 11 and 21
                for svg_slide in (11, 21):
                    page.evaluate(f"window.kiDeck.showSlide({svg_slide - 1})")
                    for loc_btn, want_de, want_en in (("#btn-de", "false", "true"), ("#btn-en", "true", "false")):
                        page.locator(loc_btn).click()
                        page.wait_for_timeout(30)
                        got = page.evaluate(
                            """() => {
                                const s = document.querySelector('.slide.active');
                                const de = s.querySelector('svg g[data-locale-show="de"]').getAttribute('aria-hidden');
                                const en = s.querySelector('svg g[data-locale-show="en"]').getAttribute('aria-hidden');
                                return [de, en];
                            }"""
                        )
                        if got != [want_de, want_en]:
                            errors.append(f"[folien slide {svg_slide}] SVG aria-hidden expected {[want_de, want_en]}, got {got}")
                assert_clean("folien-controls")

                slide_texts_by_lang: dict[int, dict[str, str]] = {}
                for theme in ("light", "dark"):
                    for lang in ("de", "en"):
                        reset_err_lists()
                        page.goto(file_url(deck_html, f"theme={theme}&lang={lang}&slide=1"), wait_until="load")
                        page.wait_for_timeout(120)
                        slide_count = page.evaluate("window.kiDeck.count")
                        if slide_count != 31:
                            errors.append(f"[folien-{theme}-{lang}] expected 31 slides, got {slide_count}")
                        for idx in range(slide_count):
                            page.evaluate(f"window.kiDeck.showSlide({idx})")
                            page.wait_for_timeout(25)
                            ov = page.evaluate(
                                """() => {
                                    const s = document.querySelector('.slide.active');
                                    const proseNodes = s.querySelectorAll('p, li');
                                    let minBodyPx = 999;
                                    let proseWords = 0;
                                    proseNodes.forEach(n => {
                                        if (n.offsetParent === null) return;
                                        const px = parseFloat(getComputedStyle(n).fontSize);
                                        if (px < minBodyPx) minBodyPx = px;
                                        const txt = (n.innerText || '').trim();
                                        if (txt) proseWords += txt.split(/\\s+/).length;
                                    });
                                    return {
                                        sh: s.scrollHeight,
                                        ch: s.clientHeight,
                                        sw: s.scrollWidth,
                                        cw: s.clientWidth,
                                        minBodyPx: minBodyPx === 999 ? 16 : minBodyPx,
                                        proseWords: proseWords,
                                        text: (s.innerText || '').trim()
                                    };
                                }"""
                            )
                            slide_num = idx + 1
                            if ov["sh"] > ov["ch"] + 2 or ov["sw"] > ov["cw"] + 2:
                                errors.append(
                                    f"[slide {slide_num} {theme}-{lang}] OVERFLOW scroll=({ov['sw']}x{ov['sh']}) client=({ov['cw']}x{ov['ch']})"
                                )
                            if ov["minBodyPx"] < 15.9:
                                errors.append(
                                    f"[slide {slide_num} {theme}-{lang}] body font below 16px: {ov['minBodyPx']}px"
                                )
                            if lang == "en" and "ballast" in ov["text"].lower():
                                errors.append(f"[slide {slide_num} {theme}-en] English slide text still contains 'ballast'")
                            if slide_num == 7 and lang == "de":
                                check_wcag_contrast(
                                    page,
                                    f"folien-table-{theme}",
                                    [".slide.active th", ".slide.active td", ".slide.active p"],
                                    4.5,
                                    errors,
                                    contrast_summary,
                                )
                            if theme == "light":
                                slide_word_counts.append((slide_num, lang, ov["proseWords"]))
                                slide_texts_by_lang.setdefault(slide_num, {})[lang] = ov["text"]
                            if slide_num in SHOT_SLIDES and (theme, lang) in (("light", "de"), ("dark", "en")):
                                page.screenshot(path=str(SHOTS / f"slide_{slide_num:02d}_{theme}_{lang}.png"))
                        assert_clean(f"folien-{theme}-{lang}")

                for s_num, langs in sorted(slide_texts_by_lang.items()):
                    if langs.get("de") == langs.get("en"):
                        errors.append(f"[slide {s_num}] DE and EN visible text are identical")

                browser.close()
        finally:
            server.shutdown()

    # Update tracked fallback screenshots in lektion/fallback/
    shutil.copy2(SHOTS / "schach_stufe1_light_de.png", FALLBACK_DIR / "schach_stufe1_light.png")
    shutil.copy2(SHOTS / "attention_light_de.png", FALLBACK_DIR / "attention_light.png")
    shutil.copy2(SHOTS / "attention_dark_de.png", FALLBACK_DIR / "attention_dark.png")
    (SHOTS / "attention_dark_de.png").unlink(missing_ok=True)

    total_pngs = len(list(SHOTS.glob("*.png")))
    max_s, max_lang, max_w = max(slide_word_counts, key=lambda x: x[2])
    contrast_str = ", ".join(f"{k}>={v}:1" for k, v in sorted(contrast_summary.items()))
    print(f"SCREENSHOTS_SAVED={total_pngs} in {SHOTS}; fallback PNGs updated in {FALLBACK_DIR}")
    print(f"MAX_SLIDE_PROSE_WORDS=slide {max_s} ({max_lang}, {max_w} words); slides_checked=31x4=124")
    print(f"WCAG_MIN_CONTRAST: {contrast_str}")
    if errors:
        print(f"HTML_VERIFY_FAIL ({len(errors)} issues):")
        for e in errors:
            print("  -", e)
        return 1
    print(
        "HTML_VERIFY_PASS: 4 pages x 2 themes x 2 languages clean; 0 console/page/network errors; "
        "0/124 slide overflows; WCAG >= 4.5:1 verified; DE/EN toggle verified; chessboard colours & Softmax 15.5% preserved."
    )
    return 0


if __name__ == "__main__":
    sys.exit(run_checks())
