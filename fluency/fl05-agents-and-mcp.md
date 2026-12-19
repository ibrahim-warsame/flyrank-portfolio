# FL-05: Agents, workflows and MCP

## Workflow or agent?

Anthropic's *Building Effective Agents* draws the line by **who decides the next step**.

- In a **workflow**, I decide the steps in advance and write them into code or configuration. The model fills in one step at a time: classify this, summarise that. The path is the same every time; only the content changes.
- In an **agent**, the model decides what to do next. It gets a goal and a set of tools. It looks at the result of each tool call and chooses the next call, until it judges that the goal is done or it needs a human.

Workflows are predictable, cheap and easy to test, because you can list every path. Agents handle open-ended jobs where you can't list the paths in advance, but they cost more, take longer, and can go wrong in ways you didn't plan for. The essay's advice is to start with the simplest thing that works, and add agency only when the job really needs it.

**My pipeline is a workflow.** I haven't built the FL-04 no-code pipeline yet, so I'm classifying the closest thing I have: the EVΛFIT Inbox. A message arrives, it is stored, and a background job checks the cache. On a miss it asks the LLM for one fixed JSON answer (category, urgency, needs a person). The answer is validated against a schema and repaired once if it's invalid; if it still fails, it falls back to "a person must look". The model never chooses a tool or the next step: the code does. It is a textbook "prompt chain with a gate", and that is on purpose. With customer health questions involved, I want every path known in advance.

## What MCP is

The **Model Context Protocol** is a standard way to plug tools and data into an AI application, the "USB-C port for AI". An MCP **server** wraps one service, such as a calendar, a database or a browser. An MCP **client**, such as Claude Desktop or Claude Code, connects to it, and the model can use whatever the server offers. Without MCP, every app would need its own custom integration for every service.

A server can offer three kinds of things, the **three primitives**:

- **Tools:** actions the model can call, with typed inputs, like `create_event` or `list_projects`. The model decides when to call them. This is where agents get their hands.
- **Resources:** data the application can read and put in front of the model, like a file or a database row. They are read-only context, not actions.
- **Prompts:** ready-made prompt templates the server provides, which the user picks, like "summarise this channel".

## Three tasks chat alone could not do

I use Claude Code with several MCP servers connected. On 19 December 2026 these three ran through them, each touching a live service that plain chat has no access to:

| # | MCP server | Tool called | What it did | Result |
|---|---|---|---|---|
| 1 | Supabase (claude.ai connector) | `list_projects` | Read my live Supabase account to find a free project for a contact form | 4 projects with name, region and status (2 active, 2 paused). That showed the free tier's 2 active slots were full, so I didn't create one |
| 2 | Google Calendar (claude.ai connector) | `create_event` | Created a monthly reminder in my real calendar | Event "Portfolio: add or update one case study", `RRULE:FREQ=MONTHLY;BYDAY=1MO`, first run 4 Jan 2027 18:00 Nairobi, status `confirmed` |
| 3 | Claude in Chrome | `navigate`, `get_page_text`, `javascript_tool` | Opened the FlyRank portal in my logged-in browser and read all 28 AI Fluency assignment briefs | The full text of each brief, which is how this assignment list was planned |

The evidence is the tool-call log from that session, not screenshots: each row was a real tool call with a real response. A chat model alone can't see my Supabase account, write to my calendar, or open a page behind my login.

## What my workflow would need to become an agent

The concrete upgrade: give the Inbox **tools and the decision about using them**, for a narrow job, *"handle 'where is my order?' messages end to end"*:

1. A `lookup_order(order_number, phone_last4)` tool, read-only, from the orders database.
2. A `draft_reply(message_id, text)` tool that writes a **draft**, never a sent message.
3. A loop where the model reads the message, decides whether it has enough to call `lookup_order` or must ask for the order number, and drafts the reply.
4. Guardrails: it may only act on the "order status" category; health and complaint messages still go straight to a person. It can never send; a person approves every draft. It stops after three tool calls.

That is the line between the two. Today the code decides "classify, then queue". The agent version would let the model decide "look this up, then draft", inside walls I set.

*How this was written: with Claude Code, from my own build and the tool calls above.*
