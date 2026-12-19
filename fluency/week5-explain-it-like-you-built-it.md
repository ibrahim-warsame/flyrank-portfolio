# Week 5: Explain It Like You Built It

**The piece:** why the EVΛFIT case sits in two columns on a laptop but stacks into one column on a phone. It is two lines in [`site/style.css`](../site/style.css):

```css
.case { display: grid; gap: 2rem; align-items: start; }
@media (min-width: 52rem) { .case { grid-template-columns: 1.05fr 1fr; } }
```

and, in `index.html`, a `<div class="wrap case">` that holds two children: the text (problem, what I did, what came of it) and the `<figure>` with the report image.

## In plain words

Think of `.case` as a shelf, and its two children as two boxes on the shelf.

**`display: grid`** says: "I'm going to arrange my boxes in a grid." But it doesn't say how many columns yet, and a grid with no columns named has exactly one. So by default the text box sits on top, the image box underneath, and `gap: 2rem` leaves some space between them. That is the phone layout. I didn't write anything special for phones: it is the starting point.

**`@media (min-width: 52rem)`** is a condition: "only use what's inside these brackets if the screen is at least 52rem wide." A rem is the size of one letter at the page's base font size, 16 pixels here, so 52rem is about 832 pixels. A laptop passes that test; a phone doesn't.

**`grid-template-columns: 1.05fr 1fr`** is what happens when the test passes: two columns now. `fr` means "a fraction of the free space", so the shelf is split into 1.05 parts plus 1 part. The text gets a tiny bit more than half, because it is the thing you read, and the image gets the rest. Both boxes now sit side by side.

**`align-items: start`** stops the shorter box from being stretched to the height of the taller one. Without it, the image's white frame would grow tall and empty next to a long text.

## Why it's built this way round

The phone layout comes first, with no condition, and the wide layout is added on top. If the condition never matches, say on an old phone or a narrow window, the page still works: one readable column. Done the other way round, starting from two columns, a phone would squeeze two columns into 360 pixels and the text would be unreadable.

## How to check you understand it

Delete the `@media` line, and the laptop shows the phone layout: image under text, very wide. Change `52rem` to `20rem`, and phones also get two columns, with the text squeezed into a narrow strip.

*How this was written: Claude Code walked through the live CSS and wrote this explanation of it.*
