# Week 4: Three Roads (choose the stack)

> How this was made: the three options and the pressure test were produced with AI from the four constraints below; the decision follows them.

## The four constraints given to AI

1. **Free only.**
2. **Skill:** comfortable with HTML, CSS, JavaScript, Node and Python backends; not a designer.
3. **What the site must do:** two pages (Home, Work), two case studies with real screenshots and repo links, one action (Email me).
4. **How the work is shown:** screenshots, links to public GitHub repos, long-form reading. **Nothing dynamic yet**, except one contact form later (Week 8).

## Three options, simplest to most powerful

| | A. Plain HTML + CSS on Netlify | B. Astro (static site generator) on Netlify | C. Next.js on Vercel |
|---|---|---|---|
| How I'd build | Hand-written `index.html`, `work.html`, one `style.css` | Markdown case studies plus one layout component | React pages, App Router |
| Free hosting | Netlify drag and drop; no Git needed | Netlify from GitHub | Vercel from GitHub |
| Needs a backend? | No. The contact form is Netlify Forms, with no server | No | Optional (API routes) |
| Real trade-off | Header and footer are copied on each page. Fine for 2 pages, annoying at 10 | A build step and a framework to learn. Easier to add cases later | Most power, most to maintain. Overkill for two static pages |

## Pressure test

- **What breaks if I pick A?** Repeating the header and footer on every page; nothing else at this size.
- **What do I maintain if I pick C?** Framework upgrades, a build pipeline, React for what is static text.
- **Can I finish in time?** A: yes, it already exists. C: risky.
- **Does it show the work the way it needs to be shown?** All three show screenshots and links equally well.

## Decision

**Chosen: A, plain HTML and CSS on Netlify.** The site is two pages of text and screenshots. Every line is something I can explain, and the contact form needs no backend because Netlify Forms catches it.

**Not chosen:**

- **B:** I'll move to it when the Work page has more than five cases.
- **C:** I already use Next.js in my BE-09 project, but here it would be power I don't need.

**Can I maintain this?** Yes: there is no build, no dependencies, nothing to upgrade.

**Backend:** not yet.

## Update, 19 December 2026: where it is hosted today

The stack is unchanged: plain HTML and CSS, no build. The host is **GitHub Pages** for now, at https://ibrahim-warsame.github.io, because I have no Netlify account yet and GitHub Pages needed nothing new. The cost of that choice is the contact form: Netlify Forms only works on Netlify, so on GitHub Pages the form is hidden and the page points to GitHub instead. Moving to Netlify later is one drag-and-drop of the same folder.
