# Ladder run 4 (+ constraints), ChatGPT, 2026-12-19
Chat: https://chatgpt.com/c/6b2673ad-3df8-83e8-843e-416718b2bee7

Prompt: run 3 + `Constraints: order numbers are guessable (#1042, #1043...), so the caller must also send the last 4 digits of the phone on the order; if either value is wrong, answer exactly as for an unknown order (same 404 status and same body) so nobody can probe which order numbers exist. Never return any part of the phone number or the rider's name. Parameterised SQL only. Standard library + FastAPI only, no ORM.`

Output (excerpt): `app.py` with a shared `UNKNOWN_ORDER = {"detail": "Order not found."}` constant, `@app.get("/api/orders/{order_number}")` with `phone_last4: str = Query(..., min_length=4, max_length=4)`. Curl results: `#1042?phone_last4=1234` → 200 `{"order_number": "#1042", "status": "packed", "updated_at": ...}` (no rider, no phone); unknown order *or* wrong digits → identical 404; `phone_last4=12ab` → **404**, not the 400 the format asked for.
New problems: the phone digits travel in the **URL query string**, which ends up in server and proxy logs, and the "bad request" example is no longer a bad request.
