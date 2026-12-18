# Week 8: Make It Do Something

**The one feature: the contact form** on the Home page (`site/index.html`, `<form name="contact">`). It is the site's one action, so it is the one thing worth making dynamic.

## How it is wired

- `data-netlify="true"`: when Netlify deploys the site, it finds this form and starts storing submissions. No server, no second service.
- A hidden `form-name` field: Netlify uses it to match a submission to the form.
- `netlify-honeypot="company"`: a hidden field that people never see but spam bots fill in. Netlify drops any submission that has it filled.
- `required`, `type="email"` and `maxlength` on every field: the browser refuses an empty or broken form before it is sent.
- `action="thanks.html"`: after sending, the visitor lands on a thank-you page instead of a blank one.

## What you still have to do (it only works once deployed)

1. Deploy the `site/` folder (see [DEPLOY.md](DEPLOY.md)).
2. In Netlify: **Forms → enable form detection**, then deploy once more.
3. Send a real test message from your phone.
4. Screenshot the submission in **Netlify → Forms → contact**. That screenshot is the evidence.
5. Optional: **Forms → Notifications → Email**, so every submission also reaches your inbox.

## Explainer: notes for you to put in your own words

The brief wants this in your words, so these are notes, not the answer:

- **A backend** is code that runs on a server, not in the visitor's browser. It can keep data and do work the visitor never sees.
- **My site has no backend of its own.** Netlify's form handling acts as one: it is a server I don't run.
- **Data flow:**
  1. The visitor fills the form, and the browser checks the required fields.
  2. The browser sends a POST with the fields to Netlify.
  3. Netlify checks the honeypot and stores the submission.
  4. The browser is sent on to `thanks.html`.
  5. I see the message in the dashboard, or by email if notifications are on.
