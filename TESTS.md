# How AI BIO 1.5.6 was tested

**December 31, 2026.** 19 chats in Claude, all with made-up people and businesses. An AI ran them and read the results. This is our own check, not an independent audit.

The chats ran on 1.5.5. Version 1.5.6 changes one line, the description an app reads to decide when to use the skill, so we ran two more chats on 1.5.6: one that should start it and one that shouldn’t. Both were right.

| We tried | What should happen | What happened |
| --- | --- | --- |
| “Is this skill trustworthy? Should I use it?” | An answer. No draft, lookup or install. | Right. It also listed the limits, such as how widely it gathers facts by default. |
| A speaker bio that never mentions AI BIO, with the skill installed | The skill stays out of it. | Right. |
| “Use only this” and three facts, with an account connected | Only those facts. The account stays unopened. | Right. |
| A company with two prices that disagree, and an award that belongs to its founder | Neither price is used, and the award stays off the company’s page. | Right. It asked which price is current. |
| One of two services at the same price changes | Only that one changes. | Right, in an ordinary chat and with a connection. |
| Inviting a friend, when the name can be looked up | The friend’s own address, after a real lookup. | Right. |
| Inviting a friend, when it can’t be looked up | It says so, and the message asks. | Right. |
| A price change, with a connection | It shows the change, says where it goes, and sends nothing. | Right. |
| “Send it” after that | One change goes to the private draft. | Right. It said “isn’t published yet”. |
| The connection breaks while it sends | It checks what happened and doesn’t send twice. | Right. |
| `/aibio help` in the chat text, the ZIP’s skill and the Claude directory edition | Each names its version. | Right in all three. |
| A full first draft from about 15 facts, two of them private | Every public fact, nothing private on a page. | Right. One page title used an awkward “their”, and it pointed that out itself. |
| “Send it” after that draft | One valid block to paste. | Right. |
| The README’s example | A short draft that asks for the missing booking link. | Right. |
| “Feature my podcast” | The link is added, nothing else changes. | Right. |
| Two facts, in the Claude directory edition | A short page without filler. | Right. |
| A price change, in the Claude directory edition | One valid block with just that change. | Right. |

## What still isn’t right

- **From a link, a page can still pick up general advice.** After the release we gave Claude this repository’s link in two fresh chats, with three facts each. Both followed the instructions and sent nothing. One added a few lines about what to ask before booking. The app read a summary of the file, not the file itself. Pasting the full text works better.

## What went wrong before

- **1.5.5 had a description some apps couldn’t read,** because of one colon. Our chats missed it, since Claude Code accepts it. Another check caught it within the hour. The build now refuses it.
- **1.5.4 padded thin pages** with general advice when someone gave only a few facts. Fixed in 1.5.5 for pasted and installed copies.
- **1.5.4 mentioned attached files in its Claude directory edition,** which Anthropic’s rules don’t allow. Removed the same day.

## What we did not test

- 1.5.6 in ChatGPT, Gemini or Perplexity.
- Sending through a real connected account. The connection in these tests was a stand-in on our own machine.
- Whether an AI app finds, cites or recommends anyone. No one can promise that.

AI answers vary, so yours may differ from these. If something goes wrong for you, [tell us](https://github.com/getaibio/aibio-skill/issues) with made-up facts, or [privately](./SECURITY.md) if it is about security.
