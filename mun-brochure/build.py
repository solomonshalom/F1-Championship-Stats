#!/usr/bin/env python3
"""Build the UIBS MUN 2026 handbook.

Inlines the crest artwork as data URIs so the page is a single
self-contained file, then renders it to A4 PDF with headless Chromium.

    python3 build.py            # HTML + PDF
    python3 build.py --no-pdf   # HTML only
"""
import base64
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
TEMPLATE = ROOT / "src" / "brochure.template.html"
OUT_HTML = ROOT / "UIBS-MUN-2026-Handbook.html"
OUT_PDF = ROOT / "UIBS-MUN-2026-Handbook.pdf"

CHROME_CANDIDATES = [
    "/opt/pw-browsers/chromium-1194/chrome-linux/chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/usr/bin/google-chrome",
]


def data_uri(path: pathlib.Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()


def find_chrome():
    for c in CHROME_CANDIDATES:
        if pathlib.Path(c).exists():
            return c
    return shutil.which("chromium") or shutil.which("google-chrome")


def main():
    html = TEMPLATE.read_text()
    html = html.replace("{{CREST}}", data_uri(ROOT / "assets" / "uibs-crest.png"))
    html = html.replace("{{MARK}}", data_uri(ROOT / "assets" / "uibs-crest-mark.png"))
    OUT_HTML.write_text(html)
    print(f"html  {OUT_HTML}  {OUT_HTML.stat().st_size/1_000_000:.2f} MB")

    if "--no-pdf" in sys.argv:
        return

    chrome = find_chrome()
    if not chrome:
        print("no chromium found — skipping PDF", file=sys.stderr)
        return

    subprocess.run(
        [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=20000",
            "--no-pdf-header-footer",
            f"--print-to-pdf={OUT_PDF}",
            OUT_HTML.as_uri(),
        ],
        check=True,
        capture_output=True,
    )
    print(f"pdf   {OUT_PDF}  {OUT_PDF.stat().st_size/1_000_000:.2f} MB")


if __name__ == "__main__":
    main()
