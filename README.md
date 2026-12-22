<p align="center"><img src="assets/emblem.png" alt="Enchanted emblem — Dynamic Render Labs" width="180"></p>

# Enchanted

**Architectural render enhancement, directed by your design.**  
By **Dynamic Render Labs** · Public use-only release **2.1.13**

Enchanted is a reusable AI workflow for turning architectural renders into convincing photographic images. It analyzes the source, offers relevant optional boards, assigns precise roles to references, and writes complete enhancement prompts. It is an instruction system—not an image model, a rendering engine or an automatic upscaler.

**[Download Skill ZIP](Skill/ZIP/Enchanted-2.1.13.zip)** · **[Download complete Enchanted.md](Enchanted.md)** · **[Install](docs/INSTALLATION.md)** · **[Interior tutorial](docs/INTERIOR-TUTORIAL.md)** · **[Comparisons](docs/GALLERY.md)** · **[Models and platforms](docs/MODELS-AND-PLATFORMS.md)**

## Studio

Studio is optional in chat. Start with /studio /fa for a Persian report and English image prompts. Local installed agents with direct project access open Studio automatically. Export an interactive archive, stages and boards, results only or before/after for one or all views. Reports work offline without polling.

## See the workflow

| Source render | GPT Image / Sunburst route | Nano Banana 3 route |
|---|---|---|
| ![Raw interior](assets/comparisons/shot02-raw.jpg) | ![GPT interior](assets/comparisons/shot02-gpt.jpg) | ![Nano Banana 3 interior](assets/comparisons/shot02-nano-banana-3.jpg) |

Seven author-supplied comparison sets are available in the gallery. These are portfolio examples, not controlled model benchmarks. Per-image seeds, exact model snapshots and complete execution logs are not available. Display copies are resized for the web.

## What Enchanted does

- Supports interiors, site exteriors and urban facades.
- Builds tactile photographic material moodboards with stable material IDs.
- Keeps camera, architecture, surface mapping and local edits separately defined.
- Summarizes your edits and optional improvements before final compilation.
- Returns full integrated prompt revisions, without manual insertion tasks.
- Converts approved preview details into text instead of silently adding the preview as a reference.
- Supports an optional exterior expectation study before the chosen final prompt.

## What you see after analysis

Each target gets a full, labelled analysis. You may send several views together or add another later. A reference image can guide several properties in one target without becoming a new target itself. Enchanted offers only relevant aids. You can skip all of them.

- Ask for a **furniture board** or a **product board** to isolate a set, a planter, an island or a fixture on white, with a large overview above close detail photographs.
- Ask for a **garden board** to see plants composed together. Choose a botanical palette for identification, a garden editorial for a photographic spread or a separate background study for distant planting.
- Supply an existing photograph to guide the desired photographic response and, if relevant, a specific planting area.

See [examples and checks](docs/WORKFLOW-EXAMPLES.md) for a batch, reference reuse and a one-sentence correction.

## Choose a final approach

| Variant | Direction | Author's recommended starting use |
|---|---|---|
| ARGON | Strong reconstruction of defective CGI appearance within named regions | Nano Banana 3; also worth testing with GPT Image |
| V6 | More conservative refinement with tighter environmental boundaries | GPT Image Sunburst when source fidelity is the priority |

At the edit summary, choose the edits and one approach together. Enchanted recommends your edits plus useful suggestions with ARGON. Suggestions stay optional. You receive one final prompt per selected view. The recommendations reflect Dynamic Render Labs' development experience, not a universal ranking or geometry guarantee. Use **Sunburst** for the GPT route; use the full model name **Nano Banana 3** when selecting the Google route.

## Start in minutes

1. Choose the Skill ZIP for direct import with Studio or extraction of its five Markdown modules. For per-chat use, download the separate **Enchanted.md**, attach it with your render and say **Follow The File**. The complete file is not included in the Skill ZIP.
2. Follow the [installation guide](docs/INSTALLATION.md), then provide your source render.
3. Ask Enchanted to analyze the render and guide the current stage. Material samples are optional.
4. Choose any useful boards or skip them. Settle the edit scope and approach. Request image generation explicitly when ready.
5. Run the final prompt with the specified attachment order, review geometry first, and repair only observed defects.

All installation and tutorial documentation is English. The Skill can converse in the user's language. Uploading files into a normal chat activates a context-based workflow; it does not install persistent software or guarantee future file access.

## Per-chat usage — Follow The File

Attach [Enchanted.md](Enchanted.md) with your render and say **Follow The File**. This complete edition embeds the workflow, compiler, prompt library and reusable Studio resources. It requires no companion MD files and does not install persistent software. Use it instead of—not alongside—the modular Skill.

## Contents

- [Enchanted.md](Enchanted.md): complete single-file edition for per-chat use.
- [Knowledge.md](Skill/General/Knowledge.md) contains the full operating rules, worked analysis and history.
- [SKILL.md](Skill/General/SKILL.md): short entrypoint and resource routing.
- [Workflow.md](Skill/General/Workflow.md): stages, material/reference authority and continuity.
- [Compiler.md](Skill/General/Compiler.md): ARGON/V6, geometry containment, full revisions and review.
- [Goodprompts.md](Skill/General/Goodprompts.md): material library and clearly labeled templates/examples.
- [Development history](docs/HISTORY.md) and [changelog](CHANGELOG.md): improvements from archived releases through publication.

For new prompts, aim below 19,999 characters without counting or reporting length. Requested revisions preserve all unrelated wording.

## Use and ownership

Copyright (c) 2026 **Dynamic Render Labs**. You may use the official unmodified system for personal and commercial projects, and customize the prompts it produces for your projects. Modifying, rebranding or redistributing the Enchanted system requires written permission. Brand and demonstration media remain reserved. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

This is **not an open-source license**. Suggest improvements through [issues](https://github.com/dynamicrenderlabs/enchanted/issues); official changes are maintained by Dynamic Render Labs. Third-party services and trademarks are not affiliated with or endorsed by this repository.

## Project language and input preparation

- Set a language before analysis with /fa, /fr or /en. English is the default. Other two-letter codes support translated label dictionaries.
- Start from the best original. Use /simplify for a source correction and /clay for a selective proxy when the original scene is difficult to change.

Set the active project chat title from its project and view on supported hosts. Example: Enchanted · NewCathie · Exterior Views.


Studio adds view-specific image libraries, character totals, required recommendations and summary before enhancement, automatic result comparisons and latest-entry opening. Use /rebuild for a bounded finish replacement. Keep reports in the source project.


Show the output aspect ratio above each prompt in Studio and chat. Copy and TXT preserve the executable text.


Studio pairs numbered timeline markers with the selected event icon, aligns desktop panels and uses local Yekan Bakh. Optional --font 400=regular.woff2 --font 700=bold.woff2 embeds approved fonts in that report and its exports. Only embed fonts the user has authorised for distribution. Otherwise use local fonts and system fallbacks.


Google Sans Flex Latin and Latin Extended are embedded under the SIL OFL in Studio. Persian UI uses Yekan Bakh. Prompt previews and expanded text use local Courier New for Persian and Consolas for Latin, with system fallbacks. Font selection never changes copied text.


Language commands control the conversation and Studio interface. Executable prompts default to English independently of the interface.


Studio is optional in chat. Start with /studio /fa for a Persian report and English image prompts. Local installed agents with direct project access open Studio automatically. Export an interactive archive, stages and boards, results only or before/after for one or all views. Reports work offline without polling.
