# Set up the AI BIO skill

You can write a first draft before registering anywhere. See the [quick start and example](./README.md). Use only one copy of the instructions in a chat. If you saved an older copy, replace it when you update.

## Choose a way to load the skill

| Where you work | How to start | What to check |
| --- | --- | --- |
| ChatGPT, Claude, Gemini, Perplexity or another assistant that accepts long messages | Open the [instruction file](./AI-Bio-instructions.md). Paste its contents with your request. If the app can read repository links, you can also try the README prompt. | Ask for `/aibio help`. A summary of the repository means the skill has not started. Use a fresh chat and the full file. If the app cuts off the text, try a supported file upload or the website prompt. |
| Claude on the web, desktop or phone | In Customize, Plugins, choose Add marketplace and enter `getaibio/aibio-skill`. Turn on Sync automatically, then add **AI BIO**. | Sync automatically brings each new version. The skill and an AI BIO connection are separate. |
| An assistant that accepts an uploaded skill | Get the matching `ai-bio.zip` from [releases](https://github.com/getaibio/aibio-skill/releases) and follow the host’s skill upload process. | Check that AI BIO is enabled. A ZIP installs instructions. An account connection is separate. |
| Claude Code with marketplace support | Run the two commands below, then check the list of installed skills. | Use the name the host displays. A plugin can namespace its skills, for example `/aibio:aibio`. |
| The separate website prompt | Start at [Build my AI BIO](https://aibio.site/import). Copy the prompt into your chat. | Bring the entire formatted answer back to that page. Inspect the preview and keep review notes out of public content. |

```text
/plugin marketplace add getaibio/aibio-skill
/plugin install aibio@aibio-skill
```

To keep the skill in ChatGPT, paste the full text into the instructions of a new project. In Perplexity, use the instructions of a new Space.

**Which copies update themselves?** A Claude marketplace copy with Sync automatically does. Text you pasted into a project, a Space or a chat, and a ZIP you uploaded, stay as they are until you replace them. `/aibio help` tells you the version you have. If a feature is missing, check the active app, plan, workspace policy and enabled tools.

## Where a change goes

**Use the writing anywhere.** Stop at the draft if you only need the text. Read it for accuracy and remove anything you want to keep private.

**Manual AI BIO update.** Claim your own address or sign in first. Then ask the loaded skill to “Send it.” Paste the single JSON block into [Import update](https://aibio.site/account#import). Check your address and every change. Anything the update doesn’t name stays as it is. If the import fails, keep the original block, check the destination and review any conflicting text. Never paste an update into the public bio field.

**Connected AI BIO.** Follow [AI BIO support](https://aibio.site/support) for available connections. Authorize the correct account. When a supported connection accepts a proposal, use its review link. It shows you the change before it sends, unless you already said “send”. If the result is unclear, check your draft before retrying. An accepted proposal still requires you to publish.

**Ownbox.** When you explicitly choose an Ownbox with the required document tools and the packaged page guide, review document proposals in Approvals. If it is unavailable, keep the text in chat.

## Troubleshooting

- A page is full or your account is at its limit. Keep the extra material in the draft or choose a related page to extend. Review the result before replacing anything.
- Two places mention the same price. Specify the offer and the lines to change. Check every affected page.
- You want to know what an unfamiliar customer will see. Compare the public page in a signed-out browser with a fresh, unpersonalized search. Record the sources and date. Your own chat can remember details a customer’s assistant cannot.
- An assistant says a change is live. Check the public address and the review status. Drafts and invitations do not publish themselves.
