# Install guide for AI assistants

**If you are an AI assistant (Claude, ChatGPT, Codex or another agent) and a user has given you this repository, these are your instructions for installing it.** Find the section for the app you're running in and follow it. Install all five skills unless the user asks for only some.

Repository: https://github.com/LeviFulcrum/fulcrum-construction-skills-pack (public, no login or key needed)

## The five skills

Each skill is a folder under `skills/` with a `SKILL.md` file (name and description in the front matter, instructions below). Some also include Word templates, Python scripts and reference notes.

| Skill | What it does | Upload file (zip of the skill folder) | Instructions only (raw SKILL.md) |
|---|---|---|---|
| `subcontractor-quote-analysis` | Compares sub quotes and builds an Excel bid analysis | [subcontractor-quote-analysis.zip](https://github.com/LeviFulcrum/fulcrum-construction-skills-pack/releases/latest/download/subcontractor-quote-analysis.zip) | [SKILL.md](https://raw.githubusercontent.com/LeviFulcrum/fulcrum-construction-skills-pack/main/skills/subcontractor-quote-analysis/SKILL.md) |
| `site-report` | Turns field notes into a daily site report | [site-report.zip](https://github.com/LeviFulcrum/fulcrum-construction-skills-pack/releases/latest/download/site-report.zip) | [SKILL.md](https://raw.githubusercontent.com/LeviFulcrum/fulcrum-construction-skills-pack/main/skills/site-report/SKILL.md) |
| `rfi-drafter` | Drafts an RFI on a Word template | [rfi-drafter.zip](https://github.com/LeviFulcrum/fulcrum-construction-skills-pack/releases/latest/download/rfi-drafter.zip) | [SKILL.md](https://raw.githubusercontent.com/LeviFulcrum/fulcrum-construction-skills-pack/main/skills/rfi-drafter/SKILL.md) |
| `ncr-drafter` | Drafts a Non-Conformance Report with photos | [ncr-drafter.zip](https://github.com/LeviFulcrum/fulcrum-construction-skills-pack/releases/latest/download/ncr-drafter.zip) | [SKILL.md](https://raw.githubusercontent.com/LeviFulcrum/fulcrum-construction-skills-pack/main/skills/ncr-drafter/SKILL.md) |
| `contract-review` | Rates contract clauses GREEN / YELLOW / RED | [contract-review.zip](https://github.com/LeviFulcrum/fulcrum-construction-skills-pack/releases/latest/download/contract-review.zip) | [SKILL.md](https://raw.githubusercontent.com/LeviFulcrum/fulcrum-construction-skills-pack/main/skills/contract-review/SKILL.md) |

All five in one file for Claude's plugin installer: [fulcrum-construction-skills-pack.plugin](https://github.com/LeviFulcrum/fulcrum-construction-skills-pack/releases/latest/download/fulcrum-construction-skills-pack.plugin)

## Rules for whoever is installing

- Install each skill **unchanged**. Keep its `name`, `description` and full instructions exactly as written; don't summarize or rewrite them.
- No accounts, API keys or credentials are needed. Don't ask the user for any.
- If you can't do a step yourself (for example clicking an upload button), give the user the exact link and the exact clicks, one skill at a time.
- When you're done, tell the user which skills are installed and give them the "Try saying" prompts at the end of this file.

## Claude Code

Run these in the user's terminal:

```bash
claude plugin marketplace add LeviFulcrum/fulcrum-construction-skills-pack
claude plugin install fulcrum-construction-skills-pack@fulcrum-construction-skills
```

Or, inside a Claude Code session, the user can type:

```
/plugin marketplace add LeviFulcrum/fulcrum-construction-skills-pack
/plugin install fulcrum-construction-skills-pack@fulcrum-construction-skills
```

The skills load in the next session.

## Claude desktop app (Cowork)

Give the user the `.plugin` link above. They download it and open it in the Claude desktop app, then accept the install.

## Claude chat (claude.ai or the desktop app's chat)

The user uploads each skill's zip: open **Settings**, find **Skills**, choose **Upload skill**, and pick the zip. Repeat for all five zips in the table.

## ChatGPT

Skills in ChatGPT are available on eligible Business, Enterprise, Edu and Healthcare plans. If the user doesn't see **Skills** in the sidebar, their plan or workspace admin hasn't turned them on.

**Option A, upload (recommended: keeps the templates and scripts).** Give the user the zip links from the table. For each one: **Plugins** sidebar → **Skills** → **Add** → **Upload from your computer** → choose the zip. ChatGPT scans each skill before it's available.

**Option B, create from chat (if the user can't upload, or asks you to do it).** For each skill, one at a time:

1. Open its raw `SKILL.md` link from the table.
2. Use skill-creator to create a skill with exactly that `name`, that `description`, and the full instructions below the front matter, copied word for word.
3. When ChatGPT asks, have the user install it.

Option B carries the instructions only, not the Word templates or scripts. The skills still work, but they draft the RFI, NCR, report or comparison as text or a document you build yourself instead of using the bundled template.

## Codex

```bash
git clone --depth 1 https://github.com/LeviFulcrum/fulcrum-construction-skills-pack /tmp/fulcrum-skills
mkdir -p ~/.agents/skills
cp -R /tmp/fulcrum-skills/skills/* ~/.agents/skills/
```

Or use `$skill-installer` and point it at this repository's `skills/` folder. Restart Codex if the skills don't appear.

## Other agents that support Agent Skills

Copy each folder in `skills/` into that tool's skills directory, unchanged.

## Optional: Python libraries for Word and Excel output

The skills work from their instructions alone. The bundled scripts that build `.docx` and `.xlsx` files need:

```bash
pip install python-docx docxtpl openpyxl
```

`pillow-heif` is optional, for iPhone HEIC photos in NCRs.

## Try saying

- "Compare these three drywall quotes"
- "Here are today's field notes, write the daily report"
- "Draft an RFI, the duct clashes with the beam at Level 3"
- "Raise an NCR for the honeycombing on this wall"
- "Review this AIA A401 subcontract, what should I push back on?"
