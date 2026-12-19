# PF-04: Personal website live, and how DNS gets you there

**Live URL (HTTPS, host's free domain):** https://ibrahim-warsame.github.io

**Host:** GitHub Pages. The brief lists it as an accepted path alongside Netlify. The site is the plain HTML and CSS in [`site/`](../site), served from the repo [`ibrahim-warsame.github.io`](https://github.com/ibrahim-warsame/ibrahim-warsame.github.io). The URL is my name, so it can go on a CV as it is.

**What is on it:** who I am and what I build, the EVΛFIT Inbox case, eight backend repos with links, and a link to my GitHub. **Not on it yet:** LinkedIn, CV and booking links. The site is also not yet linked from my LinkedIn profile or CV. Those are the open items for this assignment.

---

## DNS walkthrough

**What DNS does.** Computers find each other by IP address, a number like `185.199.108.153`. People remember names like `ibrahim-warsame.github.io`. DNS, the Domain Name System, is the internet's phone book: it turns the name into the number.

**What happens when someone types my address:**

1. **The browser checks its memory.** If it looked up this name a few minutes ago, it reuses the answer and skips everything below.
2. **It asks a resolver.** The resolver is usually run by your internet provider, or a public one like 1.1.1.1. Its job is to find the answer for you and remember it for a while.
3. **The resolver walks down the name from the right.** It asks a *root* server, "who handles `.io`?", and gets the `.io` servers. It asks those, "who handles `github.io`?", and gets GitHub's **authoritative nameservers**: the servers that hold the official records for that domain.
4. **The nameserver answers with a record.** For `ibrahim-warsame.github.io` that is a set of **A records**. An A record means "this name lives at this IPv4 address". On 19 December 2026 the answer was `185.199.108.153`, `.109.153`, `.110.153` and `.111.153`, which are GitHub Pages servers, plus four IPv6 addresses in AAAA records.
5. **The resolver sends the answer back** and keeps it for as long as the record's *TTL* (time to live) allows, so the next visitor is answered faster.
6. **The browser connects to one of those IPs over HTTPS.** It says which site it wants (`ibrahim-warsame.github.io`). GitHub's servers show a certificate for that name, which is the padlock, and send back `index.html`.

**What a CNAME record is.** A CNAME is an alias: "this name is really that other name, go look that one up instead." It points to a *name*, never directly to an IP address. If I buy a domain later, I would add a CNAME so that `www.mydomain.com` points to `ibrahim-warsame.github.io`. Then visitors' resolvers follow the alias to GitHub, and GitHub keeps managing the real IP addresses. I never have to update them when GitHub changes servers.

**Why I don't need a custom domain yet.** `github.io` already has working DNS and an automatic HTTPS certificate. A custom domain would add steps 3 and 4 for my own domain (my registrar's nameservers, my CNAME) on top of the same final hop to GitHub.

---

*How this was written: with Claude Code as a tutor. The addresses in step 4 come from a real lookup (`nslookup ibrahim-warsame.github.io 1.1.1.1`) on 19 December 2026.*
