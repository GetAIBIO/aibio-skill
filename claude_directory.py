"""The edition of the skill for Anthropic's plugin directory, written by build.py into packages/claude-directory/. Never edit that folder.

Their policy (support.claude.com, Software Directory Policy, October 27, 2026) says software must not query Claude's memory or
chat history or uploaded files (1.G), or pull instructions from outside (2.F), and must do just what it says (2.B). So this edition works from what the
person says and their own website, offers no schedule, and leaves out the Ownbox part with its extra file. All else is SKILL.md, word for word.

Each pair is (the words in SKILL.md, the words here). The first must be in SKILL.md exactly once: change them there, and the
build stops until the pair here fits again.
"""
EDITS = (
    # Longer than 1.5.4 has it, since this edition starts from fewer facts.
    ("each 100 to 300 words.", "each 100 to 300 words; few facts make a short page, never padded with advice or suggestions."),
    ("or the user asks for their AI BIO or a bio, wants", "or the user asks for their AI BIO, wants"),
    ("Writes from what is already known, never a questionnaire.", "Writes from what you say and your own website, never a questionnaire."),
    ("- Use this chat, past chats, memories, what they attached, their website and their live page.",
     "- Use what they say or paste in this chat, their website and their live page."),
    ("**Gather first, without asking.** Use all you remember. If you can search past chats, search for each: their business; offers and prices; "
     "how they work; results; their story; talks, articles, awards; launches. Read their website, if you can, and `get_my_ai_bio` if connected.",
     "**Start from what they give you:** this chat and their website, if you can open it. Connected? Call `get_my_ai_bio`."),
    ("Know nothing? Ask in one line who they are and what they sell. Little? Write it, then ask for the one thing that helps most.",
     "Nothing to write from? Ask once, in one line: who they are, what they sell, its price and their website. Little? Write it, then ask for the one "
     "thing that helps most: prices, results, how they work, their story or their talks."),
    ("When they ask what is new, or on a schedule:", "When they ask to bring it up to date:"),
    ("2. Gather again, and keep only news:", "2. Ask what has changed, look at their website if you can open it, and keep only news:"),
    ("Ask “Send it?”, always on a schedule. No news?", "Ask “Send it?” No news?"),
    ("\n**Offer it once,** after their first AI BIO is sent: “Want me to check every month for what’s new?” On yes, schedule “/aibio update: show me "
     "what is new and public about me, and ask before sending.” This app can’t? “Type /aibio update any time.”\n", ""),
    ("Say what you know about them, and from where: this chat, memory or one web search. Compare",
     "Search the web once for them, and say what it shows and where. Can’t search? Say so, and use this chat. Compare"),
    ("with its `review_url`, and after a first AI BIO, the monthly offer. Refused?", "with its `review_url`. Refused?"),
    (" The first time `get_change_status` says it is live, offer Invite once.", ""),
    ("**3. Your tool proposes documents for their AI Brain** (an Ownbox): follow `pages.md`, if it is here. Propose each page as its own document. "
     "Answer: “It’s waiting on your Approvals.”\n\n", ""),
)
# What the edition may not say, whatever SKILL.md becomes.
NEVER = ("memor", "remember", "past chat", "chat history", "schedule", "attach", "every month", "pages.md", "Ownbox", "github", "AI Brain")

README = """# AI BIO

AI BIO writes and updates your profile at [aibio.site](https://aibio.site): a short bio and pages that answer what your customers ask. AI assistants such as Claude and ChatGPT can read, search and cite those pages. You approve every change, and only you publish.

It works from what you say in the chat and from your own website. You can write a first draft without an AI BIO account.

## Try it

```text
/aibio I coach first-time managers online. My program is 12 weeks with one private call a week, and costs $2,400.
```

```text
/aibio my price is now $185. It was $175.
```

```text
/aibio pages
```

## Commands

| Type | What happens |
| --- | --- |
| `/aibio` | Drafts your headline, bio, links and up to five pages from what you share. |
| `/aibio` and a change | Prepares just that change. |
| `/aibio update` | Asks what has changed and shows only what your profile doesn’t say yet. |
| `/aibio pages` | Suggests pages for questions your customers ask, then writes the ones you pick. |
| `/aibio check` | Compares what a web search shows about you with your profile. |
| `/aibio testimonials` | Drafts a message asking someone you’ve worked with to vouch for you. |
| `/aibio faq` | Turns customer messages you paste into an FAQ. |
| `/aibio spread` | Drafts matching text for your other profiles. |
| `/aibio invite` | Drafts an invitation for a friend. |
| `/aibio send` | Prepares the update. |
| `/aibio help` | Lists these commands. |

## How an update reaches your profile

The skill gives you one block to paste at [aibio.site/account#import](https://aibio.site/account#import). You see the old words beside the new, then you publish. If you connected AI BIO to Claude, it sends the change to your private draft instead and gives you a link to review it. The skill never publishes, posts or contacts anyone.

## Your information

The skill is a set of instructions. It collects nothing and sends nothing by itself. What you paste or send to AI BIO is covered by its [privacy policy](https://aibio.site/privacy).

## If something goes wrong

- **The skill didn’t start:** type `/aibio help`. Claude may show the command as `/aibio:aibio`.
- **The update wasn’t accepted:** copy the whole block again and check that it holds your own name at aibio.site.
- **The draft is thin:** paste your website’s text, your prices or an existing bio, and ask again.

Help and security reports: [aibio.site/support](https://aibio.site/support) or info@aibio.site.

Released under the MIT License. AI BIO is an independent product and isn’t made by Anthropic. No one can promise what an AI assistant will find, cite or recommend.
"""
