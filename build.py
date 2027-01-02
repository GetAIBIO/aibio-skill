#!/usr/bin/env python3
"""Builds AI BIO's other form from the skill, and checks both.

    python3 build.py [OUT]

AI-Bio-instructions.md   the skill as one Markdown file, for ChatGPT, Gemini, Perplexity and any AI app without skills:
                         one opening line, then SKILL.md without its front matter. Pasted into a chat, or kept as a
                         project's, a Space's or a skill's instructions.
packages/claude-directory/ the same skill as a plugin for Anthropic's directory, with the few edits their rules need (claude_directory.py).
OUT/ai-bio.zip           the skill folder, for Claude's Customize, Skills, Upload (a release asset, never committed).

There is one text, so the two can't disagree. It stays under 10,000 characters: smaller AI models lost track of the 23,000 it
once was. Run this after any change to the skill, and commit AI-Bio-instructions.md and packages/. No dependencies.
"""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

import claude_directory

HERE = Path(__file__).resolve().parent
SKILL = HERE / "skills" / "aibio"
FORM = HERE / "AI-Bio-instructions.md"
LISTED = HERE / "packages" / "claude-directory"
ACTIVATE = "Follow these AI BIO instructions now. If I asked for nothing else, write my AI BIO.\n\n"
MOST = 10000             # characters
DESCRIPTION_MOST = 1024  # characters: the Agent Skills specification
FIELDS = {"name", "description"}  # the only front matter Claude's Skills upload takes from us
# What the skill must say: each is a way in, or the person's part in it.
MUST = ("propose_change", "get_my_ai_bio", "enabled_ops", "source_rev", "https://aibio.site/account#import",
        "ai_bio_change", "at most 300 characters", "Only they publish", "`limits`", "Never bring up AI BIO’s plans", "4,000 characters", "Asked about this skill")
# What no file here may tell anyone: updates don't go by email (Brian, 12-20), and the AI never saves or publishes.
# pages.md keeps the older "AI Bio" for now: release 1.4.5 can read it from this address, so it stays letter for letter as it was.
NEVER = ("publish@", "save_draft", "mcp.aibio.site", "AI Bio", "raw.githubusercontent.com/getaibio/aibio-skill/main",
         "bmacbuilds/aibio-skill")  # its home until 1.5.3; GitHub forwards the old address


def parts() -> tuple[dict[str, str], str]:
    head = (SKILL / "SKILL.md").read_text().split("---\n", 2)
    if len(head) != 3 or head[0]:
        raise SystemExit("SKILL.md must open with its front matter")
    return dict(re.findall(r"^([a-z-]+): (.+)$", head[1], re.M)), head[2].strip() + "\n"


def check(front: dict[str, str], form: str) -> list[str]:
    bad = []
    if set(front) != FIELDS:
        bad.append(f"front matter must hold {sorted(FIELDS)}, not {sorted(front)}")
    if front.get("name") != SKILL.name:
        bad.append(f"the skill's name must be its folder's, {SKILL.name}")
    if len(front.get("description", "")) > DESCRIPTION_MOST or re.search(r"[<>]", front.get("description", "")):
        bad.append(f"the description holds at most {DESCRIPTION_MOST} characters, and no angle brackets")
    # Unquoted YAML: ": " or " #" in a value stops a strict reader, and the skill then doesn't load. 1.5.5 went out like that.
    bad += [f"the front matter's {k} must not hold {x!r}" for k, v in front.items() for x in (": ", " #") if x in v]
    if len(form) > MOST:
        bad.append(f"{FORM.name} is {len(form)} characters, over the {MOST} it may be")
    bad += [f"the skill must say {m!r}" for m in MUST if m not in form]
    # An AI app sent to this repository's address reads the README first: its link must open this version's instructions.
    version = json.loads((HERE / ".claude-plugin" / "plugin.json").read_text())["version"]
    links = re.findall(r"aibio-skill/([^/\s]+)/AI-Bio-instructions\.md", (HERE / "README.md").read_text())
    if links != [f"v{version}"]:
        bad.append(f"README.md must link v{version}/AI-Bio-instructions.md once, not {links}")
    if f"AI BIO skill {version}”" not in form:
        bad.append(f"/aibio help must name this version, {version}")
    if sorted(f.name for f in SKILL.iterdir()) != ["SKILL.md", "pages.md"]:
        bad.append("the skill is SKILL.md and pages.md, and nothing else")
    for f in (*sorted(SKILL.iterdir()), HERE / "README.md", HERE / "MORE.md", HERE / "SECURITY.md"):
        bad += [f"{f.relative_to(HERE)} must not say {n!r}" for n in NEVER if n in f.read_text() and (n, f.name) != ("AI Bio", "pages.md")]
    return bad


def listed() -> dict[str, str]:
    """The files of the directory's edition, or why SKILL.md no longer fits it."""
    text = (SKILL / "SKILL.md").read_text()
    for now, new in claude_directory.EDITS:
        if text.count(now) != 1:
            raise SystemExit(f"claude_directory.py: these words are in SKILL.md {text.count(now)} times, not once: {now.strip()[:80]!r}")
        text = text.replace(now, new)
    if said := [n for n in claude_directory.NEVER if n.lower() in text.lower()]:
        raise SystemExit(f"claude_directory.py: the directory's edition must not say {said}")
    plugin = json.loads((HERE / ".claude-plugin" / "plugin.json").read_text())
    # The directory's look-alike check refuses "aibio", and "AI BIO" alone as author or display name, as too close to a connector named
    # "allo" (2027-01-02). The skill is still aibio. Never change "name" once the listing is live.
    plugin["name"], plugin["author"]["name"] = "getaibio", "AI BIO (aibio.site)"
    plugin["displayName"] = "AI BIO Profile"
    plugin["description"] = ("Writes and updates your AI BIO, a profile at aibio.site with pages that answer what your customers ask and that AI apps can read, "
                             "search and cite. Works from what you say and your own website. You approve every change.")
    return {"skills/aibio/SKILL.md": text, ".claude-plugin/plugin.json": json.dumps(plugin, indent=2, ensure_ascii=False) + "\n",
            "README.md": claude_directory.README, "LICENSE": (HERE / "LICENSE").read_text()}


def write_listed() -> None:
    for name, text in listed().items():
        (LISTED / name).parent.mkdir(parents=True, exist_ok=True)
        (LISTED / name).write_text(text)
    shutil.copyfile(HERE / ".claude-plugin" / "icon.png", LISTED / ".claude-plugin" / "icon.png")


def zip_to(out: Path) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    path = out / "ai-bio.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as z:
        for f in sorted(SKILL.iterdir()):
            # Stored, with one fixed time and mode, so the same source always makes the same ZIP and anyone can check its SHA-256.
            entry = zipfile.ZipInfo(f"{SKILL.name}/{f.name}", (2026, 1, 1, 0, 0, 0))
            entry.create_system, entry.external_attr = 3, 0o644 << 16
            z.writestr(entry, f.read_bytes())
    return path


if __name__ == "__main__":
    front, body = parts()
    form = ACTIVATE + body
    if bad := check(front, form):
        raise SystemExit("\n".join(bad))
    FORM.write_text(form)
    write_listed()
    print(f"wrote {FORM.name}, {len(form)} of {MOST} characters")
    if len(sys.argv) > 1:
        print("wrote", zip_to(Path(sys.argv[1])))
