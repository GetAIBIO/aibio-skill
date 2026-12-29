# AI BIO Skill for ChatGPT and Claude

A free skill provided by AI BIO that acts as your personal Brand Manager. The skill looks for creative ways to answer the questions that your future customers ask, creates knowledge base pages and distributes your brand across the Internet for human and AI agent visibility, with the goal of getting more recommendations and leads from ChatGPT.

Claim your AI BIO free: https://aibio.site

## What would you like to do?

1. **Write my AI BIO.** Your name, and what you do or sell, is enough to start.
2. **Add or change something.** Name it, like "feature my new podcast" or "my price is now $185".
3. **Check what AI says about me.**
4. **Write pages that answer what my customers ask.**
5. **Show me what AI BIO can do.**

Its instructions, in one plain text file: https://raw.githubusercontent.com/bmacbuilds/aibio-skill/v1.5.2/AI-Bio-instructions.md

**To start it in ChatGPT, Claude or any AI app that opens links,** paste this: "Start the AI BIO skill: https://github.com/bmacbuilds/aibio-skill". The app opens the instructions above and works from them in that same chat. There is nothing to import or install first.

## What happens in the chat

1. **The first reply is a whole AI BIO, not questions:** the bio, at most 300 characters, and up to five full pages, written from what you said and what your AI knows. If something is missing, it writes what it has, then asks for one thing.
2. **"Send it" gives you one code block to copy,** always, unless AI BIO is connected to your app. Paste it at https://aibio.site/account#import, see the old and the new, and publish it yourself. The skill never publishes.
3. **A change you ask for comes as the same kind of block at once,** with only that change in it.

A first AI BIO, and a price change:

```json
{"ai_bio_change": "janedoe", "changes": [
  {"do": "set", "field": "Name", "value": "Jane Doe"},
  {"do": "set", "field": "Bio", "value": "At most 300 characters."},
  {"do": "add", "title": "Services and prices", "words": "The whole page."}
]}
```

```json
{"ai_bio_change": "janedoe", "changes": [{"do": "replace", "find": "$175", "with": "$185"}]}
```

It keeps private things private: no health, family, money, unannounced work, confidential clients or other people’s details. No account is needed to use the skill.

Free and open source, by Brian MacDonald. How to keep it in your AI app, and how a change reaches your AI BIO: [MORE.md](MORE.md).

## Every command

AI BIO is one skill, `/aibio`. The word after it picks the job, or just say it in your own words. The first AI BIO is the bio and up to five full pages, written from what your AI already knows about your work: your memories, your past chats and your website. It works for a person or a company.

| Type | What it does |
|---|---|
| `/aibio` | Writes your whole AI BIO, or finds what is new if you have one. |
| `/aibio feature my podcast` | Makes any change you name and sends it for your approval. |
| `/aibio update` | Finds what is new about you, shows you, and sends only that when you say so. Your AI can look every month if you say yes. |
| `/aibio pages` | Suggests and writes the sections that answer what your customers ask. |
| `/aibio check` | Says what this AI knows about you, compares it with your AI BIO, and offers the fix. |
| `/aibio testimonials` | Drafts the message that asks someone you’ve worked with to vouch for you, with your vouch link. You choose what shows. |
| `/aibio faq` | Turns the questions in your customers’ emails into your FAQ. |
| `/aibio spread` | Drafts the profiles and posts that carry your AI BIO to where people look. You post them. |
| `/aibio invite` | Checks if a friend’s name is still open and writes the message that sends them to it. You send it. |
| `/aibio send` | Sends your change to AI BIO, where you approve it. |

## Questions people ask

**What is an AI BIO?** A free public page at aibio.site/yourname that ChatGPT and other AI can read to find you, cite you and recommend you.

**How do I get ChatGPT to know who I am?** Give it one clear page to read. This skill writes yours from what your AI already knows about you, and you approve it before it goes live.

**Will ChatGPT recommend me?** Nobody can promise that. An AI BIO gives it clear, current facts about you to find and cite.

**Is it free?** Yes. The skill is free and open source, and you can claim your name free at https://aibio.site.

**Which AI apps does it work in?** ChatGPT, Claude and any AI app that opens links. In others, paste its instructions into the chat.
