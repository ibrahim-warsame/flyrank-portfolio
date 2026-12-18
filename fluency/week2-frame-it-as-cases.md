# Week 2: Frame It as Cases

> **DRAFT: read every line out loud and rewrite anything you would not say.** The brief asks you to be interviewed by AI and answer "honestly and messily". These drafts are built only from facts in your repos, so the interview step and the final wording are still yours. Paste this into your Claude Project and ask it to interview you on each case, one question at a time, then replace my sentences with yours.

## Voice card

**Direct, plain, specific, calm, no buzzwords.**

(Standing instruction for the Claude Project: "Write like me: direct, plain, specific, calm, no buzzwords. Short sentences. Numbers only if I measured them.")

## The sitemap this covers

From Week 1, after the pressure test: **Home** (claim, short bio, Email me) → **Work** (EVΛFIT case first, the backend series second, Email me after each). The library system was cut.

---

## Case 1: EVΛFIT Inbox

**The problem.** EVΛFIT sells sports supplements online in Kenya. Customers write on WhatsApp, Instagram, email and the website. Most messages are routine ("where is my order?"), but a few really matter: "is creatine safe with my kidney problem?", "the tub arrived crushed". To find those few, someone had to read every message, and an urgent one could sit under twenty easy ones.

**What I did, and what I decided.** I built an API that takes a message, answers in about 20 ms, and sorts it in the background with an LLM: category, urgency, and whether a person must answer.

- It never replies to customers; health questions always go to a person.
- If the model is slow, it retries.
- If the model keeps failing, the message still lands in the inbox, marked for a person. Nothing is lost.
- The same question asked twice costs one model call, because of the cache.
- Every evening at 20:00 a PDF lists what is still open.

**What came of it.** It runs from the README in two commands, and 26 tests cover retries, crashes, expired logins and the cron. In the demo, 5 of 30 messages were answered from the cache. The first PDF exposed a real bug: "Can you deliver to Kisumu by Friday?" came out as a health question, because "deliver" contains "liver". So far it has run only on invented messages. *(Your edit: add what happened when you tried it on real shop traffic, with real numbers only.)*

## Case 2: Eight backend builds, one skill each

**The problem.** I could write code that worked on my machine. I could not yet show a stranger an API that validates its input, keeps its data, protects its routes and fails politely.

**What I did.** I built one small repo per skill, each with a README a stranger can run:

- CRUD that grows from memory to SQLite to Postgres in Docker;
- login with Supabase;
- a polite scraper;
- an LLM behind an API, with an eval set;
- background jobs with retries and a cron;
- PDF reports;
- an AI decision flow in React Flow.

**What came of it.** When I built the Inbox, I copied the LLM client, the PDF approach and the retry ideas from these repos instead of starting again. *(Your edit: which one taught you the most, and why?)*

## Bio (Home page)

I run EVΛFIT, an online supplement shop in Kenya, and I build the systems behind it. I'm a Backend AI Engineering intern at FlyRank and a student at IU International University. *(Your edit: one line only you could write.)*

## Contact / CTA

**Hiring a junior backend engineer? Email me and we'll set up a call.** (The button says "Email me". It is the only action on the site.)

---

## Before / after

**Generic AI line:**
> "I'm a results-driven backend engineer passionate about leveraging cutting-edge AI to deliver scalable, innovative solutions."

**My edited version:**
> "I build backend APIs that put AI to work inside a real business: mine."

**Why it's better:** it names what I build, where it runs and what proves it, with no adjectives a reader has to take on trust.
