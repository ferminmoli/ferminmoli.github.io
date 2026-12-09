"""Render the CV HTML files in this folder to PDF with headless Chromium.

    pip install playwright && python -m playwright install chromium
    python assets/cv/build_cv.py
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
JOBS = [
    ("cv-en.html", "Fermin-Molinuevo-CV-EN.pdf", "Fermín Molinuevo — CV"),
    ("cv-es.html", "Fermin-Molinuevo-CV-ES.pdf", "Fermín Molinuevo — CV"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    for src, out, _title in JOBS:
        page.goto((HERE / src).as_uri())
        page.wait_for_load_state("networkidle")
        page.evaluate("document.fonts.ready")
        page.emulate_media(media="print")
        page.pdf(path=str(HERE / out), prefer_css_page_size=True, print_background=True)
        print("wrote", HERE / out)
    browser.close()
