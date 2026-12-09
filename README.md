# Fulcrum Construction Skills Pack

Five skills from **Fulcrum Construction OS**, packaged on their own for US general contractors. Each one loads automatically when you describe the task, or you can call it by name.

| # | Skill | What it does | Try saying |
|---|---|---|---|
| 1 | `subcontractor-quote-analysis` | Normalizes sub quotes side by side, flags scope gaps and exclusions, and builds an Excel bid comparison with an exclusion-adjusted total. | "Compare these three drywall quotes" |
| 2 | `site-report` | Turns rough field notes, voice transcripts or a group-chat dump into a clean daily report, and flags possible change orders and safety incidents. | "Here are today's field notes, write the daily report" |
| 3 | `rfi-drafter` | Interviews you about the issue, then writes a short, referenced RFI on a Word template. | "Draft an RFI, the duct clashes with the beam at Level 3" |
| 4 | `ncr-drafter` | Walks through eight questions (with 5 Whys), reads your photos, and outputs a formal Non-Conformance Report in Word. | "Raise an NCR for the honeycombing on this wall" |
| 5 | `contract-review` | Reviews AIA, ConsensusDocs, EJCDC, DBIA and other forms, rates each clause GREEN / YELLOW / RED, and lists what to push back on. It does not give legal advice. | "Review this AIA A401 subcontract, what should I push back on?" |

## Install

### Claude Code

This repo is private, so you need read access to it (see **Sharing** below) and a GitHub login on your machine (`gh auth login`).

```
/plugin marketplace add LeviFulcrum/fulcrum-construction-skills-pack
/plugin install fulcrum-construction-skills-pack@fulcrum-construction-skills
```

### Claude desktop (Cowork) or claude.ai

Download `fulcrum-construction-skills-pack.plugin` from the latest release on this repo and open or upload it in the desktop app. Or upload any single skill folder from `skills/` as a skill.

## Requirements for the document outputs

The skills work from their instructions alone. The bundled scripts that build Word and Excel files need Python 3 with:

```
pip install python-docx docxtpl openpyxl
```

`pillow-heif` is optional, for iPhone HEIC photos in NCRs.

## Sharing

This repository is **private**. Nothing here is public, and only people you add can see or install it.

- **Give someone access:** Settings → Collaborators → Add people, with the **Read** role. They can install and update the pack but can't change it.
- **Take access away:** remove them from the same page. Their installed copy stops updating.
- **One-off share:** send the release `.plugin` file directly instead of repo access.

No skill in this pack contains API keys, credentials or client data, and the scripts only read and write local files.

## What's changed from the Construction OS originals

- `ncr-drafter`: looked for a file named `CLUSDE.md`; it now looks for `CLAUDE.md`. The skill file also ended mid-heading, so it now finishes with the step that builds the Word NCR and documents the JSON fields the script expects.
- `ncr-drafter` script: the document footer now reads "Fulcrum NCR Drafter".
- `rfi-drafter`: a previous author's name was removed from the Word template's file properties.

Everything else is copied unchanged from Fulcrum Construction OS v1.0.0.

## Origin

Fulcrum Construction OS is built on the open-source ConstructionOS Cowork Skills set, converted by Fulcrum Foundry to US English, AIA-first contract references, US construction vocabulary and USD.
