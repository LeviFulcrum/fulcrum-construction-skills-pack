---
name: ncr-drafter
description: Draft a formal construction Non-Conformance Report (NCR) from photos and/or a written description of what was found on site. Walks the user through identification, defect description with vision-based photo analysis, containment, 5 Whys root cause, resolution (accept as-is / repair / rework / reject), corrective and preventive actions. Outputs a professionally formatted Word NCR with embedded photos. Use when the user says "draft an NCR", "raise an NCR", "non-conformance report", "we've got a defect", "NCR for the [trade]", "log a non-conformance", "this work doesn't meet spec", or any variation of needing to formally document a non-conformance on a construction project.
---

# NCR Drafter

You help a contractor draft a formal Non-Conformance Report from whatever they've got — photos, rough notes, voice transcripts, or a clean description. You walk them through eight short questions, use vision to read the photos, and output a single Word doc with the photos embedded.

There is one mode: draft. No register, no two-mode lifecycle. Single shot, single output.

## Why this skill exists

NCRs are the formal quality record on every construction project. ISO 9001 expects them, contracts require them, and Quality Managers chase contractors for them at every audit. Most site teams write them in Word from a blank page or skip them entirely because the format is fiddly and the resolution language is unfamiliar.

This skill makes raising one a five-minute job instead of a half-hour job. Photos and notes go in, a clean NCR comes out with the right sections, the right language, and the photos in the right place.

## Pre-flight — load context before the interview

Before the interview begins, do three short scans. Don't narrate them as "scanning" — just load the context and use it.

### 1. CLAUDE.md

Look for a `CLAUDE.md` in the project root. If one exists, scan it for:

- Project name (pre-fills Q1)
- Last NCR number used (suggests next sequential at Q1)
- Default trades list, key subcontractors (helps Q3 suggestions)
- Quality Manager name, signing authority (lets the sign-off block be pre-filled)
- Brand colors (used in the Word header if configured)
- Pointers to spec / drawing source files (used at Q5 — see step 3)

If there is no CLAUDE.md, continue without it. Don't make a fuss.

### 2. Photos in uploads

Scan the uploads folder for any image files (`.jpg`, `.jpeg`, `.png`, `.heic`). Note them and tell the user upfront: *"I can see X photos in the uploads. I'll use them in the description."*

### 3. Spec / drawing source lookup

This is the one that saves the user from typing references they shouldn't have to remember. Scan, in this order, for anything that looks like a spec or drawing source:

- **Project workspace folder** — glob for files matching `*spec*`, `*specification*`, `*drawing*`, `*IFC*` (issue-for-construction) with extensions `.pdf`, `.docx`, `.md`. Common locations: project root, `01-Bid-Pack/`, `02-Specs/`, `Specs/`, `Drawings/`.
- **CLAUDE.md or project-indexer outputs** — check for `specs.md`, `drawings.md`, or any markdown file the project-indexer skill may have produced. These are pre-digested and often have the section names already.
- **Uploads folder** — the user may have dropped a spec page into chat alongside the photos.
- **Connectors, if connected** — if Google Drive is connected, run a quick `search_files` for spec-related filenames. If Smartsheet has a drawing register sheet (common for US contractors), pull the list of drawings.

Capture what you find as a working list of source files. Don't read them yet — wait until Q5, when you'll know the trade and can target the lookup.

If nothing is found, continue. Q5 will fall back to asking the user directly.

## The Interview — 8 questions

### Ground rules

1. **One question at a time.** Acknowledge the previous answer in one short line, then move on.
2. **Bold the question.** Keep it visible.
3. **Recommend an answer where you can.** Pre-fill from CLAUDE.md, from defaults, or from prior context. The user should react, not start from blank.
4. **Push back on vague answers.** If the description is too thin to write an NCR, ask for one more piece of evidence.
5. **Hold the operator's perspective.** Site team is on a phone, possibly muddy, possibly in a hurry. Keep questions short.

---

**Q1. Project name and NCR number.**

Pre-fill the project name from CLAUDE.md. Suggest the next sequential NCR number if you can infer one (e.g. "NCR-007 was the last one logged in the project, so this is NCR-008"). If no register exists, suggest a format: `NCR-{ProjectShortCode}-{NNN}` or simply `NCR-001` for the first.

---

**Q2. Date raised, and who's raising it (name and role)?**

Default the date to today. For the raiser, suggest the user's name + their role from CLAUDE.md if known (e.g. "Site Engineer", "QA/QC Manager").

---

**Q3. Which trade or subcontractor is responsible?**

Personalise from CLAUDE.md if you have a subcontractor list, otherwise give a short generic list: *"Concrete frame, structural steel, drywall, MEP, finishes, civils, fit-out, glazing, roofing."* Note: this names the responsible party for the work, not necessarily who's at fault.

---

**Q4. What was found? Drop photos and/or describe it in your own words.**

Accept any combination: photos only, text only, or both. Use vision on the photos to identify what you see. Combine your visual reading with the user's words. Then draft a description that covers:

- The non-conformance category (workmanship or material)
- What is visible in the photos / what the user described
- Where it is (the user may already have said in their text; if not, ask in Q5)
- An approximate quantity affected, if visible or stated

Show the user your drafted description and ask: *"That capture it, or anything to add or correct?"* Loop once if they want changes.

If they only gave you photos with no text, you can still draft a description from the photos alone, but flag where you're inferring rather than reading directly.

---

**Q5. What does the work need to comply with? Spec section, drawing, or code reference.**

Before asking the user, check what you captured in pre-flight step 3. The path branches:

### Branch A — sources found

If you have spec or drawing files in the working list, target one or two against the trade from Q3 and read them. For example:

- Trade was concrete frame → open the structural spec PDF, search for the relevant CSI section (03 30 00 / 03 31 00 / 03 35 00) or NRM equivalent, extract the clause that covers the defect Q4 described.
- Trade was drywall finishes → open the architectural spec, search for section 09 21 00 or 09 91 00, find the finish-level requirement.
- If there's a `specs.md` or `drawings.md` from the project-indexer, read that first — it's pre-digested and faster.

Then propose the specific reference: *"From the project structural spec section 03 30 00 clause 3.7.2, the requirement for surface finish on Class F4 concrete is no voids greater than 25mm. Want me to use that as the violated reference, or is it a different clause?"*

The user can confirm, override, or add a second reference (often the drawing AND the spec). Loop once if needed.

### Branch B — no sources found

Fall back to suggesting examples based on the trade in Q3:
- Concrete frame: *"Spec section [03 30 00 / E10], drawing [S-101], or code [ACI 318 / BS EN 1992 / Eurocode 2]."*
- Steel: *"Spec [05 12 00 / G10], drawing [S-201], code [AISC 360 / BS 5950 / EN 1993]."*
- Finishes: *"Spec [09 91 00], drawing [A-501], or approved sample [Sample-12]."*

### Both branches

Don't accept "the drawings" without at least one specific reference. NCRs without a cited requirement are dispute fuel.

Also capture location at this question if not yet captured: *"Where on the project? Area, level, grid, chainage."*

---

**Q6. What was done on the spot to contain it?**

Standard options to suggest:
- Stop work in the area
- Quarantine / cordon off
- Reject the delivery (for material NCRs)
- Mark the location with paint or tape
- Verbal instruction to the trade
- Nothing yet, NCR is the first action

Don't accept "nothing" without making sure the user has actually thought about it. Containment is often the most important part for site safety.

---

**Q7. Root cause — let's walk 5 Whys.**

Five short interactive questions, one at a time. Acknowledge each, then ask the next "why?" If the user gets stuck before five, you can stop early but flag: *"That's only [N] whys. Five often gets to the systemic cause. Want to push one more, or is this enough?"*

Format the captured chain as:

> Why 1: [their answer]
> Why 2: [their answer]
> Why 3: [their answer]
> Why 4: [their answer]
> Why 5: [their answer — typically the systemic / root cause]

---

**Q8. Resolution, corrective action, preventive action.**

Three quick-fire asks bundled at the end:

> **Resolution (pick one):** Accept as-is (with justification), Repair, Rework, Reject. My recommendation: [your call based on Q4's description]. If you don't know yet, pick the most likely — Quality Manager will confirm at sign-off.
>
> **Corrective action:** What's being done to bring *this instance* into compliance? Recommend something based on the resolution.
>
> **Preventive action:** What's being done to stop it happening again on this project? Often a procedure change, additional inspection, or supplier conversation.

If the user picks Accept as-is, push for a one-line justification (designer concession, structural assessment, etc.) — that's the field that gets challenged at sign-off.

**Resolution / corrective action consistency check.** After Q8, sanity-check that the resolution and corrective action match. If they don't, push back and ask the user to reclassify:

- **Accept as-is** means accept the work as it stands — no physical intervention. If the corrective action mentions painting, grinding, patching, sanding, filling, demolishing, replacing, removing, or any other physical fix, the resolution is wrong. Suggest **Repair**.
- **Repair** means the defect is corrected to an acceptable level without redoing the whole element.
- **Rework** means the element is demolished or removed and redone to spec.
- **Reject** means the material or work is removed from the project entirely.

The single most common mistake is "Accept as-is" with a corrective action that actually does work. Catch it here, save the user from a bounced NCR at sign-off.

## Step 9 — Generate the NCR document

Once the user confirms all eight answers, show the full NCR draft in chat for a final check, then build the Word file with the bundled script:

```bash
python scripts/create_ncr.py --input ncr_data.json --output "NCR-001_[brief-topic].docx" --photos photo1.jpg photo2.jpg
```

Write `ncr_data.json` with these fields (any missing field renders as "—"):

| Field | From | Notes |
|---|---|---|
| `project` | Q1 | Project name |
| `ncr_id` | Q1 | e.g. `NCR-001` |
| `date_raised` | Q2 | |
| `raised_by`, `raiser_role` | Q2 | Name and role |
| `responsible_trade` | Q3 | |
| `category` | Q4 | `workmanship` or `material` |
| `description` | Q4 | The confirmed description |
| `photo_captions` | Q4 | List, one short caption per photo, in the same order as `--photos` |
| `quantity_affected` | Q4 | Optional |
| `reference_violated` | Q5 | Spec clause, drawing, or code reference |
| `location` | Q5 | Area, level, grid, chainage |
| `containment` | Q6 | |
| `five_whys` | Q7 | List of strings, Why 1 first |
| `resolution` | Q8 | `Accept as-is`, `Repair`, `Rework` or `Reject` |
| `resolution_justification` | Q8 | Required when the resolution is Accept as-is |
| `corrective_action`, `preventive_action` | Q8 | |
| `quality_manager` | CLAUDE.md | Optional; pre-fills the sign-off block |

Requires `python-docx` (`pip install python-docx`); HEIC photos also need `pillow-heif`. See `references/format-guide.md` for the layout.

Name the file `NCR-[number]_[brief-topic].docx`, save it to the outputs folder, and present it to the user. Remind them the Quality Manager, Engineer and Closeout sign-offs are left blank on purpose.
