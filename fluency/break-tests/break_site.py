import sys
from playwright.sync_api import sync_playwright
BASE = "https://ibrahim-warsame.github.io"
out = sys.argv[1]
rows = []
with sync_playwright() as p:
    for bname in ("firefox", "chromium"):
        b = getattr(p, bname).launch()
        for vw, label in ((390, "phone width"), (1280, "desktop")):
            for js in (True, False):
                ctx = b.new_context(viewport={"width": vw, "height": 844}, java_script_enabled=js)
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                for path in ("/", "/work.html", "/does-not-exist"):
                    r = page.goto(BASE + path, wait_until="networkidle"); page.evaluate("window.scrollTo(0, document.body.scrollHeight)"); page.wait_for_timeout(800)
                    sideways = page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
                    broken = page.evaluate("[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)")
                    form_visible = offline_visible = None
                    if path == "/":
                        form_visible = page.locator('form[name="contact"]').is_visible()
                        offline_visible = page.locator('#form-offline').is_visible()
                        small = page.evaluate("""[...document.querySelectorAll('a.button, button, .site-nav a')].filter(e => e.offsetParent && e.getBoundingClientRect().height < 44 && e.classList.contains('button')).length""")
                    else:
                        small = None
                    rows.append(f"| {bname} | {label} | {'on' if js else 'off'} | {path} | {r.status} | {'yes' if sideways else 'no'} | {len(broken)} | {form_visible} | {offline_visible} | {small} | {len(errors)} |")
                    if path == "/" and js and bname == "firefox":
                        page.screenshot(path=f"{out}/break-firefox-{vw}.png", full_page=False)
                ctx.close()
        b.close()
print("| Browser | Width | JS | Page | Status | Sideways scroll | Broken images | Form shown | 'Not connected' note shown | Buttons < 44 px tall | JS errors |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
print("\n".join(rows))
