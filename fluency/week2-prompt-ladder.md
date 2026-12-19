# Week 2: The Prompt Ladder

**Track task:** backend. **Tool:** ChatGPT (my signed-in account, memory on), 19 December 2026. Six runs, each in a fresh chat; the full outputs are in [runs/](runs) with links to the chats.

**Baseline (the kind of prompt I'd have typed a month ago):**

> Write backend code for my shop's orders.

| Run | Layer added (one per version) | What changed in the output | What still failed | What to try next |
|---|---|---|---|---|
| 0 | none | No code at all. It pulled my EVΛFIT website stack from ChatGPT's memory, then wrote a feature table, an order lifecycle and nine security rules, and asked me what to build | Nothing usable; it answered a question I hadn't asked | Say what the code is for |
| 1 | **Goal:** one endpoint to check order status by order number | Real code (~150 lines of TypeScript). It added a phone check by itself and one generic 404 | Wrong stack (Next.js from memory). It contradicted its own status mapping, and it returns **409 for cancelled orders, which tells a stranger the order exists** | Give it the real stack and table |
| 2 | **Context:** separate Python 3.12 + FastAPI + SQLite service, my real `orders` table, callers | Switched to FastAPI and used my real columns and four statuses | The answer grew to 8 sections (tree, .env, diagrams, tables), with the code buried in the middle. It returned the **rider's name** to any caller, and ended with an A/B/C question | Pin the output shape |
| 3 | **Output format:** one `app.py`, three curls with exact status and body, ≤3 lines of prose | Exactly the shape asked for: one file, three curls with bodies, no prose, no question | **This made it worse.** The phone check disappeared: it became `GET /api/orders/{number}`, so anyone can walk #1001, #1002… and read status and rider name | State the security rules as hard constraints |
| 4 | **Constraints:** last-4 phone digits required, identical 404 for wrong order or wrong digits, no phone or rider in output, parameterised SQL, no ORM | Phone check back, a shared `UNKNOWN_ORDER` body for both failures, rider name gone | Its "bad request" example now returns 404, not 400. The digits travel in the URL query string, where server logs record them | Make it prove each rule |
| 5 | **Verification:** `test_app.py`, one test per rule, temporary database; list the rules first | Listed the five rules first. Malformed input is now a real 400, and a `create_app()` factory makes it testable against a temporary database | Digits still in the URL (I never asked otherwise, so that one is on my prompt). The "5 tests passing" is its claim; the test file wasn't run | Add "send the phone digits in the JSON body of a POST, never the URL" |

**What I learned:** the biggest jump was run 1, where the goal turned an essay into code. The most useful lesson was run 3. Asking for a tighter format silently dropped a security property it had volunteered in runs 1 and 2. A model's good defaults aren't guarantees; if a rule matters, it has to be in the prompt, and preferably in a test.

## Final reusable prompt

Swap the parts in `<>`:

```text
Write <language + framework> code for one endpoint: <what it does, for whom>.

Context: <stack and versions>. Existing table(s): <paste CREATE TABLE>. Callers: <who calls it>.

Output format: one complete file, <name>, in a single code block. Then one curl per case below, each followed by the exact expected status code and JSON body. At most 3 lines of prose, no headings, no questions back to me.

Constraints:
- <the security rule, e.g. the caller must prove ownership with X; if X or the id is wrong, return exactly the same 404 as an unknown id>
- Never return <fields that must stay private>.
- Secrets and personal data go in the request body of a POST, never in the URL.
- Parameterised SQL only. <allowed libraries only>.

Verification: also give <test file> (<test framework>, temporary database, never the real one) with one test per rule: <list every rule as an expected status/body>. Before the code, list the rules you are testing, one line each.
```

*How this was done: Claude Code typed each version into my ChatGPT account and copied the output into [runs/](runs). The notes compare each run with the one before it.*
