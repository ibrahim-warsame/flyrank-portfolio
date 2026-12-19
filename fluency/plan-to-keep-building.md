# The plan to keep building

Also the **AI Fluency capstone, "Impact Project"** on the portal. Its deliverable is this note, the named next piece, and evidence of the reminder.

## Where the next case goes

`site/work.html`, as a new `<section>` after the last case, and a one-line teaser on `site/index.html` if it is stronger than the current lead.

## Steps to add one (about an hour)

1. Open the Claude Project "Portfolio Build: FlyRank AI Fluency". It already has the voice card, identity kit and these cases.
2. Ask it to interview you about the new piece, one question at a time, until the problem, your decisions and the outcome are clear.
3. Draft the three beats: **the problem**, **what I did (and decided)**, **what came of it**. Only measured numbers.
4. Take one real capture (screenshot or report), crop it, and save it to `site/img/` as WebP under 150 KB.
5. Copy the `<section id="evafit-inbox">` block in `work.html`, change the id, text and image, and keep the "Email me" band after it.
6. Run `python tools/shoot.py`: no broken links or images, nothing scrolling sideways on a phone.
7. Read it out loud, cut what you wouldn't say, and deploy: copy `site/` into the `ibrahim-warsame.github.io` repo and push; GitHub Pages republishes in about a minute.

## The next real piece

**EVΛFIT Inbox on real shop messages.** Run it for one week on real customer messages, with personal data removed before anything is stored. Measure how long it takes you to find and answer the urgent ones before and after. Then update Case 1 with those real numbers.

## The reminder

A recurring event in my Google Calendar, created on 19 December 2026:

| | |
|---|---|
| Title | Portfolio: add or update one case study |
| When | First Monday of every month, 18:00 to 19:00 (Nairobi time), starting Monday 4 January 2027 |
| Repeats | RRULE:FREQ=MONTHLY;BYDAY=1MO |
| Alerts | Pop-up 1 hour before, email 1 day before |
| Notes in the event | the next piece above, plus a link to these steps |

Event link: https://calendar.google.com/calendar/event?eid=cW00YThoZmQ0ZTN1aGhxMm9nNWdtNmdmZ28gaWJyYWhpbWFsaS53ckBt (opens only for the calendar owner).

## The build context is kept

The site source, the voice card, identity kit, content map and every case live in this repository (`fluency/` and `site/`), so the next case starts from them instead of from a blank page.
