# Ladder run 3 (+ output format), ChatGPT, 2026-12-19
Chat: https://chatgpt.com/c/6b267365-00c0-83ea-bced-35f712ae8f3d

Prompt: run 2 + `Output format: one complete file, app.py, in a single code block. Then three curl commands (a found order, an unknown order, a bad request), each followed by the exact expected status code and JSON body. At most 3 lines of prose in total, no headings, no questions back to me.`

Output (excerpt): Exactly the shape asked for: one `app.py` block (sqlite3 + FastAPI, a `VALID_STATUSES` set, a lifespan check that the `orders` table exists), then `curl -i http://localhost:8000/api/orders/EVF-1001` → 200 `{"success": true, "order_number": "EVF-1001", "status": "out for delivery", "rider_name": "John", ...}`, `EVF-9999` → 404 `{"detail": "Order not found."}`, `EVF@1001` → 400 `{"detail": "Invalid order number format."}`. No prose, no question.
But the phone check from runs 1 and 2 is **gone**: it is now `GET /api/orders/{order_number}`, so anyone who guesses #1001, #1002... gets the status and the rider's name.
