# Security and privacy

**Report a problem privately.** Write to info@aibio.site with “Security” in the subject. Say what you found and how to see it. Please don’t open a public issue for it, and never send anyone’s password or private details. The same address is on [aibio.site/support](https://aibio.site/support).

**Everything else** can be a [public issue](https://github.com/getaibio/aibio-skill/issues). Use made-up people and businesses in your example.

## What is in the download

`ai-bio.zip` holds two Markdown files, `aibio/SKILL.md` and `aibio/pages.md`, and no program. Each [release](https://github.com/getaibio/aibio-skill/releases) carries `SHA256SUMS.txt`, so you can check that your copy is the published one. `python3 build.py dist` makes the same ZIP from the source.

The instructions grant an assistant no new access. They tell it how to use what your app already allows, so your app’s own settings for memory, past chats, files and connections decide what it can reach.

## Which versions are supported

The latest release. A copy you pasted into a project, a Space or a chat doesn’t update itself: replace it when you update.
