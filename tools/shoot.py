"""Make the social-share image and check the site at phone and desktop widths.

    python tools/shoot.py            # serves site/ on a local port, writes site/og-image.png and docs/*.png

Also fails loudly on anything a visitor would trip over: a broken local link or image,
or a page that scrolls sideways on a phone.
"""
import functools
import http.server
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
DOCS = ROOT / "docs"

OG = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@700&display=swap" rel="stylesheet">
<style>
body{margin:0;width:1200px;height:630px;background:#1E5B4F;color:#FAFAF7;font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:center;padding:0 90px;box-sizing:border-box}
h1{font-family:'Space Grotesk',sans-serif;font-size:64px;line-height:1.1;margin:0 0 28px;max-width:980px}
p{font-size:30px;margin:0;color:#D7E5E1} b{color:#D98E2B}
</style></head><body>
<h1>I build backend APIs that put AI to work inside a real business.</h1>
<p><b>Ibrahim Warsame</b> · backend AI engineer · founder of EVΛFIT</p>
</body></html>"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):  # keep the output to the findings
        pass


def serve() -> tuple[http.server.ThreadingHTTPServer, str]:
    handler = functools.partial(QuietHandler, directory=str(SITE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"


def main() -> int:
    DOCS.mkdir(exist_ok=True)
    server, base = serve()
    problems = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        og = browser.new_page(viewport={"width": 1200, "height": 630})
        og.set_content(OG, wait_until="networkidle")
        og.screenshot(path=str(SITE / "og-image.png"))

        for name, viewport in {"phone": {"width": 390, "height": 844}, "desktop": {"width": 1366, "height": 900}}.items():
            page = browser.new_page(viewport=viewport, device_scale_factor=2 if name == "phone" else 1)
            failed: list[str] = []
            page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 and base in r.url else None)
            for path in ["index.html", "work.html", "thanks.html", "404.html"]:
                failed.clear()
                page.goto(f"{base}/{path}", wait_until="networkidle")
                overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                if overflow > 0:
                    problems.append(f"{name} {path}: scrolls sideways by {overflow}px")
                # lazy images below the fold are not loaded yet; scroll and re-check
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(300)
                broken_imgs = page.evaluate("[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)")
                problems += [f"{name} {path}: broken image {s}" for s in broken_imgs]
                small_taps = page.evaluate("""[...document.querySelectorAll('a.button, button')]
                    .filter(e => e.getBoundingClientRect().height < 44).map(e => e.textContent.trim())""")
                problems += [f"{name} {path}: tap target under 44px: {t}" for t in small_taps]
                if path in ("index.html", "work.html"):
                    page.evaluate("window.scrollTo(0, 0)")
                    page.screenshot(path=str(DOCS / f"{name}-{path.replace('.html', '')}.png"), full_page=(name == "phone"))
                problems += [f"{name} {path}: {f}" for f in failed]

        # Every local link must resolve
        for html in SITE.glob("*.html"):
            for href in re.findall(r'href="([^"#:]+)(?:#[^"]*)?"', html.read_text(encoding="utf-8")):
                target = (SITE / href.lstrip("/")) if href not in ("/", "./") else SITE / "index.html"
                if not target.exists():
                    problems.append(f"{html.name}: link to missing {href}")
        browser.close()
    server.shutdown()
    print("\n".join(problems) or "No problems found: links, images, tap targets and phone width are fine.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
