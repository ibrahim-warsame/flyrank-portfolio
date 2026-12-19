# FL-02: Prompting fundamentals on a real task

**Task (from my FL-01 audit, task A):** write the product listing for one EVΛFIT product, a sports-supplement shop in Kenya. The product is Applied Nutrition Creatine 3000, 120 capsules, KES 1,840. The facts come from the shop's own product data. The bar from FL-01: brand, size and price up front, only facts I can back up, readable on a phone.

**Tool:** ChatGPT (free plan, signed in, memory on), 19 December 2026. Each version ran in a fresh chat. The full prompt and output for each version are in [runs/fl02/](runs/fl02), with a link to the chat.

## The six versions

| # | Technique added | Output (excerpt) | What changed in the output, and why |
|---|---|---|---|
| 0 | none: `Write a product description for Creatine 3000 capsules.` | ~200 words: tagline "Boost Strength. Build Power. Improve Performance.", 5 "Key Benefits" including "Supports Muscle Growth", "Ideal For: Bodybuilders, athletes…" | Generic supplement copy. No brand, size, price or real directions, and three benefit claims I can't back up. It didn't know the product, so it filled the gaps with the category's usual marketing. |
| 1 | **Role:** "You are the product copywriter for EVAFIT, an online sports-supplement shop in Kenya." | ~250 words: "Take your training to the next level…", now "Promotes muscle growth", a new "Who Is It For?" list, a sign-off "Make every rep count with EVAFIT." | **This made it worse.** It got longer and more salesy, and the claims stayed. A copywriter role without facts just means more confident marketing. The one useful change: it ended by asking me to confirm the brand and the 3,000 mg dose before publishing. So it knew what was missing. |
| 2 | **Context and motivation:** the real product facts, "use only these", and why (customers read it on a phone before paying cash on delivery; an unbacked health claim loses trust and breaks advertising rules) | "Applied Nutrition Creatine 3000 – 120 Capsules / Price: KES 1,840 / …approximately 3 g of creatine monohydrate…" plus "Product Details", "Directions for Use", "Important Information" sections | The biggest single jump. Every fact is now correct and the benefit claims are gone. Giving the reason, not just the rule, also brought in the water-weight note and cash on delivery. Still ~170 words with 3 headings, and it repeats the brand and the label instruction. |
| 3 | **Few-shot example:** one listing in the house style for a different product (Creatine Gummies) | ~70 words in the exact house pattern: name line, one-line summary, "What's inside:", "How to use:", "Good to know:" | Length and tone matched the example at once. The headings and repetition are gone. **New failure:** it copied the example's selling points as well as its shape. "Pure" and "no shaker, no mixing required" came from the gummy example, and the capsule facts don't say either. ChatGPT itself offered a "Remove unsupported convenience claims" button. |
| 4 | **Output structure:** exact lines, a 15-word cap on line 2, 80 words max, plain text, nothing after it | 64 words: "Creatine monohydrate capsules for convenient daily creatine intake." … "Take the label serving (around 3-4 capsules) daily with water, any time, including rest days." | The tightest output. "Pure" and "no shaker" are gone because the 15-word line left no room for borrowed selling points, and the follow-up questions and suggestions stopped. One soft word is left: "convenient", which isn't in the facts. **This is the version I'd ship (after deleting "convenient").** |
| 5 | **Step decomposition:** list the facts, draft, check every claim as SUPPORTED or NOT IN FACTS, then give a final version | Step 1 listed all 15 facts correctly. Step 3 marked all 16 claims SUPPORTED, including "Convenient daily use" and "Without mixing — SUPPORTED (capsules are taken with water, not mixed)". | **This didn't help, and in one way it was worse.** The self-check passed claims that are not in the facts, and "without mixing" came back after v4 had removed it. The final listing was the draft unchanged, run together as one paragraph (the line structure from v4 was lost). The visible checklist *looks* rigorous, which makes it more dangerous than no checklist: a reviewer would trust it. |

**What I learned:** context (v2) did more than everything else combined. The example (v3) fixed tone and length but also copied the example's content. Structure (v4) cleaned that up. The most useful lesson came from v5. Asking the same model to check its own claims in the same answer is not a check: it graded itself and passed. If a claim check matters, it has to be done by something else: me, a second prompt in a new chat with only the facts and the draft, or a simple word list.

## Cross-model comparison (final prompt = v4)

**ChatGPT** (the v4 run above):

> Applied Nutrition Creatine 3000 Capsules (120 capsules), KES 1,840.
> Creatine monohydrate capsules for convenient daily creatine intake.
> What's inside: Roughly 3 g creatine monohydrate per serving, with no flavouring or fillers beyond the capsule.
> How to use: Take the label serving (around 3-4 capsules) daily with water, any time, including rest days.
> Good to know: An early 1-2 kg scale increase is water drawn into the muscle, not fat.

**Claude** (Claude Opus 5.5, the same v4 prompt pasted unchanged). *How it was run, honestly:* this did not go through claude.ai. The browser automation I used can't open claude.ai, and I have no Claude API key. It was run in Claude Code, the assistant that helped me set up this experiment. That session had seen the earlier versions, so the run is **not blind**. Treat it as a weaker data point than the ChatGPT runs, each of which was a fresh chat.

> Applied Nutrition Creatine 3000 (120 capsules), KES 1,840.
> Creatine monohydrate in capsule form, for daily use.
> What's inside: roughly 3 g creatine monohydrate per serving, with no flavouring or fillers beyond the capsule.
> How to use: take the serving on the label (around 3–4 capsules) daily with water, any time of day, rest days included.
> Good to know: creatine draws water into the muscle, so an early 1–2 kg rise on the scale is water, not fat.

| | ChatGPT | Claude |
|---|---|---|
| Accuracy | One word not in the facts: "convenient" | No words outside the facts |
| Tone | Slightly more "copywriter": compresses ("the label serving", "scale increase") | Plainer, close to the wording of the facts; reads a bit flat, more like a label than an ad |
| Structure | Followed all 5 lines and the 80-word cap (64 words) | Followed all 5 lines (about 70 words) |
| Failure points | Adds small selling words when a line has room; across v3–v5 it kept borrowing claims from context | Leans on copying the given phrases almost word for word, so the copy is only as good as my fact sheet. And this run wasn't blind (see above) |

**So:** for a shop where one unbacked claim costs trust, the plainer output is safer. ChatGPT's needs one word deleted. Neither is good enough to publish without a human reading it against the facts. That is the v5 lesson again.

## Reusable template

Fill in the parts in `<>`. Delete the example block if you have no example.

```text
You are the product copywriter for <shop>, <what it sells, where>.
Write the listing for <product>.

Product facts (use only these):
<brand, name, size, price>
<what's in it, per serving>
<directions>
<one thing customers often misunderstand>

Why this matters: <who reads it, where, before doing what>. A claim we can't back up
<costs us what>, so state only the facts above. Do not add adjectives that aren't in
the facts (for example: pure, convenient, premium, best).

Here is one listing in our house style, for a different product. Copy its tone and
length, not its selling points:
"<one real listing you are happy with>"

Output exactly this and nothing else:
line 1 = brand, product name, pack size and price
line 2 = one sentence of at most 15 words on what it is
then "What's inside:", "How to use:" and "Good to know:", one sentence each.
At most 80 words. Plain text: no headings, bold, emojis, sign-off or questions.
```

Then check it in a **separate** chat: paste only the facts and the output, and ask "List every claim in this text that is not stated in these facts." Don't ask for the check in the same prompt (see v5).

Two lines in this template were added after the runs and haven't been tested yet: "Do not add adjectives…" and "Copy its tone and length, not its selling points". I added them because "convenient" and "no shaker" were the failures I saw.

## Not done

- The brief also asks me to work through the basics chapters of Anthropic's Prompt Engineering Interactive Tutorial. I haven't done that yet; this log covers only the iteration part.
