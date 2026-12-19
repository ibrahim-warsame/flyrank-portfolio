# Ladder run 1 (+ goal), ChatGPT, 2026-12-19
Chat: https://chatgpt.com/c/6b267248-96a4-83ea-9371-c86cf503a75a

Prompt: `Write backend code for my shop's orders. The goal: one endpoint a customer can call to check the status of their order by order number (pending, packed, out for delivery, delivered).`

Output (excerpt): Real code this time, ~150 lines of TypeScript for `src/app/api/orders/status/route.ts` (Next.js + Supabase, pulled from memory again). `POST /api/orders/status` with `{orderNumber, phone, turnstileToken}`; it added a second factor on its own ("knowing an order number alone should not grant access"), Kenyan phone normalisation, IP and phone rate limits, Cloudflare Turnstile, and one generic 404 "whether the order number or phone is wrong". Then a "corrected" status mapping that contradicts the one inside the code (confirmed → packed vs confirmed → pending), a curl example and an 8-row test table. It also returns **409 "no longer active" for cancelled orders**, which tells a stranger the order exists, contradicting its own generic-404 rule.
