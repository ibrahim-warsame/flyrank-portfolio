# Week 3: The Through-Line, the Identity Kit, the Images

> **DRAFT.** The brief says "use AI for ten options, then pick and sharpen one; the choosing is yours". Below are the options and my pick; change the pick if another one sounds more like you.

## The one-line claim

Ten options:

1. I build backend APIs that put AI to work inside a real business.
2. Backend APIs with AI inside, proven on my own shop.
3. I put AI to work in a real store, behind APIs I build.
4. Backend engineer. Shop owner. The AI runs in both.
5. From customer message to sorted inbox: APIs that use AI for real work.
6. I build the backend that lets a small business use AI safely.
7. APIs that make AI useful, tested on real customers.
8. I ship backend systems where AI does one narrow job well.
9. Junior backend engineer who already runs AI in production at his own shop.
10. I turn messy business work into APIs, with AI where it helps.

**Picked: #1**, "I build backend APIs that put AI to work inside a real business." It matches the Week 1 proof statement word for word, so the site and the proof say the same thing.

## Content map

Every action points to one thing: **Email me**.

| Page | Sections, in order | Case placed | Call to action |
|---|---|---|---|
| Home (`index.html`) | 1. Claim + bio + Email me / See the work · 2. Case 1 summary (3 beats + report image) · 3. Case 2 teaser · 4. Contact form | EVΛFIT Inbox leads (strongest) | "Email me" (hero), "Send" (form) |
| Work (`work.html`) | 1. Intro · 2. Case 1 full (3 beats, decisions, image, repo link) · CTA band · 3. Case 2 (8 cards with repo links, one proof image) · CTA band | Inbox first, backend series second | "Email me" after each case |
| Thanks (`thanks.html`) | Confirmation + back to work | – | "Back to the work" |

### Still need to gather

- [ ] Real numbers from EVΛFIT for Case 1, only measured ones. For example: messages a day, how long sorting took before, how long it takes with the Inbox.
- [ ] A photo of you, if you want one (a real photo, never generated).
- [ ] Your email address for the "Email me" action, or decide the contact form is the action.
- [ ] Your LinkedIn and CV link, if you want them in the footer (PF-04 asks for them).
- [ ] Optional: a short demo GIF of the Inbox.

## Identity kit

- **Fonts:** Space Grotesk (headings), Inter (text). Both free on Google Fonts.
- **Palette:**

  | Role | Hex |
  |---|---|
  | Main (deep teal) | `#1E5B4F` |
  | Text (near-black) | `#16181D` |
  | Background (near-white) | `#FAFAF7` |
  | Accent, used only for the action button | `#D98E2B` |

- **Logo / favicon:** [`site/favicon.svg`](../site/favicon.svg). It is an "IW" monogram on teal with one amber dot.
- **Style note:** Space Grotesk and Inter on near-white, deep teal for structure, and amber only where I want a click. The mood is calm and workmanlike, so the screenshots of real systems are the loudest thing on the page.

Contrast, computed with the WCAG formula: text on background 17.0:1, teal links on background 7.5:1, white on teal 7.9:1, near-black on amber 6.6:1, grey text on background 6.5:1. All pass WCAG AA.

## Images

Every image of the work is a real capture from the repos, cropped and compressed to WebP:

| Image | Where | Source |
|---|---|---|
| `inbox-report.webp` | Home + Work, Case 1 | The daily PDF from the Inbox demo run (top half) |
| `job-retries.webp` | Work, Case 2 | Inngest dashboard: a job retried twice, then failed |
| `og-image.png` | social share preview | Made from the claim in the identity kit |

**Rejection note.** *(Yours to write. The brief wants one or two lines on a generated image you rejected and why. The site currently uses no generated images. If you try one, for example an abstract header, write why you kept or cut it.)*
