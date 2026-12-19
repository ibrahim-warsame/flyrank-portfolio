# Week 7: Break Your Own Site

**Site:** https://ibrahim-warsame.github.io (GitHub Pages). **Tested on:** 19 December 2026.

I tried to break it in four ways: by hand with `curl`, with a Playwright script in two browsers (Firefox, which I had never tested in, and Chromium), with a form-abuse script, and with Lighthouse. The scripts are in [break-tests/](break-tests) so anyone can rerun them.

## Where it broke, and what I did

| # | What I tried | What happened | Triage | Status |
|---|---|---|---|---|
| 1 | Submit the contact form on the live site | It posted to `thanks.html` and GitHub Pages answered **405 Not Allowed**. The form only works on Netlify, and the site is on GitHub Pages, so every message was lost behind an error page | Fix now | **Fixed.** The form is hidden unless the site runs on Netlify, and a note says "The form is not connected on this host yet" with a link to my GitHub |
| 2 | Re-check fix 1 in Firefox and Chromium | The form was **still visible**: my CSS `form { display: grid }` beat the `hidden` attribute | Fix now | **Fixed** with `[hidden] { display: none !important; }`. Retest: form hidden and note shown in both browsers, phone and desktop, JS on and off |
| 3 | Submit twice fast (double click) | In Chromium, **two** POSTs went out, so the message would arrive twice | Fix now | **Fixed.** The button disables itself and says "Sending…" on the first submit. Retest: 1 POST in both browsers |
| 4 | Submit with only spaces in name and message | Sent. `required` counts spaces as filled in | Fix now | **Fixed.** A check on submit says "Please write something here." Retest: 0 POSTs |
| 5 | Submit empty | Blocked by the browser; all 3 fields flagged | n/a | Already fine |
| 6 | Submit garbage email (`not-an-email`) | Blocked by `type="email"` | n/a | Already fine |
| 7 | Submit `<script>alert(1)</script>`, 50 emojis and `'; DROP TABLE x;--` | Sent. My pages never show what was submitted (the thanks page is static), so nothing runs on my side | Known limitation | How Netlify's inbox displays it is up to Netlify |
| 8 | Message of 5,000 characters, set by a script | Sent. `maxlength="3000"` only stops typing, not a script | Known limitation | Needs a server-side limit; Netlify Forms has its own |
| 9 | Speed check (Lighthouse, mobile) | Home **89**, Work **81**. Google Fonts blocked the first paint (~1.1 s and ~2.1 s) | Fix now | **Fixed.** Fonts load without blocking. Home **99** (first paint 2.6 s → 1.6 s), Work **100** (3.2 s → 1.2 s). Accessibility, Best Practices and SEO: 100 on both pages, before and after |
| 10 | Findability: SEO and meta | Title, description, Open Graph and share image (`og-image.png`) were already on both pages. There was no sitemap, robots.txt or canonical link | Fix now | **Fixed.** Added `<link rel="canonical">`, [robots.txt](https://ibrahim-warsame.github.io/robots.txt) and [sitemap.xml](https://ibrahim-warsame.github.io/sitemap.xml) (both return 200) |
| 11 | Search for my own site | The site went live today (19 December), so search engines haven't picked it up yet | Known limitation | Next step for me: add the site to Google Search Console and submit the sitemap |
| 12 | Click everything: nav, case links, demo and repo links | All internal pages and all GitHub repo links return 200 | n/a | Fine |
| 13 | Unknown page, a 3,000-character path, `POST /` | 404 page for the unknown and long paths (with `noindex`); `POST /` → 405 | n/a | Fine; the 404 page links home |
| 14 | `http://` | 301 redirect to `https://` | n/a | Fine |
| 15 | `thanks.html` opened directly | Shows "Thanks" without any message being sent | Known limitation | Harmless (`noindex`, no data) |
| 16 | Caching | Lighthouse flags the short cache time on images and CSS | Known limitation | GitHub Pages sets it; I can't change it there |
| 17 | The contact form itself | Not connected on GitHub Pages | Known limitation | Connects when the site moves to Netlify, or I add a form service |

## Retest after the fixes (live site)

Firefox and Chromium × phone width (390 px) and desktop (1280 px) × JavaScript on and off × home, work and an unknown page. All 24 runs pass:

- Every page returns the right status (200, or 404 for the unknown page).
- No sideways scroll and no broken images.
- No buttons under 44 px tall.
- No JavaScript errors.
- On the home page, the form is hidden and the "not connected" note shows.

Form abuse, both browsers, after the fixes:

| Case | POSTs sent | What the browser flagged |
|---|---|---|
| Empty | 0 | name, email, message |
| Bad email | 0 | email |
| Spaces only | 0 | name |
| Script tag + emojis + SQL | 1 | (known limitation 7) |
| 5,000 characters by script | 1 | (known limitation 8) |
| Valid, double click | 1 | (was 2 in Chromium before fix 3) |

Screenshots of the Firefox run: [phone](../docs/break-firefox-390.png), [desktop](../docs/break-firefox-1280.png).

## Still to do

- **Hardening review.** The brief asks for a mentor or structured peer review of this list. That hasn't happened yet; I'll book it and add its must-fixes here.
- Google Search Console (limitation 11).
- I have **not** opened the site on a real phone yet. The phone results above are from a browser set to phone width.
