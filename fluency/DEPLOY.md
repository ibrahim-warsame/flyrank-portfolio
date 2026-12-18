# Deploy the site (Weeks 4, 5 and PF-04)

The site is plain files in [`site/`](../site); `index.html` is at its root, which is what Netlify needs.

1. Make a free account at https://netlify.com (no card).
2. Open https://app.netlify.com/drop and drag the **`site`** folder onto the page. Drag the folder itself, not the files inside it and not the whole repo.
3. Netlify gives you a URL like `https://something.netlify.app`. Rename it in **Site configuration → Change site name**, for example `ibrahim-warsame.netlify.app`.
4. Open the URL on your phone: that is the second-device proof for Week 4.
5. For the contact form: **Forms → Enable form detection**, then drag `site` onto the deploy page once more (see [week8-make-it-do-something.md](week8-make-it-do-something.md)).
6. After the URL is final, change `og:image` in both pages to the full address, for example `https://ibrahim-warsame.netlify.app/og-image.png`. Share previews need a full URL.

**Custom domain (Week 9):** **Domain management → Add a domain**, set the DNS records Netlify shows, and HTTPS is issued automatically once the domain resolves.

Before each deploy:

```bash
python tools/shoot.py     # broken links/images, tap targets, sideways scrolling on a phone; refreshes docs/ screenshots
```
