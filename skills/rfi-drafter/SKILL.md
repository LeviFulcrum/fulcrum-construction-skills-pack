---
name: rfi-drafter
description: Draft professional construction RFIs from informal issue descriptions. Takes a user's plain-language description of a design problem, missing info, constructability issue, or site condition and produces a formal RFI document (.docx) using the project template. Trigger whenever the user mentions "RFI", "request for information", "raise an RFI", "draft an RFI", "write an RFI", "design query", "something's missing on the drawings", "I found an issue with the design", or any request to formally query a design team about missing, unclear, or conflicting information. Also trigger for "I need to ask the engineer about", "help me write up this issue", "there's a problem with the drawings", or "I need clarification from the designer". Always use this skill even if the user only loosely describes an issue — the interview process draws out the detail needed.
---

# RFI Drafter

This skill helps construction professionals draft clear, concise, professional RFIs from informal problem descriptions. It follows a structured interview process to gather all necessary context, then produces a formal RFI document.

## Why this matters

A well-written RFI gets answered quickly. A vague or rambling RFI gets bounced back, sits in someone's inbox, or produces an unhelpful response — all of which delay the project. The goal is to produce an RFI that is:

- **Specific** — references exact drawing numbers, spec sections, locations, and elements
- **Concise** — states the issue in as few words as possible without losing clarity
- **Solution-oriented** — proposes a path forward so the respondent has a starting point
- **Actionable** — makes it clear exactly what information or decision is needed

## Workflow

### Step 1: Gather Context

Start by understanding the project context. Check the following sources:

1. **Memory/conversation history** — Look for project name, project number, parties (contractor, designer, client), and any prior RFIs or issues discussed.
2. **RFI Register** — Ask the user for their RFI register if not already provided. Read it to understand:
   - The next RFI number in sequence
   - What RFIs have already been raised (to avoid duplicates and to reference related RFIs)
   - The naming/numbering convention in use
3. **Uploaded documents** — If the user has uploaded drawings, specs, or other project documents, review them for relevant detail.

If context is missing, ask the user directly. Never assume project details — always confirm.

### Step 2: Interview the User

After reading the user's initial description of the issue, ask clarifying questions to fill any gaps. The goal is to collect everything needed to populate the RFI template. Ask questions conversationally — not as a rigid checklist — and batch them into a single round where possible.

**Information to collect:**

| Field | What you need | How to get it |
|---|---|---|
| RFI # | Next number in sequence | From the RFI register, or ask the user |
| Date | Date of submission | Use today's date, confirm with user |
| Submitted To | The party who needs to respond (designer, engineer, architect) | Ask who the RFI is directed to |
| Submitted By | The user's name and company | From memory or ask |
| Project | Project name | From memory, register, or ask |
| Project # | Project number/reference | From memory, register, or ask |
| RFI Reason | Category of issue | Infer from the description (see categories below), confirm with user |
| Drawing Ref | Specific drawing number(s) affected | Ask the user to confirm exact drawing references |
| Description | Clear statement of the issue | Draft from user's input (see writing guide below) |
| Proposed Solution | Suggested resolution | Collaborate with user to develop one |
| Attachments | Any supporting documents, markups, photos | Ask if the user has any to include |

**RFI Reason Categories:**

Try to fit the issue into one of these standard categories, but accept free-text if none fit:

- **Design Omission** — Information is missing from the design (e.g., missing setout, missing detail, unspecified material)
- **Design Error** — Conflicting or incorrect information in the design documents
- **Constructability Issue** — Design is technically correct but impractical or impossible to build as shown
- **Scope Clarification** — Ambiguity about what is or isn't included in the scope
- **Site Condition** — Actual site conditions differ from what the design assumes
- **Missing Information** — Required information not provided (specs, standards, approval requirements)
- **Coordination Conflict** — Clashes or conflicts between different disciplines or trades

### Step 3: Help Develop a Proposed Solution

A good RFI doesn't just flag a problem — it offers a way forward. After understanding the issue, help the user think through a proposed solution:

- Ask the user if they have a preferred approach or if they've seen how this is typically handled
- If the user isn't sure, suggest practical options based on the issue type
- Keep the proposed solution brief and framed as a suggestion, not a directive (e.g., "Contractor proposes..." or "Please confirm whether...")

The proposed solution should be included in the RFI description, clearly separated from the issue statement.

### Step 4: Draft the RFI Description

Write the RFI description following these principles:

**Structure the description using dot points with a brief opening line:**

Start with one sentence that states what the issue is and which drawing it relates to. Then use concise dot points to lay out the key facts, the impact, and the request. Every dot point that refers to a design element must cite the specific drawing number.

**Format:**

```
[Opening line — one sentence stating the issue and primary drawing reference]

• [Key fact / observation — with drawing ref]
• [Key fact / additional detail — with drawing ref if applicable]
• [Impact or why this matters — optional, only if not obvious]
• [Proposed solution or specific request — with drawing/spec ref]
```

**Writing rules:**

- Every dot point must be one line — short, factual, no filler.
- Always cite the full drawing number (e.g., "Drawing EL-301" not "the drawing") in every dot point that references design information. Repeat the drawing number — do not say "as above" or "the same drawing".
- Reference specific elements by their identifier (e.g., "Cable pit CP-14" not "a cable pit").
- State exactly what information is needed (e.g., "Please confirm pit depth, wall thickness, and base slab thickness for CP-14" not "Please provide dimensions").
- Keep the entire description under 80 words where possible.
- Do not editorialize or assign blame.
- If multiple drawings are involved, cite each one explicitly.

**Example — Good RFI description:**

> Cable pit CP-14 on Drawing EL-301 is missing dimensional information.
>
> • Drawing EL-301 does not show pit depth, wall thickness, or base slab thickness for CP-14.
> • This information is required prior to excavation and formwork in this area.
> • Contractor proposes 600mm depth based on similar pits on this project. Please confirm dimensions or provide updated detail for CP-14 on Drawing EL-301.

**Example — Good RFI description (clash):**

> Steel beam SB-12 on Drawing S-301 Rev B clashes with the mechanical supply duct on Drawing M-301 Rev A at Level 3.
>
> • Drawing S-301 Rev B shows bottom of steel at RL 12.450 at gridline C/4.
> • Drawing M-301 Rev A shows top of duct at RL 12.600 at the same location.
> • 150mm vertical conflict — both elements cannot be installed as drawn.
> • Please advise revised duct route or steel level. Contractor suggests re-routing duct below beam soffit.

**Example — Bad RFI description:**

> We've been looking at the drawings and noticed that there seems to be some information missing for one of the cable pits. We think it might be CP-14 but we're not entirely sure. Could someone please have a look at this and get back to us with the relevant details when they get a chance?

### Step 5: Present the Draft for Review

Before generating the document, present the complete draft RFI to the user in the conversation for review:

```
RFI #: [number]
Date: [date]
Submitted To: [party]
Submitted By: [name – company]
Project: [name]
Project #: [number]
RFI Reason: [category]
Drawing Ref: [reference]

Description:
[drafted description including proposed solution]

Attachments: [list or "None"]
```

Ask the user to confirm or request changes. Iterate until they're happy.

### Step 6: Generate the .docx

Once the user approves the draft, generate the RFI as a .docx file using the template.

**Template location:** `assets/RFI_Template.docx` (bundled with this skill)

**How to populate the template:**

If a Word/docx skill is available in your environment, read it first for best practices on creating Word documents.

Use the template file as the base document. The template contains a single table with merged cells. Populate each field by finding and replacing the placeholder text in the table cells:

| Template placeholder | Replace with |
|---|---|
| (cell after "RFI #:") | The RFI number |
| (cell after "DATE:") | The submission date |
| (cell after "SUBMITTED TO:") | Recipient name/company |
| (cell after "SUBMITTED BY:") | Submitter name – company |
| (cell after "PROJECT:") | Project name |
| (cell after "PROJECT #:") | Project number |
| (cell after "RFI REASON:") | Reason category |
| (cell after "DRAWING REF:") | Drawing reference(s) |
| (cell after "RFI DESCRIPTION:") | The drafted description |
| (cell after "ATTACHMENTS") | List of attachments or "None" |

Leave "RESPONSE TO RFI:" blank — this is for the respondent to complete.

Name the output file: `RFI-[number]_[brief-topic].docx` (e.g., `RFI-017_Light-Pole-Foundation-32-Setout.docx`)

Save it to your environment's outputs or downloads folder and present it to the user. If you can't create files, give the user the completed RFI as text laid out in the template's fields.

### Step 7: Update the RFI Register (if provided)

If the user provided an RFI register, update it with the new RFI entry:

- Add a new row with: Number, RFI Name (short title), Description (brief summary), Date Raised, Status ("Open"), Approved? (blank), Date Closed (blank)
- Save the updated register to the same outputs folder and present it to the user alongside the RFI document

If a spreadsheet/xlsx skill is available in your environment, read it first for best practices on editing spreadsheets.

## Key Principles

- **Always ask, never assume.** If you're not sure about a drawing reference, a party name, or a detail — ask. A wrong reference on an RFI is worse than no reference.
- **Conciseness is king.** Every word in the RFI description should earn its place. Cut ruthlessly.
- **One issue per RFI.** If the user describes multiple issues, suggest splitting them into separate RFIs. Each RFI should address exactly one question or issue.
- **Reference everything.** Drawing numbers, spec sections, grid references, element IDs — the more specific the reference, the faster the response.
- **Propose solutions.** Always help the user include a proposed approach. This gives the design team a starting point and speeds up the response.
- **Check for duplicates.** If the user provides an RFI register, scan it to see if a similar issue has already been raised. Flag it if so.
