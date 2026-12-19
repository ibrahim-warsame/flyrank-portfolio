# Week 4: Empty but Live

**Live URL:** https://ibrahim-warsame.github.io

Unlike the brief's blank page, the site went live already filled in: the Home and Work pages, both case studies, and a 404 page.

![The live home page on 19 December 2026](../docs/live-home-2026-12-19.jpg)

## How it is hosted

- **Stack:** plain HTML and CSS, as chosen in [Three Roads](week4-three-roads.md). No build step.
- **Host:** GitHub Pages, free. The repo [`ibrahim-warsame.github.io`](https://github.com/ibrahim-warsame/ibrahim-warsame.github.io) holds a copy of [`site/`](../site); every push to `main` republishes in about a minute.
- **HTTPS:** automatic on `github.io`.

## Checks done on 19 December 2026

| Check | Result |
|---|---|
| `https://ibrahim-warsame.github.io/` | 200 |
| `https://ibrahim-warsame.github.io/work.html` | 200 |
| An address that does not exist | 404, served by the custom `404.html` |
| Opened in a browser on this laptop | Renders as in the screenshot above |
| Opened on a second device (my phone) | **Not done yet.** The brief asks for it, and it is the next step |

## The Claude Project

The voice card, identity kit, cases and content map are in this repo's [`fluency/`](.) folder. They are ready to load into the Claude Project; loading them is not yet done.
