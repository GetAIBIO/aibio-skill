# AI BIO Skill for ChatGPT and Claude

**What would a customer ask ChatGPT before they hire you?** The AI BIO skill is a free AI visibility tool for people and small companies. It suggests the questions your customers ask AI assistants, writes a page that answers each one from facts about your work, checks what AI says about you, and keeps your information current. [AI BIO](https://aibio.site/) publishes those pages in forms AI assistants can search, read and cite, so a customer’s question can lead to you.

It does a different job from a link in bio or a website builder. A link page sends people somewhere else. AI BIO gives an AI assistant the answer itself, on a page of its own, with a source to cite and a way to reach you.

**Free and open source.** Draft in the AI assistant you already use, without an AI BIO account or installation. You review every draft, and only you publish.

| Good to know | |
| --- | --- |
| **Version** | 1.5.6. See [what changed](./RELEASE-NOTES.md) and [every release](https://github.com/getaibio/aibio-skill/releases). |
| **Made by** | [AI BIO](https://aibio.site/) and its founder, [Brian MacDonald](https://aibio.site/brianmacdonald) |
| **In the download** | Two text files and no program: [SKILL.md](./skills/aibio/SKILL.md) and [pages.md](./skills/aibio/pages.md) |
| **What it uses** | What you share, plus the past chats, memory and files your app already lets it use. [Say “use only this”](#what-it-reads-and-what-it-sends) and it opens nothing else. |
| **How it was tested** | [Dated results, with what went wrong](./TESTS.md) |
| **Privacy, help, security** | [Privacy policy](https://aibio.site/privacy) · [Support](https://aibio.site/support) · [Report a security problem](./SECURITY.md) |

## 🚀 Try it in a chat

Paste this message into a chat that can open links. If the chat is new, add a few sentences about your work.

```text
Start the AI BIO skill from https://github.com/getaibio/aibio-skill
Read the linked instructions. Use /aibio to draft my bio and pages from the professional facts I’ve shared. Show me the draft here.
```

**Want to try it with nothing but a few public facts?** Paste this instead.

```text
Read https://github.com/getaibio/aibio-skill and the instructions linked there. If you can’t read both, tell me.
Use only the public facts below to draft one answer to a question a customer would ask before hiring me.
Show it here and flag anything I should confirm. Don’t use past chats, connect an account, install or send anything.

My public facts: [two or three sentences about your work]
```

**Only checking it out?** Ask “Is this skill safe, and should I use it?” It answers that and starts nothing.

The instructions, in one plain text file: https://raw.githubusercontent.com/getaibio/aibio-skill/v1.5.6/AI-Bio-instructions.md

If the assistant summarizes this page or can’t read the link, open that file yourself. Copy all of it into the chat and add a few facts about your work in the same message.

Once the skill is loaded, type `/aibio` or ask in your own words. The instructions teach your assistant what the shortcut means in that chat. To keep it installed, use one of these. For other apps and connected accounts, see [setup and publishing](./MORE.md).

```text
Claude Code:       /plugin install aibio --marketplace getaibio/aibio-skill
Other AI agents:   npx skills add getaibio/aibio-skill
```

## 🧠 How it helps you get found by AI

A customer rarely asks an assistant for your name. They ask a question, such as “What does a leadership coach do in the first session?” The assistant looks for a page that answers it. The skill writes that page and AI BIO makes it easy to find, read and credit.

| What happens | How it works |
| --- | --- |
| **Your knowledge becomes answers** | The skill gathers what your assistant can already see: this chat, and past chats, memory, files and your website where your app allows it. It turns those facts into pages about what customers ask before they buy, such as prices, process, results and fit. |
| **Every answer can stand alone** | Each page covers one question. Its first sentence gives the answer and names you, so it still makes sense when an assistant quotes only that line. |
| **Every page has its own address** | An assistant can cite the exact answer. [See a live example](https://aibio.site/brianmacdonald/how-to-get-recommended-by-chatgpt). |
| **Machines get their own versions** | AI BIO publishes each profile as a web page with schema.org data, as [Markdown](https://aibio.site/brianmacdonald.md), as [JSON](https://aibio.site/brianmacdonald/profile.json) and with its own [llms.txt](https://aibio.site/brianmacdonald/llms.txt). |
| **An assistant can search your profile** | It sends a question to your profile’s search address and gets back the best matching pages with links. An [OpenAPI file](https://aibio.site/openapi.json) describes how. |
| **Search engines hear about changes** | When you publish, AI BIO notifies Bing and other search engines that support IndexNow. |
| **Trust you can check** | A profile is verified when your own website links to it. People you’ve worked with can vouch for you, and you choose what shows. |
| **It stays true** | `/aibio check` compares what your assistant knows with what is published. `/aibio update` finds what is new. With the optional AI BIO connection (MCP), your assistant reads your profile and proposes the change. You see the old and the new, then publish. |

On paid AI BIO plans, a Business Agent also writes answers to customers’ questions from your published pages and shows the source.

## 💬 What you get

A headline, a bio of up to 300 characters, a main button, your links and up to five pages, depending on the facts you provide. A list of links counts as one of the five. If your assistant knows very little, start with a few sentences. If it knows nothing useful yet, it will ask for one piece of context.

### Try this fictional example

```text
/aibio I’m Maya Brooks. I coach first-time managers online. My program runs for 12 weeks with one private call a week. In the first session we rehearse a difficult conversation and write its opening two sentences. I offer a free 15-minute fit call. Draft a bio and one page about that first session.
```

### What comes back, in short

> **Maya Brooks · Online coaching for first-time managers**
>
> I’m Maya Brooks. I coach first-time managers online, in a 12-week program with one private call a week.
>
> **Will I actually practice the conversation in my first session?**
>
> Yes. In your first private session with Maya Brooks, you rehearse a difficult conversation and write its opening two sentences.
>
> The program runs online for 12 weeks, with one private call each week. Maya also offers a free 15-minute fit call.
>
> **For your review, not for the page.** Everything came from this chat. You gave no booking link, so there is no button yet. What is its address?

The page is short because the facts are few. The skill leaves out what it doesn’t know and doesn’t pad.

Now try a change in the same chat. “The fit call is now 20 minutes.” Check three things yourself: that one number changed, the 12 weeks stayed, and the missing booking link is still a question and not a guess.

## 🧰 Commands

| Type | What happens |
| --- | --- |
| `/aibio` | Draft your first profile or review an existing one for updates. |
| `/aibio feature my podcast` | Prepare the specific edit you ask for. |
| `/aibio update` | Find supported changes since your last public version. Review them before sending. |
| `/aibio pages` | Suggest pages for questions customers ask AI that your profile doesn’t answer yet, then write the ones you pick. |
| `/aibio check` | See what your AI knows about you and where it learned it. Compare that with your published profile and get the correction. |
| `/aibio testimonials` | Draft a short message asking someone you’ve worked with to vouch for you, with your vouch link. You send it. |
| `/aibio faq` | Turn questions you share into an FAQ. Flag anything that still needs your answer. |
| `/aibio spread` | Draft matching social profiles and posts. You choose where to post them. |
| `/aibio invite` | Check a name when possible and draft an invitation for you to send. |
| `/aibio send` | Prepare a copyable update or submit a private proposal through a supported connection. |
| `/aibio help` | Show the commands in your chat. |

## 🌐 Publish it on AI BIO

The draft is yours to use anywhere. To give AI assistants a source they can find, [claim your name on AI BIO](https://aibio.site/) and publish it there. You can keep your existing website.

| Starting point | What to do next |
| --- | --- |
| You only want the writing | Copy the draft wherever you need it. You’re done. |
| You used this skill in an ordinary chat | Claim your address or sign in. Confirm the address, say “Send it” and copy the single JSON block into [Import update](https://aibio.site/account#import). |
| You connected AI BIO to your assistant | Open the review link returned after a successful proposal. |
| You used the separate prompt on the AI BIO website | Paste its whole formatted reply into [Build my AI BIO](https://aibio.site/import), including any review notes. Check which parts will be public. |

Check the destination and every change. **Only you publish.** The skill never publishes your draft, sends invitations or posts to social media.

## 🔒 What it reads and what it sends

**It reads what your app already lets it read.** The skill gives your assistant no new access. By default it uses this chat, past chats, memory, files you attached and your website, because a draft made from all of them misses less. Your app’s own settings decide which of those it can reach. After a first draft, a short private note tells you where the facts came from.

**Say “use only this”** and it opens nothing else: no memory, past chats, files, website or account.

**It sends nothing by itself.** In an ordinary chat, you copy the change and paste it at AI BIO. If you connected AI BIO, it shows you the change and says where it is going before it sends, unless you already said “send”. The change goes to your private draft. It never claims a name you haven’t said yes to, and it can’t publish.

**There are two editions, made from one text.**

| | This one | [Claude directory edition](./packages/claude-directory) |
| --- | --- | --- |
| **For** | ChatGPT, Claude and any other AI app | Anthropic’s plugin directory |
| **Works from** | This chat, past chats, memory, files and your website | This chat and your website |
| **Monthly check for news** | Offered once, only if you want it | No |
| **Asks before it sends, and never publishes** | Yes | Yes |

`/aibio help` tells you the version and edition you have.

## 🔎 Common questions

**Is AI BIO a link in bio or a website builder?** It can hold your links and be your website. Its main job is different. It organizes what you know into answers that people and AI assistants can search, read and cite, and it keeps those answers current through changes you approve.

**How can this bring me leads from ChatGPT?** When a customer asks a question your page answers, an assistant that searches the web can find that page, cite it and point the customer to you. From there the customer can reach your profile and the booking or contact link you chose.

**What’s the difference between the skill and the website?** The skill is a set of instructions that helps your assistant write and update your content. The AI BIO website publishes those pages at your own address, in the forms described above.

**Can I use a company instead of my personal name?** Yes. Say which company the draft is for. Keep its offers and results separate from the founder’s.

**Which AI apps can I use?** Try the chat instructions in ChatGPT, Claude or another assistant that accepts long text. Link reading, memory, tools and installed commands vary by app and account. If a link fails, paste the instructions.

**What can the assistant see?** It can work with what you share and what your app makes available. For a narrower draft, say “Use only this.” Remove confidential details from examples and check names, prices, links and permissions before sharing.

**Will ChatGPT recommend me?** No one can guarantee that. Each AI app decides what it finds, cites and recommends. AI BIO gives it clear, current pages to work from. The check command tells you what your own assistant knows. Other people may get different answers.

**Is it free?** Yes. The skill is free and open source, and you can [claim your name](https://aibio.site/) on AI BIO for free.

## 🛠️ For builders

The [skill source](./skills/aibio/SKILL.md) drives both the installable package and the paste-in file. After editing the source, run the build from the repository root with Python 3.10 or later.

```sh
python3 build.py dist
```

Commit the regenerated instructions with the source. Keep the generated ZIP out of Git. See [release notes](./RELEASE-NOTES.md) and [downloads](https://github.com/getaibio/aibio-skill/releases).

Every push and pull request is checked, and each release carries `SHA256SUMS.txt`, so you can confirm your copy.

Found a problem? [Open an issue](https://github.com/getaibio/aibio-skill/issues) with the app, version, a fictional input and the result you expected. Please leave customer data out of reports, and send anything about security [privately](./SECURITY.md). Pull requests are welcome.

See the other [free AI skills from AI BIO](https://aibio.site/skills).

This is the official skill of [AI BIO](https://aibio.site/), made and maintained by AI BIO and its founder, [Brian MacDonald](https://aibio.site/brianmacdonald). Released under the [MIT License](./LICENSE).
