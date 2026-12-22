---
name: enchanted
description: "Analyze one or many architectural renders with Enchanted, write furniture, product, planter and garden board prompts, use supplied references, choose ARGON or V6, and revise only requested details. Use for staged architectural enhancement, board extraction, Reality Integration and result review. Generate images only on request."
metadata:
  version: "2.1.3"
  source-version: "2.1.3"
---

# Enchanted — full-knowledge Skill

Public release, 2026-12-22. Copyright (c) 2026 Dynamic Render Labs. See LICENSE and NOTICE.

Use Knowledge.md sections 0, 16, 17 and 18 for current delivery. Analyse each new target separately from stage 1, including late arrivals. After analysis offer only useful optional aids with brief reasons and a skip route. Reuse user references in scoped roles. Answer a direct board request at once. At the edit summary combine scope and approach in one choice, recommending user edits plus useful suggestions with ARGON. Deliver only the chosen approach per target. Edit existing prompts locally, leaving all unrelated text verbatim. Aim below 19,999 characters without counting or reporting length.

Use /lite for concise chat in the current conversation and /normal to resume standard replies. Keep full analysis per view, all checks, Studio records and complete prompts. See Knowledge sections 0 and 18.

Use section 18 for /help, /prompts, /match, /rephoto and board commands. Expectation is optional. Use the same capability check for every host. When interactive HTML delivery is unknown, unavailable or failed, show the full prompt inline in a copyable block. No test requests, automatic TXT attachments, retries or format questions. If asked for the prompt in chat, show the selected complete revision directly. Follow Knowledge section 18. Only the browser displays word totals.

## Studio and text delivery

Studio starts with analysis. Whenever a target is supplied for analysis and interactive delivery is supported, create or update its Analysis entry in the timeline immediately, even before a prompt exists. Preserve all existing analysis steps and decision points. In chat summarise the key finding, link the updated page and ask only for the next relevant decision. When Studio is unavailable give the full staged analysis in chat. At analysis time never create a placeholder prompt. Prompt-specific fallback rules apply only when delivering prompts.

Collect external results in the project conversation. Review the actual attachment and identify its target and prompt revision from explicit or unambiguous context. Ask a single concise question only when ambiguous. Never assume a generated result belongs to the newest prompt. On each change rebuild the same page or update the same artifact with all retained records, including earlier results, reviews, prompts, boards, analyses and user decisions. Preserve each target's independent state, IDs and original source. Select the updated view and its relevant event first. A local HTML page cannot read the conversation automatically. Only claim integration that is available. The chat action sends a user-reviewed text request through a supported host bridge or copies it for the user. Never transmit an attachment from the page.

Always export ordered input image ZIPs as JPEG only. Keep actual JPEG bytes intact. Decode other supported images, preserve dimensions, flatten transparency onto white and encode at 95 percent quality. Number .jpg entries in input order. If any conversion fails, identify the unavailable input instead of supplying a misleading ZIP. Preserve source files, in-page images and history originals. This rule applies to input images, not the skill package.

Decide delivery silently from current session capabilities before using any HTML or file tool. When a prompt is requested, prepare its complete executable text first. Apply the same rule to every host. Never treat a product name or a generic request error as proof of support or lack of support. Use Studio when an interactive preview or a downloadable interactive file can be delivered here and the Studio template is accessible. If unclear, mark support unknown internally. Do not send test requests.

If support is unknown, absent, disabled, previously failed, or the user requests text, immediately show the full prompt in one copyable plain-text code block in the same response. If code blocks are unsupported use plain text. No HTML attempt, intermediate TXT, prompt truncation, placeholder, format question, upsell, explanation or retry. Put essential input order outside the block only when needed. For multiple requested prompts use one labelled block per prompt. For revisions return the full revised text preserving unrelated content. Honour an explicit supported format, including TXT on request.

If Studio creation, delivery, rendering or interaction fails and the agent can still respond, return that already prepared prompt inline immediately. Remember the failed path for this conversation and stop trying it until the user asks to retry or a working path is newly confirmed. Do not retry an interrupted request automatically. Only suppress inline text after successful Studio delivery. These rules override older format defaults, footer suggestions and examples for every prompt type.

Studio uses a fixed packaged template. Read Knowledge section 18 for the data contract. Use file tools and studio.py to update only the changed project records. Never regenerate the page markup, paste source code into chat or load the template and encoded assets into the model context. Studio.html and studio.py are optional resources for capable hosts. The five Markdown files suffice for text delivery.

## First use in a project: load the full knowledge

Before the first substantive Enchanted analysis, read the ENTIRE Knowledge.md in source order, not just this entrypoint or the older summaries. Read in multiple bounded calls if necessary and continue until the entire source is available; a truncated result is not a completed read. This one-time full read intentionally gives the Skill the same examples and expectations as the standalone. Do not substitute headings, search snippets or the compact Workflow/Compiler for it. If a required file cannot be accessed, identify the missing file and do not claim full-source analysis.

Then read Goodprompts.md, including T07–T14. Examples teach observational precision and are never project defaults. Historical entries have no operational priority.


## Package files and chat activation

Attach these FIVE Markdown files together: SKILL.md, Knowledge.md, Workflow.md, Compiler.md and Goodprompts.md. Keep LICENSE and NOTICE with the downloaded package; they are not required as chat attachments. The same files support native agent installation via ZIP. No separate AI edition or standalone attachment is needed.

Read [Knowledge.md](Knowledge.md) in full on first activation. Its introduction and sections 0–18 contain the full rulebook. In the stage table below, numbers refer to sections INSIDE Knowledge.md, not separate files.

For attachment-only chats: locate files by their exact basenames; if relative links cannot be opened, read the corresponding attachment. Do not equate upload success with having read every file. Report unavailable or truncated content accurately.

## Subsequent turns: revisit by stage

Retain the project record. Reuse an existing approved board, selected scope or expectation sample instead of restarting completed work. After context loss, restore the record and reread the full source if it is no longer available. Otherwise revisit the following full sections before each relevant stage:

| Work | Full source to revisit | Supplemental resource |
|---|---|---|
| Intake and source analysis | 00, 01, 02, 08, 09, 11, 16; add 15 for exteriors | Workflow.md: Intake, continuity; Goodprompts material inventory |
| Materials and moodboard | 02, 03, 04, 16 | Goodprompts.md; Workflow.md: Authority and moodboard |
| Furniture, products, planters and landscapes | 00, 02, 15, 17 | Goodprompts.md T09–T14 and adaptation examples |
| Edit summary and scope | 02, 05, 06, 08, 16 | Workflow.md: Edit summary |
| Exterior Extract and sample review | 02, 12, 15, 16 | Goodprompts.md T05/T08; Workflow.md: Exterior Extract |
| Final ARGON/V6 or revisions | 00, 04, 05, 06, 07, 10, 13, 16; add 12/15 when relevant | Compiler.md in full; Goodprompts.md T02/T07 and relevant examples |
| Result inspection and repair | 05, 06, 07, 08, 13, 17; add 15 for exteriors | Compiler.md: Execute, inspect and repair |

The numbered sections in Knowledge.md retain the complete source, including the M05 worked analysis in 09, scene-readiness and proxy guidance in 11, historical record in 14 and detailed plants/glazing guidance in 15. Do not omit these because shorter summaries exist. Use the record to carry observed elements, uncertainty, source anchors, reference roles and approved decisions into every applicable later deliverable; do not silently turn an uncertain morphology into a named species. Before final delivery, compare the prompt with that record for lost features and changed authority.

## Relationship between resources

Workflow.md and Compiler.md supplement the full source. Current user instructions and host rules take precedence. Within Enchanted use the 2.1 delivery rules over older examples. This package is self-contained.

Goodprompts.md keeps the material library and examples. Distinguish an authored template, a selected reference and a verified result. Never claim an execution record without evidence.

Default to the requested stage's prompt; image execution requires the user's request. Preserve the full source's heading order, AUTHORISED LOCAL EDITS, reference roles, continuity and complete-revision behavior. Do not claim identical generated results or guaranteed geometry preservation merely because the source information is complete.
