"""Break the contact form: empty, garbage, double submit. Serves site/ locally,
un-hides the form (as it is on Netlify) and counts the POSTs that would leave."""
import sys, threading, functools, http.server
from playwright.sync_api import sync_playwright

SITE = sys.argv[1]
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=SITE)
Handler.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = "http://127.0.0.1:8765/index.html"

rows = []
with sync_playwright() as p:
    for name in ("chromium", "firefox"):
        b = getattr(p, name).launch()
        def run(case, fill, clicks):
            page = b.new_page(viewport={"width": 390, "height": 844})
            posts = []
            def handle(route):
                if route.request.method == "POST":
                    posts.append(route.request.post_data)
                    route.fulfill(status=200, content_type="text/html", body="<p>ok</p>")
                else:
                    route.continue_()
            page.route("**/*", handle)
            page.goto(URL)
            page.evaluate("document.querySelector('form[name=contact]').hidden = false")
            for sel, val in fill.items():
                page.fill(sel, val)
            btn = page.locator("form[name=contact] button[type=submit]")
            for _ in range(clicks):
                try:
                    btn.click(timeout=1500, no_wait_after=True, force=True)
                except Exception:
                    pass
            page.wait_for_timeout(1500)
            invalid = page.evaluate("[...document.querySelectorAll('form[name=contact] :invalid')].map(e=>e.name).join(',')") if page.url == URL else "(left page)"
            rows.append((name, case, len(posts), invalid or "-"))
            page.close()
        run("empty", {}, 1)
        run("bad email", {"[name=name]": "x", "[name=email]": "not-an-email", "[name=message]": "hi"}, 1)
        run("spaces only", {"[name=name]": "   ", "[name=email]": "a@b.co", "[name=message]": "   "}, 1)
        run("garbage + script tag", {"[name=name]": "<script>alert(1)</script>", "[name=email]": "a@b.co", "[name=message]": "ðŸ¤–" * 50 + "'; DROP TABLE x;--"}, 1)
        run("too long (5000 chars)", {"[name=name]": "y", "[name=email]": "a@b.co", "[name=message]": "z" * 5000}, 1)
        run("valid, double click", {"[name=name]": "Test", "[name=email]": "a@b.co", "[name=message]": "hello"}, 2)
        b.close()
srv.shutdown()
print("| Browser | Case | POSTs sent | Fields the browser flagged invalid |")
print("|---|---|---|---|")
for r in rows:
    print("| %s | %s | %d | %s |" % r)
