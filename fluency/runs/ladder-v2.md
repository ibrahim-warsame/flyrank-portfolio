# Ladder run 2 (+ real context), ChatGPT, 2026-12-19
Chat: https://chatgpt.com/c/6b2672ea-7fe8-83ea-8243-d53f08927f2b

Prompt: run 1 + `Context: this is for a small separate service, not the website repo. It is Python 3.12 + FastAPI with a SQLite file, and the existing table is: CREATE TABLE orders (...order_number, customer_phone, status, rider_name, updated_at). The endpoint will be called by a WhatsApp bot and by the website.`

Output (excerpt): Switched to the stack I named: a project tree, requirements.txt (fastapi, uvicorn, pydantic, python-dotenv), `main.py` with an `OrderStatus` enum using my four statuses, `POST /api/orders/status` taking `{order_number, customer_phone}` and querying my real columns. Example responses for found, packed and "Order not found or verification failed." Then .env/.gitignore, run command, an integration diagram, an 8-row "production considerations" table, and it ended by asking me to choose A/B/C for verification. The success response **includes `rider_name` to any caller**, and the whole thing is spread over 8 headed sections; the code is one block among many.
