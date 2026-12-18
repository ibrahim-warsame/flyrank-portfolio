# Portfolio: Ibrahim Warsame

My portfolio site for the FlyRank AI Internship, General AI Fluency track. Plain HTML and CSS, deployed on Netlify.

- [`site/`](site): the website, ready to drag onto https://app.netlify.com/drop. Pages: Home, Work, Thanks (contact form), 404.
- [`fluency/`](fluency): the written AI Fluency deliverables. [`fluency/STATUS.md`](fluency/STATUS.md) maps every portal item to what is done and what is left.
- [`tools/shoot.py`](tools/shoot.py): run it before each deploy. It makes the social-share image, takes phone and desktop screenshots into `docs/`, and fails if a local link or image is broken, a button is too small to tap, or a page scrolls sideways on a phone.

```bash
pip install playwright && python -m playwright install chromium
python tools/shoot.py
```

| Phone | Desktop |
|---|---|
| ![Home on a phone](docs/phone-index.png) | ![Home on desktop](docs/desktop-index.png) |
